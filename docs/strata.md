# Strata

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Niko1221/Strata](https://github.com/Niko1221/Strata)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 66223 |
| 评估时间 / Evaluated at | 2026-12-19T16:07:06.782526Z |

## 中文

Strata 是一个免费、开源（MIT）、无需注册账号的本地大模型推理工具。它把显卡、内存和 SSD 一起调度，让消费级电脑也能下载并运行原本需要更大显存的模型；聊天内容留在本地。它提供桌面 App 和命令行两种入口，并暴露 OpenAI 与 Anthropic 兼容接口，可把 Claude Code、Codex CLI、OpenCode 等编程工具接到本地模型。

### 主要功能

- 通过桌面 App 或 `strata launch` 下载模型并在本机启动推理，内置聊天页与监控面板。
- 以 Qwen4-35B-A3B 为例提供 Compact / Balanced / Ultra 三档官方包，分别面向 12 / 24 / 32 GiB 显卡；推荐打包方顺序为 ISTA-DASLab、Unsloth、Gyro。
- 对混合专家模型按层调度：每字都要算的部分与动态专家缓存放显存，全部专家放内存，词表放 SSD；配合 MTP 先猜后验，官方口径提速约 1.6–1.8 倍且输出不变。长文本按最多 8192 token 分块读取。
- 提供 OpenAI 兼容（`http://127.0.0.1:8080/v1`，含 `POST /v1/chat/completions` 与 `POST /v1/responses`）与 Anthropic Messages（`http://127.0.0.1:8080`，含 `POST /v1/messages`）接口；`strata connect` 可列出适配器并校验工具是否接通。
- 常用开关：`--context 32k|64k|128k`、`--effort`、`--vision off|on|gpu|cpu`、`--mtp off`、`--gpu 0,1`、`--access local|lan`。

### 环境要求

- NVIDIA GeForce RTX 20/30/40/50 系列；AMD Radeon RX 7700/7800/7900、RX 9060/9070、AI PRO R9700，RX 6800/6900 为实验性；Intel Arc（Linux）；Apple Silicon M1 或更新；另有 AMD Ryzen AI Max（Strix Halo）与 NVIDIA DGX Spark 指南。
- 桌面安装包从官方 Releases 下载；命令行用官方 `install.sh`（Linux/Mac）或 `install.ps1`（Windows PowerShell）安装到用户目录。Qwen4-35B-A3B 每档从 6 GiB 显卡或 16 GiB 内存的 Mac 起步。
- 支持范围以官方按硬件分列的能力文档为准：显卡在支持列表里不等于每个模型、每个功能都在该卡上可用。

### 使用限制

- 先猜后验每个字仍由大模型校验，输出不变；速度数字须连硬件、量化、上下文和引擎版本一起看，官方社区基准协议仍是草案。
- 首次启动会下载几十 GB 模型并读入，较慢；中途中断可重跑同一命令续传，已下载部分不重复下载。引擎过旧会提示 "needs a newer engine"，需 `strata update`。
- 服务默认绑定 `127.0.0.1`，仅本机能访问；开 `--access lan` 会生成访问密钥，不要把无密钥服务暴露到公网。
- 本地推理不等于全部离线：模型下载、引擎更新与远程工具仍会联网；推理本身可在断网后继续。

### 开始使用

1. 按[安装指南](https://github.com/Niko1221/Strata/blob/main/docs/INSTALL.md)下载桌面 App，或用 `curl -fsSL --connect-timeout 15 --max-time 120 https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh` 安装命令行版；Windows 用 PowerShell 安装命令，装完新开终端。
2. 先预演：`strata launch --family qwen4-35b-a3b --model Compact --plan` 查看版本、目录、缺项与显存判断，全程不下载。
3. 再启动：`strata launch --family qwen4-35b-a3b --model Compact --yes --no-tui`，浏览器打开 `http://127.0.0.1:8080`；用 `strata launch --status` / `--stop` 查看与停止。

### 收录与来源

AI 任务用途已依据官方 README 与公众号原文核对；Star 为 2026-12-19T16:07:06.782526Z 快照，达到总量 ≥1,000 条件。近期活动：[2026-12-19 · commit](https://github.com/Niko1221/Strata/commit/1503ce9f3b2b175c7b1feb74c1f2dd5cf58656e2)。本次为文档复核，未安装或运行上游项目；上述提交只证明窗口内活动，不代表运行验证，许可不作为准入条件。

- [Official README](https://github.com/Niko1221/Strata/blob/main/README.md)
- [公众号原文](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490211&idx=1&sn=8f511e2c7290817be42478cb8dce35ff)
- [Technical reference](https://github.com/Niko1221/Strata/blob/main/AGENTS.md)
- [Setup instructions](https://github.com/Niko1221/Strata/blob/main/docs/AI_SETUP.md)

## English

Strata is a free, open-source (MIT) local inference tool that needs no account. It schedules GPU, RAM and SSD together so a consumer PC can download and run models that would otherwise need far more VRAM; chat stays on the machine. It offers a desktop app and a CLI, and exposes OpenAI- and Anthropic-compatible APIs so coding tools such as Claude Code, Codex CLI and OpenCode can use a local model.

### Features

- Download and run models locally through the desktop app or `strata launch`, with a built-in chat page and live monitor.
- For Qwen4-35B-A3B, official Compact / Balanced / Ultra packs target 12 / 24 / 32 GiB cards; recommended provider order is ISTA-DASLab, Unsloth, then Gyro.
- For Mixture-of-Experts models it keeps always-on weights and a dynamic expert cache on the GPU, all experts in RAM, and the vocabulary on SSD; MTP speculative decoding gives about 1.6–1.8x speedup with unchanged output. Long text is read in chunks of up to 8192 tokens.
- OpenAI-compatible (`http://127.0.0.1:8080/v1`, with `POST /v1/chat/completions` and `POST /v1/responses`) and Anthropic Messages (`http://127.0.0.1:8080`, with `POST /v1/messages`) endpoints; `strata connect` lists adapters and checks whether a tool is actually connected.
- Common flags: `--context 32k|64k|128k`, `--effort`, `--vision off|on|gpu|cpu`, `--mtp off`, `--gpu 0,1`, `--access local|lan`.

### Requirements

- NVIDIA GeForce RTX 20/30/40/50; AMD Radeon RX 7700/7800/7900, RX 9060/9070, AI PRO R9700 (RX 6800/6900 experimental); Intel Arc on Linux; Apple Silicon M1+; plus guides for AMD Ryzen AI Max (Strix Halo) and NVIDIA DGX Spark.
- Desktop installers come from the official Releases page; the CLI installs via the official `install.sh` (Linux/Mac) or `install.ps1` (Windows PowerShell) into the user directory. Each Qwen4-35B-A3B pack starts on a 6 GiB card or a 16 GiB Mac.
- Support depends on the per-hardware capability docs: a card being listed does not mean every model and feature works on it.

### Limitations

- Speculative decoding still verifies every token with the full model, so output is unchanged; speed figures must be read together with hardware, quantization, context length and engine version, and the community benchmark protocol is still a draft.
- First start downloads tens of GB and loads the model, so it is slow; an interrupted run resumes with the same command without re-downloading. An outdated engine prompts "needs a newer engine" and requires `strata update`.
- The service binds to `127.0.0.1` by default; `--access lan` generates an access key — do not expose a service without a key to the public internet.
- Local inference is not fully offline: model downloads, engine updates and remote tools still use the network; inference itself can continue offline.

### Getting started

1. Follow the [installation guide](https://github.com/Niko1221/Strata/blob/main/docs/INSTALL.md) to install the desktop app, or run `curl -fsSL --connect-timeout 15 --max-time 120 https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh` for the CLI (use the PowerShell command on Windows, then open a new terminal).
2. Preview first: `strata launch --family qwen4-35b-a3b --model Compact --plan` shows the version, paths, missing items and VRAM fit without downloading.
3. Launch: `strata launch --family qwen4-35b-a3b --model Compact --yes --no-tui`, then open `http://127.0.0.1:8080`. Use `strata launch --status` / `--stop` to check and stop.

### Review and sources

The documented AI task use was reviewed against the official README and the WeChat article. The Star snapshot at 2026-12-19T16:07:06.782526Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-19 · commit](https://github.com/Niko1221/Strata/commit/1503ce9f3b2b175c7b1feb74c1f2dd5cf58656e2). This is a documentation review; the upstream software was not installed or run, and the cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/Niko1221/Strata/blob/main/README.md)
- [WeChat article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490211&idx=1&sn=8f511e2c7290817be42478cb8dce35ff)
- [Technical reference](https://github.com/Niko1221/Strata/blob/main/AGENTS.md)
- [Setup instructions](https://github.com/Niko1221/Strata/blob/main/docs/AI_SETUP.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/Niko1221/Strata/commit/1503ce9f3b2b175c7b1feb74c1f2dd5cf58656e2) (2026-12-19T12:20:33Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490211&idx=1&sn=8f511e2c7290817be42478cb8dce35ff&chksm=e8be067fdfc98f696d30bc8b16fcbf051baea5bb6e944ba0ef3280feb2d00d53daaa29504e6e)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-19T16:07:06.782526Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "strata",
    "name": "Strata",
    "repository": "Niko1221/Strata",
    "repo_node_id": "R_kgDOUpvcvQ",
    "category": "ai",
    "summary": {
      "zh-CN": "免费开源的本地大模型推理工具，提供 OpenAI 与 Anthropic 兼容接口，可把 Claude Code、Codex 等编程工具接到本地模型。",
      "en": "Free open-source local inference tool with OpenAI- and Anthropic-compatible APIs for connecting coding tools such as Claude Code and Codex to a local model."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-19T16:07:06.782526Z",
        "en": "2026-12-19T16:07:06.782526Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "免费开源的本地大模型推理工具，提供 OpenAI 与 Anthropic 兼容接口，可把 Claude Code、Codex 等编程工具接到本地模型。",
        "en": "Free open-source local inference tool with OpenAI- and Anthropic-compatible APIs for connecting coding tools such as Claude Code and Codex to a local model."
      },
      "source_url": "https://github.com/Niko1221/Strata/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Niko1221/Strata/commit/1503ce9f3b2b175c7b1feb74c1f2dd5cf58656e2",
        "occurred_at": "2026-12-19T12:20:33Z",
        "reviewed_at": "2026-12-19T16:07:06.782526Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/Niko1221/Strata/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490211&idx=1&sn=8f511e2c7290817be42478cb8dce35ff&chksm=e8be067fdfc98f696d30bc8b16fcbf051baea5bb6e944ba0ef3280feb2d00d53daaa29504e6e"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "desktop-app",
        "http-api",
        "web-ui"
      ],
      "capabilities": [
        "gpu-ram-ssd-tiered-inference",
        "openai-anthropic-compatible-api",
        "moe-speculative-decoding",
        "coding-agent-local-model-bridge"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "model-weights"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "cuda-gpu",
        "apple-silicon"
      ],
      "callable_entrypoint": "strata launch",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Niko1221/Strata",
    "repo_node_id": "R_kgDOUpvcvQ",
    "stargazers_count": 66223,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-19T16:07:06.782526Z",
    "source_url": "https://api.github.com/repos/Niko1221/Strata"
  }
}
```

</details>
