# 每日增长摘要 · 2026-12-04

> 自动生成 19:33 (Asia/Shanghai) · 7 个方向 · 新上榜 98 条 / 去重跳过 35 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `841f76d` 2026-11-28
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.47.0` 2026-12-02
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.72.0` 2026-12-02
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.218` 2026-11-29

## 1. ComfyUI 优化

1. **[no8d/ComfyUI-NO8D-controls](https://github.com/no8d/ComfyUI-NO8D-controls)** ★325 · 2 天前更新 · `node`
   This is a set of high-efficiency custom nodes covering prompt writing to final image generation. By optimiz...
2. **[Thefrizzy1/The_frizzy1-Workflows](https://github.com/Thefrizzy1/The_frizzy1-Workflows)** ★82 · 昨天更新 · `vram`
   Verified, organised docs for every The_frizzy1 low-VRAM ComfyUI workflow - GGUF image/video/audio from 4GB ...
3. **[shiimizu/ComfyUI-TiledDiffusion](https://github.com/shiimizu/ComfyUI-TiledDiffusion)** ★548 · 625 天前更新 · `vram` · `tiled`
   Tiled Diffusion, MultiDiffusion, Mixture of Diffusers, and optimized VAE
4. **[luguoli/ComfyUI-Qwen-Image-Integrated-KSampler](https://github.com/luguoli/ComfyUI-Qwen-Image-Integrated-KSampler)** ★248 · 349 天前更新 · `vram` · `node`
   Qwen Image Integrated KSampler, intelligent multimodal sampler, support Z-Image, optimizes official offset ...
5. **[aistudynow/Comfyui-HunyuanFoley](https://github.com/aistudynow/Comfyui-HunyuanFoley)** ★64 · 447 天前更新 · `vram` · `node`
   Comfyui Nodes HunyuanVideo-Foley Low Vram: Multimodal Diffusion with Representation Alignment for High-Fide...

> 建议：先读 README 与 issues，判断能否替换现有节点或降低显存；不直接覆盖 D:\ComfyUI。

## 2. DSH 插件与工作流

1. **[elysia395/dsh-wallpaper-engine](https://github.com/elysia395/dsh-wallpaper-engine)** ★8.8k · 今天更新 · `plugin` · `harness` · `dsh` · `agent`
   把本机 Wallpaper Engine 的壁纸搬进 DSH 网页界面：场景壁纸由内置 MIT 开源引擎 WebWallGL 实时 WebGL 渲染（粒子 / puppet 骨骼 / SceneScript / 音...
2. **[awesome-dsh-plugin/awesome-dsh-plugin](https://github.com/awesome-dsh-plugin/awesome-dsh-plugin)** ★26.2k · 今天更新 · `plugin` · `harness` · `dsh`
   A curated list of plugins for DeepSeek Harness (dsh) · DeepSeek Harness 插件精选列表
3. **[bowenliang123/dsh-context](https://github.com/bowenliang123/dsh-context)** ★5.6k · 今天更新 · `plugin` · `harness` · `dsh` · `agent`
   DeepSeek Harness officially recommended - a context insight plugin, for context composition, evolution and ...
4. **[dsh-market/dsh-market](https://github.com/dsh-market/dsh-market)** ★14.1k · 今天更新 · `plugin` · `harness` · `dsh`
   The plugin market inside DeepSeek Harness — browse, search, one-click install · DSH 可视化插件市场
5. **[zhu1090093659/dsh-web](https://github.com/zhu1090093659/dsh-web)** ★10.7k · 今天更新 · `plugin` · `harness` · `dsh`
   DeepSeek Harness (DSH) Web 插件聚合生态 · 万物皆插件，通过创意工坊分发｜｜DeepSeek Harness (DSH) Web Plugin Aggregation Ecosystem...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[activeing123/mcptoon](https://github.com/activeing123/mcptoon)** ★449 · 昨天更新 · `token` · `compress` · `context`
   One zero-dependency MCP gateway CLI for every server and agent skill. Token optimization, tool discovery an...
2. **[ojuschugh1/sqz](https://github.com/ojuschugh1/sqz)** ★680 · 22 天前更新 · `token` · `compress` · `context`
   Context compression for AI coding agents: compresses tool output before it enters the model, dedups repeats...
3. **[karanb192/awesome-claude-code-mods](https://github.com/karanb192/awesome-claude-code-mods)** ★1.1k · 今天更新 · `cache` · `context`
   9,500+ Claude Code mods, with what each one can access before you install it. Context and usage meters, pro...
4. **[Context-Engine-AI/Context-Engine](https://github.com/Context-Engine-AI/Context-Engine)** ★401 · 8 天前更新 · `compress` · `context`
   Context-Engine MCP - Agentic Context Compression Suite
5. **[usewhale/Whale](https://github.com/usewhale/Whale)** ★933 · 51 天前更新 · `cache` · `context`
   Whale — blazingly fast, terminal-first AI coding agent for DeepSeek. ~98% prompt cache hit rate, 1M context...

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[gastownhall/beads](https://github.com/gastownhall/beads)** ★29.4k · 2 天前更新 · `memory`
   Beads - A memory upgrade for your coding agent
2. **[agent0ai/agent-zero](https://github.com/agent0ai/agent-zero)** ★20.1k · 今天更新 · `autonomous`
   Agent Zero AI framework
3. **[elizaOS/eliza](https://github.com/elizaOS/eliza)** ★20.0k · 今天更新 · `autonomous`
   Open source agentic operating system
4. **[jiwoochris/artex-global](https://github.com/jiwoochris/artex-global)** ★5.9k · 14 天前更新 · `autonomous`
   Global edition of ARTEX — an LLM multi-agent autonomous penetration-testing framework. English default, swi...
5. **[agentjido/jido](https://github.com/agentjido/jido)** ★1.9k · 今天更新 · `autonomous`
   🤖 Autonomous agent framework for Elixir. Built for distributed, autonomous behavior and dynamic workflows.

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[jlcodes99/cockpit-tools](https://github.com/jlcodes99/cockpit-tools)** ★21.0k · 今天更新 · `gemini` · `cli`
   🚀 通用 AI IDE 账号管理工具：支持 Antigravity / Codex / GitHub Copilot / Windsurf / Kiro / Cursor / Gemini-cli / CodeBu...
2. **[iOfficeAI/AionUi](https://github.com/iOfficeAI/AionUi)** ★34.7k · 29 天前更新 · `gemini` · `cli`
   Open-source 24/7 Cowork app for OpenClaw, Hermes, Claude Code, Codex, OpenCode and 20+ more CLI Agent | Cus...
3. **[ZeroLu/awesome-nanobanana-pro](https://github.com/ZeroLu/awesome-nanobanana-pro)** ★10.4k · 今天更新 · `gemini` · `prompt`
   🚀 An awesome list of curated Nano Banana pro prompts and examples. Your go-to resource for mastering prompt...
4. **[ai-boost/awesome-prompts](https://github.com/ai-boost/awesome-prompts)** ★9.4k · 今天更新 · `gpt` · `prompt`
   Curated prompts, frameworks and papers for LLMs and agents, with an engineering bias. Prompt engineering, c...
5. **[promptslab/Awesome-Prompt-Engineering](https://github.com/promptslab/Awesome-Prompt-Engineering)** ★6.5k · 昨天更新 · `gpt` · `prompt`
   This repository contains a hand-curated resources for Prompt Engineering with a focus on Generative Pre-tra...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[sunbigfly/ppt-agent-skills](https://github.com/sunbigfly/ppt-agent-skills)** ★933 · 179 天前更新 · `ppt` · `pptx` · `slide` · `presentation`
   A code-driven presentation generation framework. 像构建软件工程一样生成演示文稿。
2. **[deathcats4/scholar-ppt-cn](https://github.com/deathcats4/scholar-ppt-cn)** ★67 · 87 天前更新 · `ppt` · `pptx` · `presentation` · `powerpoint`
   AI academic PPT workflow skill for Codex / ChatGPT: paper-to-editable PowerPoint, planning table, mockup fa...
3. **[li-2132/zhuzhu-ppt-skill](https://github.com/li-2132/zhuzhu-ppt-skill)** ★69 · 5 天前更新 · `ppt` · `pptx`
   Minimalist pure-white academic seminar PPT builder skill (300-DPI paper figure cropping, white-bg diagram g...
4. **[eddyzzl/imagegen-pptx-pipeline](https://github.com/eddyzzl/imagegen-pptx-pipeline)** ★51 · 81 天前更新 · `ppt` · `pptx` · `slide` · `presentation`
   Agent skill for ImageGen-driven editable PowerPoint deck generation and strict slide-image-to-PPTX conversion
5. **[huangserva/3DCellForge](https://github.com/huangserva/3DCellForge)** ★2.7k · 98 天前更新 · `presentation`
   AI-powered interactive 3D model generation, inspection, and presentation studio.

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

1. **[agentrhq/webcmd](https://github.com/agentrhq/webcmd)** ★2.8k · 44 天前更新 · `learn`
   Self-learning agent browser
2. **[ankimcp/anki-mcp-server](https://github.com/ankimcp/anki-mcp-server)** ★590 · 4 天前更新 · `learn`
   A Model Context Protocol (MCP) server that enables AI assistants to interact with Anki, the spaced repetiti...
3. **[ReflexioAI/reflexio](https://github.com/ReflexioAI/reflexio)** ★389 · 今天更新 · `learn`
   Make your agents improve themselves. Reflexio is an AI agent self-improvement harness that enables your AI ...
4. **[Kulaxyz/self-learning-skills](https://github.com/Kulaxyz/self-learning-skills)** ★923 · 80 天前更新 · `skill` · `learn`
   A self-improving skill for AI coding agents (Claude Code, Cursor, AGENTS.md): recognize a hard-won golden p...
5. **[SYuan03/Skill-Anything](https://github.com/SYuan03/Skill-Anything)** ★361 · 69 天前更新 · `skill` · `learn`
   Any source (PDF, video, web, audio, text) to interactive learning package with quizzes, flashcards and spac...

> 建议：只取可执行方法（练习回路、复盘格式），落成规则卡，不写空泛愿景。

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 15 | 0 | 0 | 0 | 0 | 5 | 10 |
| DSH 插件与工作流 | 32 | 0 | 4 | 10 | 0 | 5 | 13 |
| 省 token / 上下文 | 26 | 0 | 0 | 0 | 0 | 5 | 21 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 5 | 14 |
| GPT / Gemini 用法 | 30 | 0 | 9 | 0 | 0 | 5 | 16 |
| 学术 PPT | 19 | 0 | 0 | 0 | 0 | 5 | 14 |
| 自主学习 / 自我成长 | 30 | 1 | 1 | 0 | 13 | 5 | 10 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- 各方向入选量在 3–40 区间，本轮无需调整。

