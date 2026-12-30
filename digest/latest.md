# 每日增长摘要 · 2026-12-30

> 自动生成 15:02 (Asia/Shanghai) · 7 个方向 · 新上榜 0 条 / 去重跳过 119 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `c66d095` 2026-12-29 🆕
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.50.0` 2026-12-23
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.74.1` 2026-12-17
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.219` 2026-12-06

## 1. ComfyUI 优化

_今日无新增（或全部被去重）。_

## 2. DSH 插件与工作流

1. **[sixtysevenlf/dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin)** ★2.6k · 今天更新 · `plugin` · `dsh` · `tool` · `skill`
   DSH × Blender 直连插件 v3.0.6：15 个模型工具让 AI 驱动 GUI Blender（视口 / 自定义视角 / 无头 worker / 作业层 / 事务回滚 / 配方库），34 family ...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020](https://github.com/chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020)** ★336 · 992 天前更新 · `compress` · `cache` · `kv`
   NOTICE This repository contains the public FTC SDK for the SKYSTONE (2019-2020) competition season. If you ...
2. **[OpenGVLab/VideoChat-Flash](https://github.com/OpenGVLab/VideoChat-Flash)** ★533 · 164 天前更新 · `compress` · `context`
   [ICLR2026] VideoChat-Flash: Hierarchical Compression for Long-Context Video Modeling
3. **[marv1nnnnn/llm-min.txt](https://github.com/marv1nnnnn/llm-min.txt)** ★672 · 450 天前更新 · `compress` · `context`
   Min.js Style Compression of Tech Docs for LLM Context
4. **[YihangChen-ee/HAC](https://github.com/YihangChen-ee/HAC)** ★341 · 416 天前更新 · `compress` · `context`
   :house:  [ECCV 2024] Pytorch implementation of 'HAC: Hash-grid Assisted Context for 3D Gaussian Splatting C...

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[TransformerOptimus/SuperAGI](https://github.com/TransformerOptimus/SuperAGI)** ★17.8k · 706 天前更新 · `autonomous`
   <⚡️> SuperAGI - A dev-first open source autonomous AI agent framework. Enabling developers to build, manage...

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)** ★31.7k · 今天更新 · `gemini` · `cli`
   Open-source AI coding agent for terminal, IDE, desktop, browser & chat — MCP, subagents, skills, multi-mode...
2. **[microsoft/promptbase](https://github.com/microsoft/promptbase)** ★5.8k · 938 天前更新 · `prompt`
   All things prompt engineering
3. **[Meirtz/Awesome-Context-Engineering](https://github.com/Meirtz/Awesome-Context-Engineering)** ★3.4k · 216 天前更新 · `prompt`
   🔥 Comprehensive survey on Context Engineering: from prompt engineering to production-grade AI systems. hund...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[officecli/officecli](https://github.com/officecli/officecli)** ★116 · 21 天前更新 · `ppt` · `pptx` · `powerpoint`
   OfficeCLI is AI document generation CLI for PPTX, DOCX, XLSX, Reports, and Images. Generate editable Office...
2. **[reasoncorp/dossier](https://github.com/reasoncorp/dossier)** ★382 · 438 天前更新 · `presentation`
   Ruby-based report generation/presentation Rails engine.

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

_今日无新增（或全部被去重）。_

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 18 | 0 | 0 | 0 | 0 | 18 | 0 |
| DSH 插件与工作流 | 33 | 0 | 5 | 10 | 0 | 17 | 1 |
| 省 token / 上下文 | 27 | 0 | 0 | 0 | 6 | 17 | 4 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 18 | 1 |
| GPT / Gemini 用法 | 30 | 0 | 10 | 0 | 0 | 17 | 3 |
| 学术 PPT | 18 | 0 | 0 | 0 | 0 | 16 | 2 |
| 自主学习 / 自我成长 | 30 | 0 | 1 | 0 | 13 | 16 | 0 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- ComfyUI 优化：入选仅 0 条，候选偏少；可下调 min_stars（当前 50）或补一条查询词
- DSH 插件与工作流：入选仅 1 条，候选偏少；可下调 min_stars（当前 2）或补一条查询词
- 自主性与记忆：入选仅 1 条，候选偏少；可下调 min_stars（当前 500）或补一条查询词
- 学术 PPT：入选仅 2 条，候选偏少；可下调 min_stars（当前 50）或补一条查询词
- 自主学习 / 自我成长：入选仅 0 条，候选偏少；可下调 min_stars（当前 300）或补一条查询词

