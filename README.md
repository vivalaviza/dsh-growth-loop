# dsh-growth-loop

每天 08:30（Asia/Shanghai）在 GitHub Actions 上跑一次，从 GitHub 搜罗七个方向的新内容，产出**可筛选的候选清单**和一个**当日待办 Issue**。

- 方向：ComfyUI 优化 / DSH 插件 / 省 token / 自主性与记忆 / GPT·Gemini 用法 / 学术 PPT / 自主学习
- 零成本：不用 LLM，评分靠星数、更新时间和关键词命中；Actions 公共仓库免费额度足够
- 去重：`state/seen.json` 记住上过榜的仓库，10 天内不重复；星数明显上涨才重新上榜
- 上游跟踪：`topics.json` 里的 `watch` 列表会报告新 release / 新提交

## 每天产出

| 文件 / 位置 | 内容 |
|---|---|
| `digest/YYYY-MM-DD.md` | 当日摘要，按方向分组，每条带星数、更新时间、命中关键词、一句话描述 |
| `digest/latest.md` | 最新一份，方便直接读取 |
| `digest/INDEX.md` | 最近 30 天索引 |
| Issue `[daily] ...` | 只放高分新条目，勾选框形式，当待办队列用 |
| `state/seen.json` | 去重与上游版本记忆，提交回仓库 |

## 一次性部署（约 3 分钟）

1. **建 PAT**：GitHub → Settings → Developer settings → Personal access tokens → **Tokens (classic)** → 勾 `repo` 和 `workflow` → 生成，复制 `ghp_...`。
2. **本机发布**（不需要 git；默认执行策略会拦 .ps1，必须带 Bypass）：
   ```powershell
   cd <本仓库目录>
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\publish.ps1 -Token 'ghp_xxxx' -Repo 'dsh-growth-loop'
   ```
   脚本会：校验 token → 建仓库（已存在则跳过）→ 逐个文件走 Contents API 上传 → 打印 Actions 地址。
3. **手动跑一次**：打开 Actions → `daily-digest` → `Run workflow`。约 1 分钟出第一次 digest，并开一个 Issue。

之后每天 00:30 UTC（08:30 北京时间）自动执行。第一次定时触发可能延迟几分钟，属正常。

## 日常使用（本机取货）

```powershell
curl.exe -s https://raw.githubusercontent.com/<owner>/dsh-growth-loop/main/digest/latest.md
```

读完只挑 1–2 条落地，别一次全装。落地前先看该仓库 README 与 issues 里的 breaking change。

## 维护

- 改方向/查询词/最低星数：编辑 `topics.json`，下一次运行生效。
- 加跟踪仓库：`watch` 数组加 `{ "repo": "owner/name", "note": "..." }`。
- 当天想重跑：Actions → Run workflow（会覆盖当日 digest；Issue 同日不会重复开）。
- 疑似配额问题：Actions 内置 `GITHUB_TOKEN` 搜索限额 30 次/分钟，7 个方向 × 2 条查询 = 14 次，够用。

## 限制（写清楚，别指望它做不到的事）

- **碰不到本机**：`D:\dsh-lazy`、ComfyUI `:8188`、NapCat `:3001` 云端一律访问不到。它只产出候选与建议，落地必须回到本机会话。
- **只搜 GitHub**：arXiv、HuggingFace、官方博客不在覆盖范围；需要时加 RSS 源再扩展脚本。
- **不做语义判断**：关键词命中会误报，desc 也可能夸大。评分只用来排序，不代表质量。

## 安全

- PAT 只在 `publish.ps1` 的本次调用里用，不写入任何文件；公开仓库不提交它。
- 公开仓库里 `profile/local-profile.md` 是刻意脱敏后的环境摘要，别往里加密码、路径里的用户名、token。
