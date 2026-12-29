# 每日增长摘要 · 2026-12-29

> 自动生成 15:34 (Asia/Shanghai) · 7 个方向 · 新上榜 0 条 / 去重跳过 87 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `a27af8b` 2026-12-26
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.50.0` 2026-12-23
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.74.1` 2026-12-17
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.219` 2026-12-06

## 1. ComfyUI 优化

1. **[ExponentialML/ComfyUI_Native_DynamiCrafter](https://github.com/ExponentialML/ComfyUI_Native_DynamiCrafter)** ★114 · 934 天前更新 · `node`
   DynamiCrafter that works natively with ComfyUI's nodes, optimizations, and more.
2. **[1038lab/ComfyUI-MiniMax-Remover](https://github.com/1038lab/ComfyUI-MiniMax-Remover)** ★102 · 549 天前更新 · `node`
   ComfyUI-MiniMax-Remover is a custom node for ComfyUI that enables fast and efficient object removal using m...
3. **[Cordux/ComfyUI-Wan2.2-workflow](https://github.com/Cordux/ComfyUI-Wan2.2-workflow)** ★81 · 336 天前更新 · `vram`
   A ComfyUI Workflow for low vram users
4. **[ai-joe-git/ComfyUI-Intel-Arc-Clean-Install-Windows-venv-XPU-](https://github.com/ai-joe-git/ComfyUI-Intel-Arc-Clean-Install-Windows-venv-XPU-)** ★161 · 321 天前更新
   Fully automated installation scripts for ComfyUI optimized for Intel Arc GPUs (A-Series) and Intel Core Ult...
5. **[mercu-lore/-Multiple-Angle-Camera-Control](https://github.com/mercu-lore/-Multiple-Angle-Camera-Control)** ★114 · 405 天前更新
   Advanced camera control prompt generator for ComfyUI, optimized for dx8152's MultiAngle LoRA. Simplifies mu...

> 建议：先读 README 与 issues，判断能否替换现有节点或降低显存；不直接覆盖 D:\ComfyUI。

## 2. DSH 插件与工作流

1. **[PC2005-cloud/dsh-pet](https://github.com/PC2005-cloud/dsh-pet)** ★7.5k · 昨天更新 · `plugin` · `harness` · `dsh`
   DSH 桌面宠物：一行命令装好即用的透明动画小桌宠，支持多开、大小位置随心配置；还内置 DIY 素材链，能用 AI 视频自造专属宠物
2. **[dsh-tauri/deepseek-harness-desktop](https://github.com/dsh-tauri/deepseek-harness-desktop)** ★3.8k · 今天更新 · `plugin` · `harness` · `dsh`
   DSH Tauri 桌面版 | Better DSH desktop, zero environment setup, preset plugins, Windows / macOS / Linux.
3. **[deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype)** ★25.9k · 55 天前更新 · `dsh` · `agent`
   Towards a More Autonomous Agent System
4. **[yjh051108/dsh-routing-suite](https://github.com/yjh051108/dsh-routing-suite)** ★6.7k · 101 天前更新 · `plugin` · `harness` · `dsh` · `agent`
   dsh-routing-suite — injector + router-standard kit: install the runtime injector first, then the task-aware...
5. **[mmparko/dsh-purge](https://github.com/mmparko/dsh-purge)** ★7.6k · 77 天前更新 · `plugin` · `harness` · `dsh`
   DeepSeek Harness 破甲 (mirror of YuJunZhiXue/dsh-purge) — 上游即将删库，此为本仓库全量镜像：含全部分支/73 个 tag/完整提交历史。原作者署名与二开要求见 ...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[SqueezeAILab/KVQuant](https://github.com/SqueezeAILab/KVQuant)** ★438 · 867 天前更新 · `compress` · `cache` · `context` · `kv`
   [NeurIPS 2024] KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization
2. **[quantumaikr/quant.cpp](https://github.com/quantumaikr/quant.cpp)** ★406 · 246 天前更新 · `compress` · `cache` · `context` · `kv`
   LLM inference with 7x longer context. Pure C, zero dependencies. Lossless KV cache compression + single-hea...
3. **[zszszszsz/.config](https://github.com/zszszszsz/.config)** ★383 · 1180 天前更新 · `token` · `compress` · `cache` · `context`
   # # Automatically generated file; DO NOT EDIT. # OpenWrt Configuration # CONFIG_MODULES=y CONFIG_HAVE_DOT_C...
4. **[thu-coai/Glyph](https://github.com/thu-coai/Glyph)** ★612 · 419 天前更新 · `compress` · `context` · `context window`
   Official Repository for "Glyph: Scaling Context Windows via Visual-Text Compression"
5. **[wilpel/caveman-compression](https://github.com/wilpel/caveman-compression)** ★1.1k · 390 天前更新 · `compress` · `context`
   Caveman Compression is a semantic compression method for LLM contexts. It removes predictable grammar while...

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[agentjido/jido](https://github.com/agentjido/jido)** ★2.0k · 今天更新 · `autonomous`
   🤖 Autonomous agent framework for Elixir. Built for distributed, autonomous behavior and dynamic workflows.
2. **[HumanSignal/Adala](https://github.com/HumanSignal/Adala)** ★1.7k · 今天更新 · `autonomous`
   Adala: Autonomous DAta (Labeling) Agent framework
3. **[agentuniverse-ai/agentUniverse](https://github.com/agentuniverse-ai/agentUniverse)** ★2.4k · 65 天前更新 · `autonomous`
   agentUniverse is a LLM multi-agent framework that allows developers to easily build multi-agent applications.
4. **[hexo-ai/sia](https://github.com/hexo-ai/sia)** ★2.2k · 124 天前更新 · `autonomous` · `self`
   SIA is a Self Improving AI framework to autonomously improve the performance of any AI system (Model / Agen...
5. **[aiwaves-cn/agents](https://github.com/aiwaves-cn/agents)** ★6.0k · 824 天前更新 · `autonomous` · `self`
   An Open-source Framework for Data-centric, Self-evolving Autonomous Language Agents

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[yaojingang/yao-open-prompts](https://github.com/yaojingang/yao-open-prompts)** ★3.0k · 81 天前更新 · `prompt`
   Practical bilingual AI prompt library for prompt engineering, work, learning, content, marketing, and every...
2. **[brexhq/prompt-engineering](https://github.com/brexhq/prompt-engineering)** ★9.6k · 1163 天前更新 · `gpt` · `prompt`
   Tips and tricks for working with Large Language Models like OpenAI's GPT-4.
3. **[trigaten/Learn_Prompting](https://github.com/trigaten/Learn_Prompting)** ★4.7k · 713 天前更新 · `gpt` · `prompt`
   Prompt Engineering, Generative AI, and LLM Guide by Learn Prompting | Join our discord for the largest Prom...
4. **[promptslab/Promptify](https://github.com/promptslab/Promptify)** ★4.6k · 277 天前更新 · `gpt` · `prompt`
   Prompt Engineering | Prompt Versioning | Use GPT or other prompt based models to get structured output. Joi...
5. **[jasontang-ai/Context-Engineering](https://github.com/jasontang-ai/Context-Engineering)** ★9.3k · 305 天前更新 · `prompt`
   "Context engineering is the delicate art and science of filling the context window with just the right info...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[gnuhpc/ppt-master-plus](https://github.com/gnuhpc/ppt-master-plus)** ★130 · 114 天前更新 · `ppt` · `pptx`
   PPT Master Plus skill: editable PPTX generation, beautification, speaker notes, live preview, and templates
2. **[fangyuanopus/literature-report-ppt-builder](https://github.com/fangyuanopus/literature-report-ppt-builder)** ★129 · 170 天前更新 · `ppt` · `pptx` · `presentation`
   Open-source Codex skill for academic literature-report PPT generation
3. **[flyer-Li/paper-analyst](https://github.com/flyer-Li/paper-analyst)** ★77 · 246 天前更新 · `ppt` · `pptx` · `presentation`
   A Claude Code skill for academic paper analysis. Supports 5 analysis modes (quick/standard/extended/present...
4. **[GARCH-QUANT/garch-nature-paper2ppt](https://github.com/GARCH-QUANT/garch-nature-paper2ppt)** ★61 · 228 天前更新 · `ppt` · `pptx` · `slide`
   Build Nature-style Chinese PPTX from academic papers — argument-driven slide generation
5. **[rezoo/movis](https://github.com/rezoo/movis)** ★488 · 947 天前更新 · `presentation`
   Python library for video editing, presentation video generation, motion graphics, shader art coding, and ot...

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

1. **[ghostwright/ghost-os](https://github.com/ghostwright/ghost-os)** ★1.7k · 280 天前更新 · `learn`
   Full computer-use for AI agents. Self-learning workflows. Native macOS. No screenshots required.
2. **[moltlaunch/cashclaw](https://github.com/moltlaunch/cashclaw)** ★1.2k · 290 天前更新 · `learn`
   An autonomous agent that takes work, does work, gets paid, and gets better at it.
3. **[NeoLi00/memX](https://github.com/NeoLi00/memX)** ★372 · 216 天前更新 · `learn` · `memory`
   memX: self-learning, self-maintaining memory plugin for AI agents; native support for claude code, codex, a...
4. **[memodb-io/Acontext](https://github.com/memodb-io/Acontext)** ★3.7k · 65 天前更新 · `skill` · `learn` · `memory`
   Agent Skills as a Memory Layer

> 建议：只取可执行方法（练习回路、复盘格式），落成规则卡，不写空泛愿景。

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 18 | 0 | 0 | 0 | 0 | 13 | 5 |
| DSH 插件与工作流 | 33 | 0 | 5 | 10 | 0 | 13 | 5 |
| 省 token / 上下文 | 27 | 0 | 0 | 0 | 6 | 12 | 9 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 13 | 6 |
| GPT / Gemini 用法 | 30 | 0 | 10 | 0 | 0 | 13 | 7 |
| 学术 PPT | 18 | 0 | 0 | 0 | 0 | 12 | 6 |
| 自主学习 / 自我成长 | 30 | 0 | 1 | 0 | 14 | 11 | 4 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- 各方向入选量在 3–40 区间，本轮无需调整。

