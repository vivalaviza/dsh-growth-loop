# 每日增长摘要 · 2026-12-16

> 自动生成 03:46 (Asia/Shanghai) · 7 个方向 · 新上榜 0 条 / 去重跳过 10 条
> 落地前先读该仓库 README；本文件只做筛选，不代表可用。

## 上游更新

- **deepseek-ai/deepseek-harness**（DSH 本体） → `5cbf6b8` 2026-12-14
- **Comfy-Org/ComfyUI**（ComfyUI 本体） → `v0.49.0` 2026-12-15 🆕
- **google-gemini/gemini-cli**（Gemini CLI） → `v0.73.0` 2026-12-08
- **ranxianglei/billion-context**（上下文压缩插件） → `v0.1.219` 2026-12-06

## 1. ComfyUI 优化

1. **[chengzeyi/Comfy-WaveSpeed](https://github.com/chengzeyi/Comfy-WaveSpeed)** ★1.2k · 13 天前更新 · `speed` · `flux` · `node` · `cache`
   https://wavespeed.ai/ [WIP] The all in one inference optimization solution for ComfyUI, universal, flexible...
2. **[Azornes/Comfyui-Resolution-Master](https://github.com/Azornes/Comfyui-Resolution-Master)** ★324 · 5 天前更新 · `flux` · `sdxl` · `node` · `manager`
   Custom node for total control over resolution and aspect ratio. It provides an intuitive interface with an ...
3. **[vizart-vj/ComfyUI-MiniMax-H3-LongMedia](https://github.com/vizart-vj/ComfyUI-MiniMax-H3-LongMedia)** ★334 · 26 天前更新 · `vram` · `attention` · `node`
   ComfyUI custom nodes for MiniMax H3 long-form video/audio generation with streamed Sol attention, compresse...
4. **[yolain/ComfyUI-Easy-Use](https://github.com/yolain/ComfyUI-Easy-Use)** ★2.9k · 25 天前更新 · `node`
   In order to make it easier to use the ComfyUI, I have made some optimizations and integrations to some comm...
5. **[wjluoxiao/XB_ToolBox](https://github.com/wjluoxiao/XB_ToolBox)** ★509 · 今天更新 · `node`
   XB_ToolBox: An easy-to-use ComfyUI custom node suite that streamlines workflow generation. Featuring exclus...

> 建议：先读 README 与 issues，判断能否替换现有节点或降低显存；不直接覆盖 D:\ComfyUI。

## 2. DSH 插件与工作流

1. **[dataelement/dsh-desktop](https://github.com/dataelement/dsh-desktop)** ★20.0k · 今天更新 · `plugin` · `harness` · `dsh` · `agent`
   DSHDesktop：DeepSeek Harness Desktop / DeepSeek Harness 桌面版
2. **[kingcharleslzy-ai/dsh-purge](https://github.com/kingcharleslzy-ai/dsh-purge)** ★18.7k · 今天更新 · `plugin` · `harness` · `dsh` · `tool`
   dsh-purge Community · DeepSeek Harness 社区维护版：宿主兼容、状态诊断、提示词管理、更新与本机备份回滚。基于小杨 / YuJunZhiXue 的 dsh-purge。
3. **[anywhere-labs/dsh-desktop](https://github.com/anywhere-labs/dsh-desktop)** ★37.8k · 今天更新 · `plugin` · `harness` · `dsh`
   为 DeepSeek Harness (DSH) 插件生态打造的现代化桌面端解决方案。万物皆「插件」，桌面本身也是「插件」。
4. **[elysia395/dsh-wallpaper-engine](https://github.com/elysia395/dsh-wallpaper-engine)** ★9.9k · 今天更新 · `plugin` · `harness` · `dsh` · `agent`
   把本机 Wallpaper Engine 的壁纸搬进 DSH 网页界面：场景壁纸由内置 MIT 开源引擎 WebWallGL 实时 WebGL 渲染（粒子 / puppet 骨骼 / SceneScript / 音...
5. **[ccch1mneyyy/dsh-TUI](https://github.com/ccch1mneyyy/dsh-TUI)** ★9.1k · 今天更新 · `plugin` · `harness` · `dsh` · `agent`
   DSH's officially top-recommended TUI plugin — high performance, low overhead, cute pixel whale, smooth mous...

> 建议：看接口与权限要求；撞名工具先查本地 node_modules，再决定是否装。

## 3. 省 token / 上下文

1. **[ranxianglei/billion-context](https://github.com/ranxianglei/billion-context)** ★9.4k · 今天更新 · `token` · `compress` · `context` · `context window`
   A context-compression plugin for month-long single sessions (billions of tokens)  and small context windows...
2. **[microsoft/LLMLingua](https://github.com/microsoft/LLMLingua)** ★7.0k · 15 天前更新 · `compress` · `cache` · `kv`
   [EMNLP'23, ACL'24] To speed up LLMs' inference and enhance LLM's perceive of key information, compress the ...
3. **[Paritok-official/paritok-4b-v1](https://github.com/Paritok-official/paritok-4b-v1)** ★1.4k · 27 天前更新 · `token` · `compress` · `context` · `context window`
   Non-destructive compression gateway for AI coding agents. Cuts token bills 25% on turn 1 to past 85% in lon...
4. **[leeguooooo/claude-code-usage-bar](https://github.com/leeguooooo/claude-code-usage-bar)** ★396 · 3 天前更新 · `token` · `cache` · `context` · `context window`
   Lightweight Claude Code statusLine: 5h/7d rate-limit usage, reset countdowns, model + context window, promp...
5. **[snchimata/tokenfold](https://github.com/snchimata/tokenfold)** ★749 · 今天更新 · `token` · `compress` · `context`
   Private, provider-neutral context compression for LLMs. Reversibly compress schemas and logs inside your pe...

> 建议：评估压缩率与信息损失，先在长会话副本上试，不直接换掉 billion-context。

## 4. 自主性与记忆

1. **[topoteretes/cognee](https://github.com/topoteretes/cognee)** ★34.0k · 今天更新 · `memory` · `skill`
   Cognee is the open-source agent memory SDK. Give your AI agents persistent long-term for free
2. **[TencentCloud/TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)** ★31.5k · 今天更新 · `memory` · `skill`
   TencentDB Agent Memory is a team-level memory hub for AI Agents — turning conversations, docs, and code int...
3. **[wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)** ★20.9k · 今天更新 · `autonomous` · `skill`
   ARIS ⚔️ (Auto-Research-In-Sleep) — Lightweight Markdown-only skills for autonomous ML research: cross-model...
4. **[samugit83/redamon](https://github.com/samugit83/redamon)** ★3.7k · 4 天前更新 · `autonomous` · `self` · `skill`
   Open-source, self-hosted AI penetration testing framework: maps your attack surface into a graph, autonomou...
5. **[rohitg00/agentmemory](https://github.com/rohitg00/agentmemory)** ★30.9k · 今天更新 · `memory`
   #1 Persistent memory for AI coding agents based on real-world benchmarks

> 建议：只摘规则和机制，写成 AGENTS.md 条目；不引整套框架进会话。

## 5. GPT / Gemini 用法

1. **[Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)** ★28.3k · 今天更新 · `gemini` · `gpt` · `cli`
   Kilo is the all-in-one agentic engineering platform. Build, ship, and iterate faster with the most popular ...
2. **[alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills)** ★31.3k · 10 天前更新 · `gemini` · `prompt` · `cli`
   410 Claude Code skills & agent skills & plugins (120+ Agents, custom commands, 410+ skills, customizable re...
3. **[manaflow-ai/cmux](https://github.com/manaflow-ai/cmux)** ★29.2k · 今天更新 · `gemini` · `cli`
   Open source Ghostty-based macOS terminal with vertical tabs and notifications for AI coding agents. Built f...
4. **[jlcodes99/cockpit-tools](https://github.com/jlcodes99/cockpit-tools)** ★21.7k · 今天更新 · `gemini` · `cli`
   🚀 通用 AI IDE 账号管理工具：支持 Antigravity / Codex / GitHub Copilot / Windsurf / Kiro / Cursor / Gemini-cli / CodeBu...
5. **[iOfficeAI/AionUi](https://github.com/iOfficeAI/AionUi)** ★34.9k · 40 天前更新 · `gemini` · `cli`
   Open-source 24/7 Cowork app for OpenClaw, Hermes, Claude Code, Codex, OpenCode and 20+ more CLI Agent | Cus...

> 建议：把可复用的提示词结构抄进本地提示词库；注意模型版本与配额差异。

## 6. 学术 PPT

1. **[icip-cas/PPTAgent](https://github.com/icip-cas/PPTAgent)** ★5.3k · 今天更新 · `ppt` · `slide` · `presentation` · `powerpoint`
   An Agentic Framework for Reflective PowerPoint Generation
2. **[open-xml-templating/docxtemplater](https://github.com/open-xml-templating/docxtemplater)** ★3.7k · 4 天前更新 · `ppt` · `pptx` · `powerpoint`
   Generate docx, pptx, and xlsx from templates (Word, Powerpoint and Excel documents), from Node.js or the br...
3. **[Paper2Poster/Paper2Poster](https://github.com/Paper2Poster/Paper2Poster)** ★4.1k · 8 天前更新 · `ppt` · `pptx`
   [NeurIPS 2025] Open-source Multi-agent Poster Generation from Papers
4. **[Portwood-Global-Solutions/Portwood](https://github.com/Portwood-Global-Solutions/Portwood)** ★148 · 今天更新 · `ppt` · `pptx`
   Free, native document generation for Salesforce. PDF, DOCX, XLSX, PPTX — merge tags, images, barcodes, QR c...
5. **[sunchaokun/PPT-Design-Skill](https://github.com/sunchaokun/PPT-Design-Skill)** ★551 · 90 天前更新 · `ppt` · `pptx` · `presentation`
   Precision PPT design skill for OpenCode/Claude Code/Codex, with 40,000+ styles, pixel-perfect Build Mode co...

> 建议：对比 dashi-ppt 的产物；优先找能生成可编辑 pptx、支持模板与图表的。

## 7. 自主学习 / 自我成长

1. **[tigerless-labs/autoharness](https://github.com/tigerless-labs/autoharness)** ★8.8k · 7 天前更新 · `skill` · `learn`
   Building the self-learning layer next-gen agents will ship with, learning skills from real work.
2. **[ruvnet/RuVector](https://github.com/ruvnet/RuVector)** ★4.7k · 昨天更新 · `learn` · `memory`
   RuVector provides High Performance, Real-Time decisions and agent memory , Self-Learning Ai, Vector GNN DB ...
3. **[sno-ai/sno-station](https://github.com/sno-ai/sno-station)** ★1.0k · 今天更新 · `skill` · `learn` · `memory`
   When Claude Code hits its usage limit, Codex picks the task up from the same memory. Sno Station puts Codex...
4. **[opencrabs/opencrabs](https://github.com/opencrabs/opencrabs)** ★1.0k · 今天更新 · `learn`
   The all-in-one AI agent. Build mobile apps, frontend, backend, manages files, deep research, schedule tasks...
5. **[agentrhq/webcmd](https://github.com/agentrhq/webcmd)** ★2.8k · 56 天前更新 · `learn`
   Self-learning agent browser

> 建议：只取可执行方法（练习回路、复盘格式），落成规则卡，不写空泛愿景。

## 配置体检

| 方向 | 合并 | <min★ | >max★ | 名字不符 | require 未中 | 去重 | 入选 |
|---|---|---|---|---|---|---|---|
| ComfyUI 优化 | 16 | 0 | 0 | 0 | 0 | 1 | 15 |
| DSH 插件与工作流 | 32 | 0 | 5 | 10 | 0 | 1 | 16 |
| 省 token / 上下文 | 26 | 0 | 0 | 0 | 6 | 1 | 19 |
| 自主性与记忆 | 30 | 0 | 11 | 0 | 0 | 0 | 19 |
| GPT / Gemini 用法 | 30 | 0 | 10 | 0 | 0 | 2 | 18 |
| 学术 PPT | 19 | 0 | 0 | 0 | 0 | 2 | 17 |
| 自主学习 / 自我成长 | 30 | 0 | 1 | 0 | 13 | 3 | 13 |

_只统计，不改配置；改动需人工确认后改 `topics.json`。_

- 各方向入选量在 3–40 区间，本轮无需调整。

