# 每日增长摘要 · 2026-12-17

> 自动生成 14:25 (Asia/Shanghai) · 7 个方向 · 新上榜 1 条 / 去重跳过 78 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `d87fa15` 2026-12-16
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.49.0` 2026-12-15
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.74.0` 2026-12-15
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.219` 2026-12-06

## 1. ComfyUI 优化

1. **[ExponentialML/ComfyUI_Native_DynamiCrafter](https://github.com/ExponentialML/ComfyUI_Native_DynamiCrafter)** ★113 · 922 天前更新 · `node`
   DynamiCrafter that works natively with ComfyUI's nodes, optimizations, and more.
2. **[1038lab/ComfyUI-MiniMax-Remover](https://github.com/1038lab/ComfyUI-MiniMax-Remover)** ★102 · 537 天前更新 · `node`
   ComfyUI-MiniMax-Remover is a custom node for ComfyUI that enables fast and efficient object removal using m...
3. **[Cordux/ComfyUI-Wan2.2-workflow](https://github.com/Cordux/ComfyUI-Wan2.2-workflow)** ★78 · 324 天前更新 · `vram`
   A ComfyUI Workflow for low vram users
4. **[ai-joe-git/ComfyUI-Intel-Arc-Clean-Install-Windows-venv-XPU-](https://github.com/ai-joe-git/ComfyUI-Intel-Arc-Clean-Install-Windows-venv-XPU-)** ★161 · 309 天前更新
   Fully automated installation scripts for ComfyUI optimized for Intel Arc GPUs (A-Series) and Intel Core Ult...
5. **[mercu-lore/-Multiple-Angle-Camera-Control](https://github.com/mercu-lore/-Multiple-Angle-Camera-Control)** ★113 · 393 天前更新
   Advanced camera control prompt generator for ComfyUI, optimized for dx8152's MultiAngle LoRA. Simplifies mu...

> 建议：先读 README 与 issues，判断能否替换现有节点或降低显存；不直接覆盖 D:\ComfyUI。

## 2. DSH 插件与工作流

1. **[PC2005-cloud/dsh-pet](https://github.com/PC2005-cloud/dsh-pet)** ★7.3k · 5 天前更新 · `plugin` · `harness` · `dsh`
   DSH 桌面宠物：一行命令装好即用的透明动画小桌宠，支持多开、大小位置随心配置；还内置 DIY 素材链，能用 AI 视频自造专属宠物
2. **[T-Auto/dsh-ops](https://github.com/T-Auto/dsh-ops)** ★6.4k · 昨天更新 · `plugin` · `dsh` · `tool`
   A toolkit for low-level operations in DSH, designed to reduce token usage and task execution time / DSH 底层操...
3. **[dsh-tauri/deepseek-harness-desktop](https://github.com/dsh-tauri/deepseek-harness-desktop)** ★3.7k · 今天更新 · `plugin` · `harness` · `dsh`
   DSH Tauri 桌面版 | Better DSH desktop, zero environment setup, preset plugins, Windows / macOS / Linux.
4. **[deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype)** ★25.6k · 43 天前更新 · `dsh` · `agent`
   Towards a More Autonomous Agent System
5. **[yjh051108/dsh-routing-suite](https://github.com/yjh051108/dsh-routing-suite)** ★7.0k · 89 天前更新 · `plugin` · `harness` · `dsh` · `agent`
   dsh-routing-suite — injector + router-standard kit: install the runtime injector first, then the task-aware...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[SqueezeAILab/KVQuant](https://github.com/SqueezeAILab/KVQuant)** ★438 · 855 天前更新 · `compress` · `cache` · `context` · `kv`
   [NeurIPS 2024] KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization
2. **[quantumaikr/quant.cpp](https://github.com/quantumaikr/quant.cpp)** ★405 · 234 天前更新 · `compress` · `cache` · `context` · `kv`
   LLM inference with 7x longer context. Pure C, zero dependencies. Lossless KV cache compression + single-hea...
3. **[zszszszsz/.config](https://github.com/zszszszsz/.config)** ★375 · 1168 天前更新 · `token` · `compress` · `cache` · `context`
   # # Automatically generated file; DO NOT EDIT. # OpenWrt Configuration # CONFIG_MODULES=y CONFIG_HAVE_DOT_C...
4. **[thu-coai/Glyph](https://github.com/thu-coai/Glyph)** ★611 · 407 天前更新 · `compress` · `context` · `context window`
   Official Repository for "Glyph: Scaling Context Windows via Visual-Text Compression"
5. **[wilpel/caveman-compression](https://github.com/wilpel/caveman-compression)** ★1.1k · 378 天前更新 · `compress` · `context`
   Caveman Compression is a semantic compression method for LLM contexts. It removes predictable grammar while...

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[future-agi/omega](https://github.com/future-agi/omega)** ★1.6k · 今天更新 · `autonomous` · `self`
   Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams...
2. **[HumanSignal/Adala](https://github.com/HumanSignal/Adala)** ★1.7k · 9 天前更新 · `autonomous`
   Adala: Autonomous DAta (Labeling) Agent framework
3. **[agentuniverse-ai/agentUniverse](https://github.com/agentuniverse-ai/agentUniverse)** ★2.4k · 53 天前更新 · `autonomous`
   agentUniverse is a LLM multi-agent framework that allows developers to easily build multi-agent applications.
4. **[hexo-ai/sia](https://github.com/hexo-ai/sia)** ★2.2k · 112 天前更新 · `autonomous` · `self`
   SIA is a Self Improving AI framework to autonomously improve the performance of any AI system (Model / Agen...
5. **[humanlayer/12-factor-agents](https://github.com/humanlayer/12-factor-agents)** ★27.7k · 451 天前更新 · `memory`
   What are the principles we can use to build LLM-powered software that is actually good enough to put in the...

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[Codium-ai/AlphaCodium](https://github.com/Codium-ai/AlphaCodium)** ★4.0k · 今天更新 · `prompt`
   Official implementation for the paper: "Code Generation with AlphaCodium: From Prompt Engineering to Flow E...
2. **[yaojingang/yao-open-prompts](https://github.com/yaojingang/yao-open-prompts)** ★3.0k · 69 天前更新 · `prompt`
   Practical bilingual AI prompt library for prompt engineering, work, learning, content, marketing, and every...
3. **[brexhq/prompt-engineering](https://github.com/brexhq/prompt-engineering)** ★9.6k · 1151 天前更新 · `gpt` · `prompt`
   Tips and tricks for working with Large Language Models like OpenAI's GPT-4.
4. **[trigaten/Learn_Prompting](https://github.com/trigaten/Learn_Prompting)** ★4.8k · 701 天前更新 · `gpt` · `prompt`
   Prompt Engineering, Generative AI, and LLM Guide by Learn Prompting | Join our discord for the largest Prom...
5. **[promptslab/Promptify](https://github.com/promptslab/Promptify)** ★4.6k · 265 天前更新 · `gpt` · `prompt`
   Prompt Engineering | Prompt Versioning | Use GPT or other prompt based models to get structured output. Joi...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[huangserva/3DCellForge](https://github.com/huangserva/3DCellForge)** ★2.7k · 今天更新 · `presentation`
   AI-powered interactive 3D model generation, inspection, and presentation studio.
2. **[Kyvin-Guan/markdownFly](https://github.com/Kyvin-Guan/markdownFly)** ★50 · 71 天前更新 · `ppt` · `pptx` · `slide`
   An AI-friendly CLI tool converting Markdown to standard PPTX slides, with multi-language code highlighting ...
3. **[gnuhpc/ppt-master-plus](https://github.com/gnuhpc/ppt-master-plus)** ★126 · 102 天前更新 · `ppt` · `pptx`
   PPT Master Plus skill: editable PPTX generation, beautification, speaker notes, live preview, and templates
4. **[fangyuanopus/literature-report-ppt-builder](https://github.com/fangyuanopus/literature-report-ppt-builder)** ★128 · 158 天前更新 · `ppt` · `pptx` · `presentation`
   Open-source Codex skill for academic literature-report PPT generation
5. **[flyer-Li/paper-analyst](https://github.com/flyer-Li/paper-analyst)** ★77 · 234 天前更新 · `ppt` · `pptx` · `presentation`
   A Claude Code skill for academic paper analysis. Supports 5 analysis modes (quick/standard/extended/present...

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

1. **[agentrq/agentrq](https://github.com/agentrq/agentrq)** ★1.2k · 今天更新 · `skill` · `learn` · `memory`
   AgentRQ: Self-learning task manager and orchestrator for AI Agents. Self-hosted! Control your own agents fr...
2. **[moltlaunch/cashclaw](https://github.com/moltlaunch/cashclaw)** ★1.2k · 278 天前更新 · `learn`
   An autonomous agent that takes work, does work, gets paid, and gets better at it.
3. **[NeoLi00/memX](https://github.com/NeoLi00/memX)** ★372 · 204 天前更新 · `learn` · `memory`
   memX: self-learning, self-maintaining memory plugin for AI agents; native support for claude code, codex, a...
4. **[memodb-io/Acontext](https://github.com/memodb-io/Acontext)** ★3.7k · 53 天前更新 · `skill` · `learn` · `memory`
   Agent Skills as a Memory Layer

> 建议：只取可执行方法（练习回路、复盘格式），落成规则卡，不写空泛愿景。

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 16 | 0 | 0 | 0 | 0 | 11 | 5 |
| DSH 插件与工作流 | 32 | 0 | 5 | 10 | 0 | 11 | 6 |
| 省 token / 上下文 | 26 | 0 | 0 | 0 | 6 | 11 | 9 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 10 | 9 |
| GPT / Gemini 用法 | 30 | 0 | 10 | 0 | 0 | 12 | 8 |
| 学术 PPT | 19 | 0 | 0 | 0 | 0 | 11 | 8 |
| 自主学习 / 自我成长 | 30 | 0 | 1 | 0 | 13 | 12 | 4 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- 各方向入选量在 3–40 区间，本轮无需调整。

