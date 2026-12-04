# 每日增长摘要 · 2026-12-04

> 自动生成 20:00 (Asia/Shanghai) · 7 个方向 · 新上榜 28 条 / 去重跳过 105 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `841f76d` 2026-11-28
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.47.0` 2026-12-02
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.72.0` 2026-12-02
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.218` 2026-11-29

## 1. ComfyUI 优化

_今日无新增（或全部被去重）。_

## 2. DSH 插件与工作流

1. **[deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype)** ★25.1k · 31 天前更新 · `dsh` · `agent`
   Towards a More Autonomous Agent System
2. **[yjh051108/dsh-routing-suite](https://github.com/yjh051108/dsh-routing-suite)** ★7.0k · 76 天前更新 · `plugin` · `harness` · `dsh` · `agent`
   dsh-routing-suite — injector + router-standard kit: install the runtime injector first, then the task-aware...
3. **[mmparko/dsh-purge](https://github.com/mmparko/dsh-purge)** ★6.5k · 52 天前更新 · `plugin` · `harness` · `dsh`
   DeepSeek Harness 破甲 (mirror of YuJunZhiXue/dsh-purge) — 上游即将删库，此为本仓库全量镜像：含全部分支/73 个 tag/完整提交历史。原作者署名与二开要求见 ...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[quantumaikr/quant.cpp](https://github.com/quantumaikr/quant.cpp)** ★405 · 222 天前更新 · `compress` · `cache` · `context` · `kv`
   LLM inference with 7x longer context. Pure C, zero dependencies. Lossless KV cache compression + single-hea...
2. **[zszszszsz/.config](https://github.com/zszszszsz/.config)** ★372 · 1155 天前更新 · `token` · `compress` · `cache` · `context`
   # # Automatically generated file; DO NOT EDIT. # OpenWrt Configuration # CONFIG_MODULES=y CONFIG_HAVE_DOT_C...
3. **[thu-coai/Glyph](https://github.com/thu-coai/Glyph)** ★612 · 394 天前更新 · `compress` · `context` · `context window`
   Official Repository for "Glyph: Scaling Context Windows via Visual-Text Compression"
4. **[cnighswonger/claude-code-cache-fix](https://github.com/cnighswonger/claude-code-cache-fix)** ★449 · 89 天前更新 · `cache`
   Fixes prompt cache regression in Claude Code that causes up to 20x cost increase on resumed sessions
5. **[OpenGVLab/VideoChat-Flash](https://github.com/OpenGVLab/VideoChat-Flash)** ★531 · 138 天前更新 · `compress` · `context`
   [ICLR2026] VideoChat-Flash: Hierarchical Compression for Long-Context Video Modeling

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[TransformerOptimus/SuperAGI](https://github.com/TransformerOptimus/SuperAGI)** ★17.8k · 680 天前更新 · `autonomous`
   <⚡️> SuperAGI - A dev-first open source autonomous AI agent framework. Enabling developers to build, manage...
2. **[InternScience/SageAgent](https://github.com/InternScience/SageAgent)** ★1.5k · 128 天前更新 · `autonomous`
   InternAgent-1.5: A Unified Agentic Framework for Long-Horizon Autonomous Scientific Discovery
3. **[H-mmer/pentest-agents](https://github.com/H-mmer/pentest-agents)** ★1.4k · 175 天前更新 · `autonomous`
   Bug bounty agent framework for Claude Code, Codex, Gemini, Cursor, Windsurf, Copilot, and OpenClaw — 48 age...
4. **[daveshap/ACE_Framework](https://github.com/daveshap/ACE_Framework)** ★1.5k · 991 天前更新 · `autonomous`
   ACE (Autonomous Cognitive Entities) - 100% local and open source autonomous agents

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[trigaten/Learn_Prompting](https://github.com/trigaten/Learn_Prompting)** ★4.7k · 688 天前更新 · `gpt` · `prompt`
   Prompt Engineering, Generative AI, and LLM Guide by Learn Prompting | Join our discord for the largest Prom...
2. **[promptslab/Promptify](https://github.com/promptslab/Promptify)** ★4.6k · 252 天前更新 · `gpt` · `prompt`
   Prompt Engineering | Prompt Versioning | Use GPT or other prompt based models to get structured output. Joi...
3. **[jasontang-ai/Context-Engineering](https://github.com/jasontang-ai/Context-Engineering)** ★9.3k · 280 天前更新 · `prompt`
   "Context engineering is the delicate art and science of filling the context window with just the right info...
4. **[microsoft/promptbase](https://github.com/microsoft/promptbase)** ★5.8k · 912 天前更新 · `prompt`
   All things prompt engineering
5. **[Codium-ai/AlphaCodium](https://github.com/Codium-ai/AlphaCodium)** ★4.0k · 738 天前更新 · `prompt`
   Official implementation for the paper: "Code Generation with AlphaCodium: From Prompt Engineering to Flow E...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[flyer-Li/paper-analyst](https://github.com/flyer-Li/paper-analyst)** ★76 · 222 天前更新 · `ppt` · `pptx` · `presentation`
   A Claude Code skill for academic paper analysis. Supports 5 analysis modes (quick/standard/extended/present...
2. **[GARCH-QUANT/garch-nature-paper2ppt](https://github.com/GARCH-QUANT/garch-nature-paper2ppt)** ★52 · 203 天前更新 · `ppt` · `pptx` · `slide`
   Build Nature-style Chinese PPTX from academic papers — argument-driven slide generation
3. **[rezoo/movis](https://github.com/rezoo/movis)** ★488 · 922 天前更新 · `presentation`
   Python library for video editing, presentation video generation, motion graphics, shader art coding, and ot...
4. **[reasoncorp/dossier](https://github.com/reasoncorp/dossier)** ★382 · 412 天前更新 · `presentation`
   Ruby-based report generation/presentation Rails engine.

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

_今日无新增（或全部被去重）。_

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 15 | 0 | 0 | 0 | 0 | 15 | 0 |
| DSH 插件与工作流 | 32 | 0 | 4 | 10 | 0 | 15 | 3 |
| 省 token / 上下文 | 26 | 0 | 0 | 0 | 0 | 15 | 11 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 15 | 4 |
| GPT / Gemini 用法 | 30 | 0 | 9 | 0 | 0 | 15 | 6 |
| 学术 PPT | 19 | 0 | 0 | 0 | 0 | 15 | 4 |
| 自主学习 / 自我成长 | 30 | 1 | 1 | 0 | 13 | 15 | 0 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- ComfyUI 优化：入选仅 0 条，候选偏少；可下调 min_stars（当前 50）或补一条查询词
- 自主学习 / 自我成长：入选仅 0 条，候选偏少；可下调 min_stars（当前 300）或补一条查询词

