#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Daily GitHub curation for the DSH growth loop.

Stdlib only. Writes digest/YYYY-MM-DD.md, digest/latest.md, digest/INDEX.md,
state/seen.json (dedupe + watch memory), and optionally one daily Issue.

Usage:
    py -3 scripts/collect.py --out digest --state state/seen.json --delay 7
    GITHUB_TOKEN=... GITHUB_REPOSITORY=owner/repo py -3 scripts/collect.py --issue
"""
import argparse
import datetime
import json
import math
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
CST = datetime.timezone(datetime.timedelta(hours=8))
UA = "dsh-growth-loop/1.0"


def now_cst():
    return datetime.datetime.now(CST)


def parse_iso(value):
    if not value:
        return None
    try:
        return datetime.datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc
        )
    except ValueError:
        return None


def gh_get(url, token=None, retries=4):
    """GET JSON. Returns None on 404. Waits out rate limits."""
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    for attempt in range(retries):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            if exc.code in (403, 429):
                reset = exc.headers.get("X-RateLimit-Reset")
                wait = 60
                if reset:
                    try:
                        wait = max(15, int(reset) - int(time.time()) + 2)
                    except ValueError:
                        wait = 60
                wait = min(wait, 75)
                print("[rate] %s -> %s, sleep %ss" % (url, exc.code, wait), file=sys.stderr)
                time.sleep(wait)
                continue
            raise
        except Exception as exc:  # network hiccup
            if attempt == retries - 1:
                raise
            print("[warn] %s: %s" % (url, exc), file=sys.stderr)
            time.sleep(5)
    return None


def gh_post(url, token, payload, retries=2):
    data = json.dumps(payload).encode("utf-8")
    headers = {
        "User-Agent": UA,
        "Accept": "application/vnd.github+json",
        "Authorization": "Bearer " + token,
        "Content-Type": "application/json; charset=utf-8",
    }
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")[:300]
            print("[warn] POST %s -> %s %s" % (url, exc.code, body), file=sys.stderr)
            return None
    return None


def search_repos(query, token, per_page=15):
    params = urllib.parse.urlencode(
        {"q": query, "sort": "stars", "order": "desc", "per_page": per_page}
    )
    data = gh_get("%s/search/repositories?%s" % (API, params), token)
    if not data:
        return []
    return data.get("items") or []


def score_item(item, keywords):
    stars = int(item.get("stargazers_count") or 0)
    score = 12.0 * math.log10(stars + 10)
    pushed = parse_iso(item.get("pushed_at"))
    if pushed:
        days = (now_cst() - pushed).days
        score += max(0.0, 25.0 - days / 7.0)
    text = " ".join(
        filter(
            None,
            [
                item.get("full_name", ""),
                item.get("description") or "",
                " ".join(item.get("topics") or []),
            ],
        )
    ).lower()
    hits = [kw for kw in keywords if kw.lower() in text]
    score += 6.0 * min(len(hits), 4)
    if item.get("archived"):
        score -= 40.0
    return round(score, 1), hits


def matches_require(item, require, require_min=1):
    if not require:
        return True
    text = " ".join(
        filter(
            None,
            [
                item.get("full_name", ""),
                item.get("description") or "",
                " ".join(item.get("topics") or []),
            ],
        )
    ).lower()
    hits = sum(1 for term in require if term.lower() in text)
    return hits >= max(1, int(require_min))


def human_days(pushed):
    if not pushed:
        return "未知"
    days = (now_cst() - pushed).days
    if days <= 0:
        return "今天"
    if days == 1:
        return "昨天"
    return "%d 天前" % days


def stars_label(n):
    n = int(n or 0)
    if n >= 1000:
        return "%.1fk" % (n / 1000.0)
    return str(n)


def watch_updates(watch, state, token):
    rows = []
    store = state.setdefault("watch", {})
    for entry in watch:
        repo = entry["repo"]
        info = gh_get("%s/repos/%s" % (API, repo), token)
        if not info:
            continue
        tag = None
        published = None
        rel = gh_get("%s/repos/%s/releases/latest" % (API, repo), token)
        if rel and rel.get("tag_name"):
            tag = rel["tag_name"]
            published = rel.get("published_at") or ""
        else:
            commits = gh_get(
                "%s/repos/%s/commits?per_page=1" % (API, repo), token
            )
            if commits:
                tag = (commits[0].get("sha") or "")[:7]
                published = (commits[0].get("commit") or {}).get("committer", {}).get(
                    "date", ""
                )
        if not tag:
            continue
        key = "%s@%s" % (repo, tag)
        fresh = store.get(repo) != key
        store[repo] = key
        rows.append(
            {
                "repo": repo,
                "note": entry.get("note", ""),
                "tag": tag,
                "date": (published or "")[:10],
                "fresh": fresh,
            }
        )
    return rows


NOTION_API = "https://api.notion.com/v1"
NOTION_VERSION = "2022-06-28"

# What an item is actually good for, per direction. The cloud has no LLM, so
# every annotation is rule-based: honest, cheap, and stable across runs.
USAGE = {
    "ComfyUI 优化": "直接影响本机 Krea2 4 步出图流程：看它是否省显存、提速，或补一个现在缺的节点。",
    "DSH 插件与工作流": "能装进 DSH profile 补一个缺的能力；装前先 grep 本地同名工具，避免 tool 撞名。",
    "省 token / 上下文": "影响长会话预算：先想清它替换的是现在的压缩 / 检索 / 注入哪一步。",
    "自主性与记忆": "只抄机制（触发条件 + 状态机）进 AGENTS.md，不引整套框架。",
    "GPT / Gemini 用法": "给你 GPT / Gemini 的具体用法（提示词结构、CLI 工作流），注意配额与账号要求。",
    "学术 PPT": "用于课程汇报与答辩：优先可编辑 pptx 或 HTML 模板，别选只能出图的。",
    "自主学习 / 自我成长": "当练习回路参考：看它怎么安排每日任务与复盘，改成自己能跑的形式。",
}


def notion_req(url, token, method="GET", payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": "Bearer " + token,
        "Notion-Version": NOTION_VERSION,
        "Content-Type": "application/json; charset=utf-8",
        "User-Agent": UA,
    }
    for attempt in range(3):
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")[:300]
            if exc.code == 429:
                time.sleep(2 * (attempt + 1))
                continue
            print(
                "[notion] %s %s -> %s %s" % (method, url, exc.code, body),
                file=sys.stderr,
            )
            return None
        except Exception as exc:
            if attempt == 2:
                print("[notion] %s: %s" % (url, exc), file=sys.stderr)
                return None
            time.sleep(3)
    return None


def first_step(item, stars, days):
    desc = (item.get("description") or "").lower()
    if item.get("archived"):
        return "已归档：只当参考资料，别花时间"
    if stars < 200 and days is not None and days <= 10:
        return "很新的项目：先看 README 首屏判断是否玩具，再决定要不要深看"
    if any(k in desc for k in ("demo", "playground", "example")):
        return "先跑 demo（README 前两屏通常有命令），读全文之前就动手"
    if any(k in desc for k in ("pip ", "npm ", "docker", "cli", "install")):
        return "有安装入口：10 分钟内本地跑一次，跑不起来就放弃"
    if any(k in desc for k in ("benchmark", "paper", "eval")):
        return "先核数字来源与评测方法，别只看 README 的结论"
    return "扫 README 的 Features 与 Limitations 两段，10 分钟判去留"


def notion_priority(label, stars, days):
    recent = days is not None and days <= 45
    if label in ("ComfyUI 优化", "省 token / 上下文") and stars >= 500 and recent:
        return "高"
    if label == "DSH 插件与工作流" and stars >= 300 and recent:
        return "高"
    if stars >= 1000 or (days is not None and days <= 14):
        return "中"
    return "低"


def notion_props(label, item, score, today):
    stars = int(item.get("stargazers_count") or 0)
    pushed = parse_iso(item.get("pushed_at"))
    days = (now_cst() - pushed).days if pushed else None
    title = "%s ★%s" % (item["full_name"], stars_label(stars))
    return {
        "项目": {"title": [{"type": "text", "text": {"content": title}}]},
        "日期": {"date": {"start": today}},
        "方向": {"select": {"name": label}},
        "能用来干什么": {
            "rich_text": [
                {
                    "type": "text",
                    "text": {
                        "content": USAGE.get(label, "先读 README 判断它解决你哪个具体问题。")
                    },
                }
            ]
        },
        "第一步": {
            "rich_text": [{"type": "text", "text": {"content": first_step(item, stars, days)}}]
        },
        "优先级": {"select": {"name": notion_priority(label, stars, days)}},
        "状态": {"select": {"name": "待看"}},
        "链接": {"url": item.get("html_url") or ""},
    }


def notion_existing_titles(db, token, today):
    titles = set()
    payload = {
        "filter": {"property": "日期", "date": {"equals": today}},
        "page_size": 100,
    }
    while True:
        res = notion_req("%s/databases/%s/query" % (NOTION_API, db), token, "POST", payload)
        if not res:
            break
        for page in res.get("results") or []:
            props = page.get("properties") or {}
            title = props.get("项目", {}).get("title") or []
            if title:
                titles.add(title[0].get("plain_text", ""))
        cursor = res.get("next_cursor")
        if not res.get("has_more") or not cursor:
            break
        payload["start_cursor"] = cursor
    return titles


def notion_repo_key(title):
    """Dedupe key: repo full_name, ignoring the cosmetic star label."""
    return title.split(" ★")[0].strip()


def notion_push(db, token, sections, today, limit, dry=False):
    existing = set() if dry else set(
        notion_repo_key(t) for t in notion_existing_titles(db, token, today)
    )
    made = 0
    for sec in sections:
        label = sec["topic"]["label"]
        for row in sec["rows"][:limit]:
            props = notion_props(label, row["item"], row["score"], today)
            title = props["项目"]["title"][0]["text"]["content"]
            key = notion_repo_key(title)
            if dry:
                print("[dry] %-18s | %s | %s" % (label, title, props["第一步"]["rich_text"][0]["text"]["content"]))
                made += 1
                continue
            if key in existing:
                continue
            payload = {"parent": {"database_id": db}, "properties": props}
            res = notion_req("%s/pages" % NOTION_API, token, "POST", payload)
            if res and res.get("id"):
                made += 1
                existing.add(key)
            time.sleep(0.4)
    print("[notion] %s %d rows" % ("would push" if dry else "pushed", made))
    return made


def token_check(gh_token, notion_token, db):
    """Validate both tokens. Non-zero exit makes GitHub Actions email the owner."""
    ok = True
    if gh_token:
        # /rate_limit works for classic PATs, fine-grained PATs and the
        # Actions installation token; /user 403s for installation tokens.
        rl = gh_get("%s/rate_limit" % API, gh_token, retries=2)
        core = ((rl or {}).get("resources") or {}).get("core") or {}
        print("[gh] %s core_remaining=%s" % ("ok" if rl else "FAIL", core.get("remaining")))
        ok = ok and bool(rl)
    if notion_token and db:
        me = notion_req("%s/users/me" % NOTION_API, notion_token)
        if me and me.get("id"):
            base = notion_req("%s/databases/%s" % (NOTION_API, db), notion_token)
            print(
                "[notion] bot=%s db=%s"
                % (me.get("name"), "ok" if base else "FAIL")
            )
            ok = ok and bool(base)
        else:
            print("[notion] FAIL token")
            ok = False
    return ok


def write_text(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def build_index(digest_dir, limit=30):
    names = sorted(
        [n for n in os.listdir(digest_dir) if n.endswith(".md") and n[0].isdigit()],
        reverse=True,
    )
    lines = ["# Digest 索引", "", "最新在 `digest/latest.md`。", ""]
    for name in names[:limit]:
        lines.append("- [%s](%s)" % (name[:-3], name))
    write_text(os.path.join(digest_dir, "INDEX.md"), "\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--topics", default="topics.json")
    ap.add_argument("--out", default="digest")
    ap.add_argument("--state", default="state/seen.json")
    ap.add_argument("--delay", type=float, default=7.0)
    ap.add_argument("--top", type=int, default=0, help="override top_per_topic")
    ap.add_argument("--issue", action="store_true", help="open the daily issue")
    ap.add_argument("--min-score", type=float, default=58.0, help="issue threshold")
    ap.add_argument("--notion", action="store_true", help="push rows to Notion")
    ap.add_argument("--notion-dry", action="store_true", help="print Notion rows, write nothing")
    ap.add_argument("--notion-db", default="", help="override NOTION_DB")
    ap.add_argument("--notion-limit", type=int, default=4, help="rows per direction")
    ap.add_argument("--check-tokens", action="store_true", help="validate tokens and exit")
    args = ap.parse_args()

    if args.check_tokens:
        ok = token_check(
            os.environ.get("GITHUB_TOKEN") or "",
            os.environ.get("NOTION_TOKEN") or "",
            args.notion_db or os.environ.get("NOTION_DB") or "",
        )
        sys.exit(0 if ok else 1)

    token = os.environ.get("GITHUB_TOKEN") or ""
    repo_slug = os.environ.get("GITHUB_REPOSITORY") or ""

    with open(args.topics, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)

    state = {"items": {}, "watch": {}, "issues": {}}
    if os.path.exists(args.state):
        try:
            with open(args.state, "r", encoding="utf-8") as fh:
                loaded = json.load(fh)
            state.update(loaded)
        except ValueError:
            print("[warn] state file unreadable, starting fresh", file=sys.stderr)

    top_n = args.top or int(cfg.get("top_per_topic", 5))
    dedupe_days = int(cfg.get("dedupe_days", 10))
    today = now_cst().strftime("%Y-%m-%d")

    seen = state.setdefault("items", {})
    sections = []
    new_items = []
    skipped = 0
    diag = []

    for topic in cfg["topics"]:
        st = {"merged": 0, "star_low": 0, "star_high": 0,
              "name_rej": 0, "require_rej": 0, "dup": 0, "kept": 0}
        merged = {}
        for query in topic["queries"]:
            items = search_repos(query, token)
            for item in items:
                full = item.get("full_name")
                if not full:
                    continue
                if full not in merged or (
                    (item.get("stargazers_count") or 0)
                    > (merged[full].get("stargazers_count") or 0)
                ):
                    merged[full] = item
            time.sleep(args.delay)
        st["merged"] = len(merged)
        rows = []
        for full, item in merged.items():
            stars = int(item.get("stargazers_count") or 0)
            if stars < int(topic.get("min_stars", 0)):
                st["star_low"] += 1
                continue
            if stars > int(topic.get("max_stars", 10 ** 9)):
                st["star_high"] += 1
                continue
            name_require = topic.get("name_require")
            if name_require and not any(t.lower() in full.lower() for t in name_require):
                st["name_rej"] += 1
                continue
            if not matches_require(item, topic.get("require"), topic.get("require_min", 1)):
                st["require_rej"] += 1
                continue
            score, hits = score_item(item, topic.get("keywords", []))
            record = seen.get(full)
            if record:
                last = parse_iso(record.get("last", "") + "T00:00:00Z")
                recent = last and (now_cst() - last).days <= dedupe_days
                if recent and score <= float(record.get("score", 0)) * 1.15:
                    st["dup"] += 1
                    skipped += 1
                    continue
            st["kept"] += 1
            rows.append({"item": item, "score": score, "hits": hits})
            if not record:
                new_items.append(
                    {"full": full, "url": item.get("html_url"), "score": score,
                     "stars": item.get("stargazers_count"), "desc": item.get("description") or "",
                     "action": topic.get("action", "")}
                )
        rows.sort(key=lambda r: r["score"], reverse=True)
        sections.append({"topic": topic, "rows": rows[:top_n], "total": len(rows)})
        st["topic"] = topic
        diag.append(st)
        for row in rows[:top_n]:
            full = row["item"]["full_name"]
            rec = seen.setdefault(full, {"first": today})
            rec["last"] = today
            rec["score"] = row["score"]

    watch_rows = watch_updates(cfg.get("watch", []), state, token)

    lines = []
    total_new = len(new_items)
    lines.append("# 每日增长摘要 · %s" % today)
    lines.append("")
    lines.append(
        "> 自动生成 %s (Asia/Shanghai) · %d 个方向 · 新上榜 %d 条 / 去重跳过 %d 条"
        % (now_cst().strftime("%H:%M"), len(cfg["topics"]), total_new, skipped)
    )
    lines.append("> 落地前先读该仓库 README；本文件只做筛选，不代表可用。")
    lines.append("")

    if watch_rows:
        lines.append("## 上游更新")
        lines.append("")
        for row in watch_rows:
            flag = " 🆕" if row["fresh"] else ""
            note = ("（%s）" % row["note"]) if row["note"] else ""
            lines.append(
                "- **%s**%s → `%s` %s%s"
                % (row["repo"], note, row["tag"], row["date"], flag)
            )
        lines.append("")

    for idx, sec in enumerate(sections, 1):
        topic = sec["topic"]
        lines.append("## %d. %s" % (idx, topic["label"]))
        lines.append("")
        if not sec["rows"]:
            lines.append("_今日无新增（或全部被去重）。_")
            lines.append("")
            continue
        for n, row in enumerate(sec["rows"], 1):
            item = row["item"]
            hits = " · ".join("`%s`" % h for h in row["hits"][:4])
            meta = "★%s · %s更新" % (
                stars_label(item.get("stargazers_count")),
                human_days(parse_iso(item.get("pushed_at"))),
            )
            if hits:
                meta += " · " + hits
            desc = (item.get("description") or "").replace("\n", " ").strip()
            if len(desc) > 110:
                desc = desc[:107] + "..."
            lines.append(
                "%d. **[%s](%s)** %s" % (n, item["full_name"], item.get("html_url"), meta)
            )
            if desc:
                lines.append("   %s" % desc)
        lines.append("")
        if topic.get("action"):
            lines.append("> 建议：%s" % topic["action"])
            lines.append("")

    # ---- config health check (read-only: never edits topics.json) ----
    lines.append("## 配置体检")
    lines.append("")
    lines.append("| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for d in diag:
        lines.append(
            "| %s | %d | %d | %d | %d | %d | %d | %d |"
            % (
                d["topic"]["label"], d["merged"], d["star_low"], d["star_high"],
                d["name_rej"], d["require_rej"], d["dup"], d["kept"],
            )
        )
    lines.append("")
    sugg = []
    for d in diag:
        t = d["topic"]
        label = t["label"]
        merged = d["merged"] or 1
        if d["star_high"] and d["star_high"] / merged > 0.6:
            sugg.append(
                "- %s：被 max_stars=%s 砍掉 %d/%d（%.0f%%），考虑把 max_stars 上调到 %s"
                % (label, t.get("max_stars"), d["star_high"], merged,
                   d["star_high"] * 100.0 / merged, int(int(t.get("max_stars", 0)) * 1.5))
            )
        if d["require_rej"] / merged > 0.7:
            sugg.append(
                "- %s：require 未命中 %d/%d（%.0f%%），可能过严，考虑放宽 `require` 或加同义词"
                % (label, d["require_rej"], merged, d["require_rej"] * 100.0 / merged)
            )
        if d["name_rej"] / merged > 0.7:
            sugg.append(
                "- %s：仓库名不符 %d/%d（%.0f%%），`name_require` 可能过窄"
                % (label, d["name_rej"], merged, d["name_rej"] * 100.0 / merged)
            )
        if d["kept"] < 3:
            sugg.append(
                "- %s：入选仅 %d 条，候选偏少；可下调 min_stars（当前 %s）或补一条查询词"
                % (label, d["kept"], t.get("min_stars"))
            )
        if d["kept"] > 40:
            sugg.append(
                "- %s：入选 %d 条偏多；可调高 min_stars（当前 %s）或收紧 keywords"
                % (label, d["kept"], t.get("min_stars"))
            )
    lines.append("_只统计，不改配置；改动需人工确认后改 `topics.json`。_")
    lines.append("")
    if sugg:
        for s in sugg:
            lines.append(s)
    else:
        lines.append("- 各方向入选量在 3–40 区间，本轮无需调整。")
    lines.append("")

    body = "\n".join(lines) + "\n"
    target = os.path.join(args.out, "%s.md" % today)
    if total_new == 0 and os.path.exists(target):
        # Re-run of the same day after a schedule retry: keep the earlier
        # digest, do not overwrite it with an empty "nothing new" one.
        with open(target, "r", encoding="utf-8") as fh:
            write_text(os.path.join(args.out, "latest.md"), fh.read())
        print("[skip] no new items; keeping existing digest for %s" % today)
    else:
        write_text(target, body)
        write_text(os.path.join(args.out, "latest.md"), body)
    build_index(args.out, limit=int(cfg.get("index_limit", 30)))

    state["updated"] = now_cst().strftime("%Y-%m-%d %H:%M")
    state["last_run"] = {"new": total_new, "skipped": skipped, "topics": len(cfg["topics"])}
    os.makedirs(os.path.dirname(args.state) or ".", exist_ok=True)
    with open(args.state, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(state, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")

    print("digest written for %s: new=%d skipped=%d" % (today, total_new, skipped))

    if args.issue and token and repo_slug:
        already = state.setdefault("issues", {}).get(today)
        if not already:
            existing = gh_get(
                "%s/repos/%s/issues?state=all&per_page=50" % (API, repo_slug), token
            )
            hits = [
                it.get("number")
                for it in (existing or [])
                if str(it.get("title", "")).startswith("[daily] %s" % today)
                and it.get("number")
            ]
            if hits:
                already = str(min(hits))
                state["issues"][today] = already
        candidates = [n for n in new_items if n["score"] >= args.min_score]
        if already:
            print("issue already opened today (%s), skip" % already)
        elif not candidates:
            print("no issue: no new item above %.1f" % args.min_score)
        else:
            candidates.sort(key=lambda n: n["score"], reverse=True)
            lines = [
                "自动化日报 %s 的高分新条目。逐条读 README 再决定，别直接装。" % today,
                "",
            ]
            for n in candidates[:6]:
                lines.append(
                    "- [ ] [%s](%s) ★%s — %s"
                    % (
                        n["full"],
                        n["url"],
                        stars_label(n["stars"]),
                        (n["desc"] or "")[:100],
                    )
                )
                if n["action"]:
                    lines.append("  - 动作：%s" % n["action"])
            payload = {
                "title": "[daily] %s · %d 条待筛" % (today, len(candidates[:6])),
                "body": "\n".join(lines),
                "labels": [],
            }
            created = gh_post(
                "%s/repos/%s/issues" % (API, repo_slug), token, payload
            )
            if created:
                state["issues"][today] = str(created.get("number"))
                print("issue #%s created" % created.get("number"))
                with open(args.state, "w", encoding="utf-8", newline="\n") as fh:
                    json.dump(state, fh, ensure_ascii=False, indent=1, sort_keys=True)
                    fh.write("\n")

    if args.notion or args.notion_dry:
        n_token = os.environ.get("NOTION_TOKEN") or ""
        db = args.notion_db or os.environ.get("NOTION_DB") or ""
        limit = max(1, int(args.notion_limit))
        if args.notion_dry:
            notion_push(db, n_token, sections, today, limit, dry=True)
        elif not n_token or not db:
            print("[notion] skip: NOTION_TOKEN / NOTION_DB not set", file=sys.stderr)
        else:
            notion_push(db, n_token, sections, today, limit)


if __name__ == "__main__":
    main()
