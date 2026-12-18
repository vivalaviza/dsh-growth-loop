# 每日增长摘要 · 2026-12-18

> 自动生成 13:46 (Asia/Shanghai) · 7 个方向 · 新上榜 0 条 / 去重跳过 112 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `9e7a095` 2026-12-17 🆕
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.49.0` 2026-12-15
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.74.1` 2026-12-17 🆕
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.219` 2026-12-06

## 1. ComfyUI 优化

_今日无新增（或全部被去重）。_

## 2. DSH 插件与工作流

1. **[mmparko/dsh-purge](https://github.com/mmparko/dsh-purge)** ★7.2k · 65 天前更新 · `plugin` · `harness` · `dsh`
   DeepSeek Harness 破甲 (mirror of YuJunZhiXue/dsh-purge) — 上游即将删库，此为本仓库全量镜像：含全部分支/73 个 tag/完整提交历史。原作者署名与二开要求见 ...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020](https://github.com/chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020)** ★330 · 979 天前更新 · `compress` · `cache` · `kv`
   NOTICE This repository contains the public FTC SDK for the SKYSTONE (2019-2020) competition season. If you ...
2. **[OpenGVLab/VideoChat-Flash](https://github.com/OpenGVLab/VideoChat-Flash)** ★532 · 152 天前更新 · `compress` · `context`
   [ICLR2026] VideoChat-Flash: Hierarchical Compression for Long-Context Video Modeling
3. **[marv1nnnnn/llm-min.txt](https://github.com/marv1nnnnn/llm-min.txt)** ★672 · 438 天前更新 · `compress` · `context`
   Min.js Style Compression of Tech Docs for LLM Context
4. **[YihangChen-ee/HAC](https://github.com/YihangChen-ee/HAC)** ★342 · 404 天前更新 · `compress` · `context`
   :house:  [ECCV 2024] Pytorch implementation of 'HAC: Hash-grid Assisted Context for 3D Gaussian Splatting C...

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[aiwaves-cn/agents](https://github.com/aiwaves-cn/agents)** ★6.0k · 813 天前更新 · `autonomous` · `self`
   An Open-source Framework for Data-centric, Self-evolving Autonomous Language Agents
2. **[TransformerOptimus/SuperAGI](https://github.com/TransformerOptimus/SuperAGI)** ★17.8k · 694 天前更新 · `autonomous`
   <⚡️> SuperAGI - A dev-first open source autonomous AI agent framework. Enabling developers to build, manage...
3. **[InternScience/SageAgent](https://github.com/InternScience/SageAgent)** ★1.5k · 141 天前更新 · `autonomous`
   InternAgent-1.5: A Unified Agentic Framework for Long-Horizon Autonomous Scientific Discovery
4. **[daveshap/ACE_Framework](https://github.com/daveshap/ACE_Framework)** ★1.5k · 1005 天前更新 · `autonomous`
   ACE (Autonomous Cognitive Entities) - 100% local and open source autonomous agents

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[jasontang-ai/Context-Engineering](https://github.com/jasontang-ai/Context-Engineering)** ★9.3k · 294 天前更新 · `prompt`
   "Context engineering is the delicate art and science of filling the context window with just the right info...
2. **[microsoft/promptbase](https://github.com/microsoft/promptbase)** ★5.8k · 926 天前更新 · `prompt`
   All things prompt engineering
3. **[Meirtz/Awesome-Context-Engineering](https://github.com/Meirtz/Awesome-Context-Engineering)** ★3.4k · 204 天前更新 · `prompt`
   🔥 Comprehensive survey on Context Engineering: from prompt engineering to production-grade AI systems. hund...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[GARCH-QUANT/garch-nature-paper2ppt](https://github.com/GARCH-QUANT/garch-nature-paper2ppt)** ★57 · 216 天前更新 · `ppt` · `pptx` · `slide`
   Build Nature-style Chinese PPTX from academic papers — argument-driven slide generation
2. **[rezoo/movis](https://github.com/rezoo/movis)** ★488 · 936 天前更新 · `presentation`
   Python library for video editing, presentation video generation, motion graphics, shader art coding, and ot...
3. **[reasoncorp/dossier](https://github.com/reasoncorp/dossier)** ★382 · 426 天前更新 · `presentation`
   Ruby-based report generation/presentation Rails engine.

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

_今日无新增（或全部被去重）。_

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 16 | 0 | 0 | 0 | 0 | 16 | 0 |
| DSH 插件与工作流 | 32 | 0 | 5 | 10 | 0 | 16 | 1 |
| 省 token / 上下文 | 26 | 0 | 0 | 0 | 6 | 16 | 4 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 15 | 4 |
| GPT / Gemini 用法 | 30 | 0 | 10 | 0 | 0 | 17 | 3 |
| 学术 PPT | 19 | 0 | 0 | 0 | 0 | 16 | 3 |
| 自主学习 / 自我成长 | 30 | 0 | 1 | 0 | 13 | 16 | 0 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- ComfyUI 优化：入选仅 0 条，候选偏少；可下调 min_stars（当前 50）或补一条查询词
- DSH 插件与工作流：入选仅 1 条，候选偏少；可下调 min_stars（当前 2）或补一条查询词
- 自主学习 / 自我成长：入选仅 0 条，候选偏少；可下调 min_stars（当前 300）或补一条查询词

