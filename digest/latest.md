# 每日增长摘要 · 2026-12-28

> 自动生成 15:15 (Asia/Shanghai) · 7 个方向 · 新上榜 0 条 / 去重跳过 64 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `a27af8b` 2026-12-26
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.50.0` 2026-12-23
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.74.1` 2026-12-17
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.219` 2026-12-06

## 1. ComfyUI 优化

1. **[wjluoxiao/XB_ToolBox](https://github.com/wjluoxiao/XB_ToolBox)** ★524 · 今天更新 · `node`
   XB_ToolBox: An easy-to-use ComfyUI custom node suite that streamlines workflow generation. Featuring exclus...
2. **[no8d/ComfyUI-NO8D-controls](https://github.com/no8d/ComfyUI-NO8D-controls)** ★330 · 今天更新 · `node`
   This is a set of high-efficiency custom nodes covering prompt writing to final image generation. By optimiz...
3. **[shiimizu/ComfyUI-TiledDiffusion](https://github.com/shiimizu/ComfyUI-TiledDiffusion)** ★548 · 649 天前更新 · `vram` · `tiled`
   Tiled Diffusion, MultiDiffusion, Mixture of Diffusers, and optimized VAE
4. **[luguoli/ComfyUI-Qwen-Image-Integrated-KSampler](https://github.com/luguoli/ComfyUI-Qwen-Image-Integrated-KSampler)** ★245 · 373 天前更新 · `vram` · `node`
   Qwen Image Integrated KSampler, intelligent multimodal sampler, support Z-Image, optimizes official offset ...
5. **[aistudynow/Comfyui-HunyuanFoley](https://github.com/aistudynow/Comfyui-HunyuanFoley)** ★64 · 470 天前更新 · `vram` · `node`
   Comfyui Nodes HunyuanVideo-Foley Low Vram: Multimodal Diffusion with Representation Alignment for High-Fide...

> 建议：先读 README 与 issues，判断能否替换现有节点或降低显存；不直接覆盖 D:\ComfyUI。

## 2. DSH 插件与工作流

1. **[awesome-dsh-plugin/awesome-dsh-plugin](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin)** ★27.2k · 今天更新 · `plugin` · `harness` · `dsh`
   A curated list of plugins for DeepSeek Harness (dsh) · DeepSeek Harness 插件精选列表
2. **[bowenliang123/dsh-context](https://github.com/bowenliang123/dsh-context)** ★5.8k · 今天更新 · `plugin` · `harness` · `dsh` · `agent`
   DeepSeek Harness officially recommended - a context insight plugin, for context composition, evolution and ...
3. **[dsh-market/dsh-market](https://github.com/dsh-market/dsh-market)** ★15.6k · 今天更新 · `plugin` · `harness` · `dsh`
   The plugin market inside DeepSeek Harness — browse, search, one-click install · DSH 可视化插件市场
4. **[zhu1090093659/dsh-web](https://github.com/zhu1090093659/dsh-web)** ★10.9k · 今天更新 · `plugin` · `harness` · `dsh`
   DeepSeek Harness (DSH) Web 插件聚合生态 · 万物皆插件，通过创意工坊分发｜｜DeepSeek Harness (DSH) Web Plugin Aggregation Ecosystem...
5. **[NanmiCoder/dsh-agent-teams](https://github.com/NanmiCoder/dsh-agent-teams)** ★3.5k · 5 天前更新 · `plugin` · `harness` · `dsh` · `agent`
   DeepSeek Harness 的 Agent Teams 多智能体协作插件，支持多个 AI Agent 组成团队，协同完成复杂任务，实现任务分配、并行执行、成员通信与团队协作。 AgentTeams plugi...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[karanb192/awesome-claude-code-mods](https://github.com/karanb192/awesome-claude-code-mods)** ★1.2k · 今天更新 · `cache` · `context`
   10,000+ Claude Code mods, with what each one can access before you install it. Context and usage meters, pr...
2. **[ojuschugh1/sqz](https://github.com/ojuschugh1/sqz)** ★687 · 45 天前更新 · `token` · `compress` · `context`
   Context compression for AI coding agents: compresses tool output before it enters the model, dedups repeats...
3. **[deepseek-ai/DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR)** ★24.3k · 335 天前更新 · `compress` · `context`
   Contexts Optical Compression
4. **[Context-Engine-AI/Context-Engine](https://github.com/Context-Engine-AI/Context-Engine)** ★400 · 32 天前更新 · `compress` · `context`
   Context-Engine MCP - Agentic Context Compression Suite
5. **[usewhale/Whale](https://github.com/usewhale/Whale)** ★903 · 74 天前更新 · `cache` · `context`
   Whale — blazingly fast, terminal-first AI coding agent for DeepSeek. ~98% prompt cache hit rate, 1M context...

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[gastownhall/beads](https://github.com/gastownhall/beads)** ★29.9k · 今天更新 · `memory`
   Beads - A memory upgrade for your coding agent
2. **[future-agi/omega](https://github.com/future-agi/omega)** ★6.9k · 今天更新 · `autonomous` · `self`
   Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams...
3. **[agent0ai/agent-zero](https://github.com/agent0ai/agent-zero)** ★20.2k · 今天更新 · `autonomous`
   Agent Zero AI framework
4. **[elizaOS/eliza](https://github.com/elizaOS/eliza)** ★20.0k · 2 天前更新 · `autonomous`
   Open source agentic operating system
5. **[jiwoochris/artex-global](https://github.com/jiwoochris/artex-global)** ★6.9k · 38 天前更新 · `autonomous`
   Global edition of ARTEX — an LLM multi-agent autonomous penetration-testing framework. English default, swi...

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[iOfficeAI/AionUi](https://github.com/iOfficeAI/AionUi)** ★35.1k · 53 天前更新 · `gemini` · `cli`
   Open-source 24/7 Cowork app for OpenClaw, Hermes, Claude Code, Codex, OpenCode and 20+ more CLI Agent | Cus...
2. **[promptslab/Awesome-Prompt-Engineering](https://github.com/promptslab/Awesome-Prompt-Engineering)** ★6.5k · 今天更新 · `gpt` · `prompt`
   This repository contains a hand-curated resources for Prompt Engineering with a focus on Generative Pre-tra...
3. **[thinkingjimmy/Learning-Prompt](https://github.com/thinkingjimmy/Learning-Prompt)** ★5.3k · 35 天前更新 · `gpt` · `prompt`
   Free prompt engineering online course. ChatGPT and Midjourney tutorials are now included!
4. **[NirDiamant/Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering)** ★8.0k · 58 天前更新 · `gpt` · `prompt`
   22 prompt engineering techniques with hands-on Jupyter Notebook tutorials, from fundamental concepts to adv...
5. **[Codium-ai/AlphaCodium](https://github.com/Codium-ai/AlphaCodium)** ★4.0k · 11 天前更新 · `prompt`
   Official implementation for the paper: "Code Generation with AlphaCodium: From Prompt Engineering to Flow E...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[huangserva/3DCellForge](https://github.com/huangserva/3DCellForge)** ★2.7k · 10 天前更新 · `presentation`
   AI-powered interactive 3D model generation, inspection, and presentation studio.
2. **[sunchaokun/PPT-Design-Skill](https://github.com/sunchaokun/PPT-Design-Skill)** ★567 · 102 天前更新 · `ppt` · `pptx` · `presentation`
   Precision PPT design skill for OpenCode/Claude Code/Codex, with 40,000+ styles, pixel-perfect Build Mode co...
3. **[sunbigfly/ppt-agent-skills](https://github.com/sunbigfly/ppt-agent-skills)** ★937 · 202 天前更新 · `ppt` · `pptx` · `slide` · `presentation`
   A code-driven presentation generation framework. 像构建软件工程一样生成演示文稿。
4. **[deathcats4/scholar-ppt-cn](https://github.com/deathcats4/scholar-ppt-cn)** ★75 · 111 天前更新 · `ppt` · `pptx` · `presentation` · `powerpoint`
   AI academic PPT workflow skill for Codex / ChatGPT: paper-to-editable PowerPoint, planning table, mockup fa...
5. **[eddyzzl/imagegen-pptx-pipeline](https://github.com/eddyzzl/imagegen-pptx-pipeline)** ★51 · 105 天前更新 · `ppt` · `pptx` · `slide` · `presentation`
   Agent skill for ImageGen-driven editable PowerPoint deck generation and strict slide-image-to-PPTX conversion

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

1. **[agentrq/agentrq](https://github.com/agentrq/agentrq)** ★1.2k · 今天更新 · `learn` · `memory`
   AgentRQ - Multi-tenant software factory with builtin project management, intake hooks, scheduled tasks, wor...
2. **[ankimcp/anki-mcp-server](https://github.com/ankimcp/anki-mcp-server)** ★629 · 9 天前更新 · `learn`
   A Model Context Protocol (MCP) server that enables AI assistants to interact with Anki, the spaced repetiti...
3. **[ReflexioAI/reflexio](https://github.com/ReflexioAI/reflexio)** ★417 · 5 天前更新 · `learn`
   Make your agents improve themselves. Reflexio is an AI agent self-improvement harness that enables your AI ...
4. **[Kulaxyz/self-learning-skills](https://github.com/Kulaxyz/self-learning-skills)** ★929 · 104 天前更新 · `skill` · `learn`
   A self-improving skill for AI coding agents (Claude Code, Cursor, AGENTS.md): recognize a hard-won golden p...
5. **[agno-agi/dash](https://github.com/agno-agi/dash)** ★2.3k · 170 天前更新 · `learn`
   A self-learning data agent built with systems engineering principles. It grounds answers in 6 layers of con...

> 建议：只取可执行方法（练习回路、复盘格式），落成规则卡，不写空泛愿景。

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 18 | 0 | 0 | 0 | 0 | 8 | 10 |
| DSH 插件与工作流 | 33 | 0 | 5 | 10 | 0 | 9 | 9 |
| 省 token / 上下文 | 27 | 0 | 0 | 0 | 6 | 11 | 10 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 10 | 9 |
| GPT / Gemini 用法 | 30 | 0 | 10 | 0 | 0 | 11 | 9 |
| 学术 PPT | 18 | 0 | 0 | 0 | 0 | 9 | 9 |
| 自主学习 / 自我成长 | 30 | 0 | 1 | 0 | 14 | 6 | 9 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- 各方向入选量在 3–40 区间，本轮无需调整。

