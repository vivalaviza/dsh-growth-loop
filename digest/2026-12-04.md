# 每日增长摘要 · 2026-12-04

> 自动生成 19:58 (Asia/Shanghai) · 7 个方向 · 新上榜 63 条 / 去重跳过 70 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `841f76d` 2026-11-28
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.47.0` 2026-12-02

## 1. ComfyUI 优化

1. **[ExponentialML/ComfyUI_Native_DynamiCrafter](https://github.com/ExponentialML/ComfyUI_Native_DynamiCrafter)** ★113 · 909 天前更新 · `node`
   DynamiCrafter that works natively with ComfyUI's nodes, optimizations, and more.
2. **[1038lab/ComfyUI-MiniMax-Remover](https://github.com/1038lab/ComfyUI-MiniMax-Remover)** ★100 · 524 天前更新 · `node`
   ComfyUI-MiniMax-Remover is a custom node for ComfyUI that enables fast and efficient object removal using m...
3. **[Cordux/ComfyUI-Wan2.2-workflow](https://github.com/Cordux/ComfyUI-Wan2.2-workflow)** ★73 · 311 天前更新 · `vram`
   A ComfyUI Workflow for low vram users
4. **[ai-joe-git/ComfyUI-Intel-Arc-Clean-Install-Windows-venv-XPU-](https://github.com/ai-joe-git/ComfyUI-Intel-Arc-Clean-Install-Windows-venv-XPU-)** ★161 · 296 天前更新
   Fully automated installation scripts for ComfyUI optimized for Intel Arc GPUs (A-Series) and Intel Core Ult...
5. **[mercu-lore/-Multiple-Angle-Camera-Control](https://github.com/mercu-lore/-Multiple-Angle-Camera-Control)** ★113 · 380 天前更新
   Advanced camera control prompt generator for ComfyUI, optimized for dx8152's MultiAngle LoRA. Simplifies mu...

> 建议：先读 README 与 issues，判断能否替换现有节点或降低显存；不直接覆盖 D:\ComfyUI。

## 2. DSH 插件与工作流

1. **[NanmiCoder/dsh-agent-teams](https://github.com/NanmiCoder/dsh-agent-teams)** ★3.2k · 3 天前更新 · `plugin` · `harness` · `dsh` · `agent`
   DeepSeek Harness 的 Agent Teams 多智能体协作插件，支持多个 AI Agent 组成团队，协同完成复杂任务，实现任务分配、并行执行、成员通信与团队协作。 AgentTeams plugi...
2. **[sixtysevenlf/dsh-blender-plugin](https://github.com/sixtysevenlf/dsh-blender-plugin)** ★2.4k · 今天更新 · `plugin` · `dsh` · `tool` · `skill`
   DSH × Blender 直连插件 v3.0.6：15 个模型工具让 AI 驱动 GUI Blender（视口 / 自定义视角 / 无头 worker / 作业层 / 事务回滚 / 配方库），34 family ...
3. **[PC2005-cloud/dsh-pet](https://github.com/PC2005-cloud/dsh-pet)** ★7.0k · 今天更新 · `plugin` · `harness` · `dsh`
   DSH 桌面宠物：一行命令装好即用的透明动画小桌宠，支持多开、大小位置随心配置；还内置 DIY 素材链，能用 AI 视频自造专属宠物
4. **[T-Auto/dsh-ops](https://github.com/T-Auto/dsh-ops)** ★6.1k · 昨天更新 · `plugin` · `dsh` · `tool`
   A toolkit for low-level operations in DSH, designed to reduce token usage and task execution time / DSH 底层操...
5. **[dsh-tauri/deepseek-harness-desktop](https://github.com/dsh-tauri/deepseek-harness-desktop)** ★3.8k · 今天更新 · `plugin` · `harness` · `dsh`
   DSH Tauri 桌面版 | Better DSH desktop, zero environment setup, preset plugins, Windows / macOS / Linux.

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[deepseek-ai/DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR)** ★24.2k · 311 天前更新 · `compress` · `context`
   Contexts Optical Compression
2. **[karanb192/cache-tax](https://github.com/karanb192/cache-tax)** ★486 · 昨天更新 · `cache`
   Keep Claude Code’s prompt cache warm during breaks and show the estimated cost before a cold send.
3. **[ghuntley/underclass](https://github.com/ghuntley/underclass)** ★304 · 2 天前更新 · `cache`
   underclass: an OpenAI-compatible pooling proxy that pins sessions to one account (prompt cache stays warm),...
4. **[HeyCubit/effortless](https://github.com/HeyCubit/effortless)** ★378 · 41 天前更新 · `cache`
   Mods for Claude Code. effortless picks the reasoning effort for every prompt and shows the cache countdown....
5. **[SqueezeAILab/KVQuant](https://github.com/SqueezeAILab/KVQuant)** ★437 · 843 天前更新 · `compress` · `cache` · `context` · `kv`
   [NeurIPS 2024] KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[HumanSignal/Adala](https://github.com/HumanSignal/Adala)** ★1.7k · 4 天前更新 · `autonomous`
   Adala: Autonomous DAta (Labeling) Agent framework
2. **[agentuniverse-ai/agentUniverse](https://github.com/agentuniverse-ai/agentUniverse)** ★2.4k · 40 天前更新 · `autonomous`
   agentUniverse is a LLM multi-agent framework that allows developers to easily build multi-agent applications.
3. **[hexo-ai/sia](https://github.com/hexo-ai/sia)** ★2.2k · 99 天前更新 · `autonomous` · `self`
   SIA is a Self Improving AI framework to autonomously improve the performance of any AI system (Model / Agen...
4. **[humanlayer/12-factor-agents](https://github.com/humanlayer/12-factor-agents)** ★27.6k · 438 天前更新 · `memory`
   What are the principles we can use to build LLM-powered software that is actually good enough to put in the...
5. **[aiwaves-cn/agents](https://github.com/aiwaves-cn/agents)** ★6.0k · 799 天前更新 · `autonomous` · `self`
   An Open-source Framework for Data-centric, Self-evolving Autonomous Language Agents

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[thinkingjimmy/Learning-Prompt](https://github.com/thinkingjimmy/Learning-Prompt)** ★5.3k · 11 天前更新 · `gpt` · `prompt`
   Free prompt engineering online course. ChatGPT and Midjourney tutorials are now included!
2. **[NirDiamant/Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering)** ★7.9k · 34 天前更新 · `gpt` · `prompt`
   22 prompt engineering techniques with hands-on Jupyter Notebook tutorials, from fundamental concepts to adv...
3. **[mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)** ★37.1k · 95 天前更新 · `gemini` · `cli`
   817 structured cybersecurity skills for AI agents · Mapped to 6 frameworks: MITRE ATT&CK, NIST CSF 2.0, MIT...
4. **[yaojingang/yao-open-prompts](https://github.com/yaojingang/yao-open-prompts)** ★3.0k · 57 天前更新 · `prompt`
   Practical bilingual AI prompt library for prompt engineering, work, learning, content, marketing, and every...
5. **[brexhq/prompt-engineering](https://github.com/brexhq/prompt-engineering)** ★9.6k · 1138 天前更新 · `gpt` · `prompt`
   Tips and tricks for working with Large Language Models like OpenAI's GPT-4.

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[Kyvin-Guan/markdownFly](https://github.com/Kyvin-Guan/markdownFly)** ★52 · 58 天前更新 · `ppt` · `pptx` · `slide`
   An AI-friendly CLI tool converting Markdown to standard PPTX slides, with multi-language code highlighting ...
2. **[officecli/officecli](https://github.com/officecli/officecli)** ★116 · 116 天前更新 · `ppt` · `pptx` · `powerpoint`
   OfficeCLI is AI document generation CLI for PPTX, DOCX, XLSX, Reports, and Images. Generate editable Office...
3. **[ShZhao27208/Aut_Sci_Write](https://github.com/ShZhao27208/Aut_Sci_Write)** ★296 · 112 天前更新 · `ppt` · `pptx`
   Academic research skills suite for AI Agent — literature search/download (WoS+Elsevier+Springer), PDF   ext...
4. **[gnuhpc/ppt-master-plus](https://github.com/gnuhpc/ppt-master-plus)** ★119 · 89 天前更新 · `ppt` · `pptx`
   PPT Master Plus skill: editable PPTX generation, beautification, speaker notes, live preview, and templates
5. **[fangyuanopus/literature-report-ppt-builder](https://github.com/fangyuanopus/literature-report-ppt-builder)** ★126 · 146 天前更新 · `ppt` · `pptx` · `presentation`
   Open-source Codex skill for academic literature-report PPT generation

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

1. **[agno-agi/dash](https://github.com/agno-agi/dash)** ★2.3k · 147 天前更新 · `learn`
   A self-learning data agent built with systems engineering principles. It grounds answers in 6 layers of con...
2. **[ghostwright/ghost-os](https://github.com/ghostwright/ghost-os)** ★1.7k · 255 天前更新 · `learn`
   Full computer-use for AI agents. Self-learning workflows. Native macOS. No screenshots required.
3. **[NeoLi00/memX](https://github.com/NeoLi00/memX)** ★400 · 191 天前更新 · `learn` · `memory`
   memX: self-learning, self-maintaining memory plugin for AI agents; native support for claude code, codex, a...
4. **[moltlaunch/cashclaw](https://github.com/moltlaunch/cashclaw)** ★1.2k · 265 天前更新 · `learn`
   An autonomous agent that takes work, does work, gets paid, and gets better at it.
5. **[memodb-io/Acontext](https://github.com/memodb-io/Acontext)** ★3.7k · 40 天前更新 · `skill` · `learn` · `memory`
   Agent Skills as a Memory Layer

> 建议：只取可执行方法（练习回路、复盘格式），落成规则卡，不写空泛愿景。

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 15 | 0 | 0 | 0 | 0 | 10 | 5 |
| DSH 插件与工作流 | 32 | 0 | 4 | 10 | 0 | 10 | 8 |
| 省 token / 上下文 | 26 | 0 | 0 | 0 | 0 | 10 | 16 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 10 | 9 |
| GPT / Gemini 用法 | 30 | 0 | 9 | 0 | 0 | 10 | 11 |
| 学术 PPT | 19 | 0 | 0 | 0 | 0 | 10 | 9 |
| 自主学习 / 自我成长 | 30 | 1 | 1 | 0 | 13 | 10 | 5 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- 各方向入选量在 3–40 区间，本轮无需调整。

