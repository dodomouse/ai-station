# Linger

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[simplexai-labs/linger](https://github.com/simplexai-labs/linger)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5377 |
| 评估时间 / Evaluated at | 2026-11-29T16:01:01.939698Z |

## 中文

Linger 是一个开源的个人 Agent，把 Claude 级别的大脑跑在用户自己的 PC 上，主打本地 AI 与消费级 Mac/PC。它基于自研 PolyStrata 推理引擎，通过把 MoE 专家分层放在 GPU、内存与 SSD 上，让 125B 模型能在 12 GB 显卡上以 64 GB 内存运行，本地推理不产生 Token 费用。

### 主要功能

- 本地模型：PolyStrata 把最活跃的专家留在 GPU，其余放内存或 SSD，按需换入换出；README 给出 8/12/32 GB 显卡下多个 MoE 模型的速度参考。
- Model Autopilot：一条命令检测 GPU、显存、内存与带宽，推荐并验证能跑的最优模型，安装后以真实问答校验。
- Wiki 与记忆：Another Me 每夜把邮件、日历、Slack、会议与文件整理成结构化 Wiki 页面，所有 Agent 共享；LoCoMo 长期记忆基准 95%。
- 主动式 Another Me：巡检收件箱、日历与 Slack，按紧急与重要决定提醒时机，并通过每晚的 Dreaming 从用户反馈中改写规则。
- 桌面与浏览器：在 Mac、Windows、Linux 桌面上点击输入，复用已登录的 Chrome 会话；支持 Agent 团队（team.md）、后台任务委派、模型调度、自带运行时（Claude Code、Codex、Pi）与语音。

### 环境要求

- 桌面应用（Beta）：macOS 14.0+ Apple 芯片、Windows x64、Linux x64（glibc 2.35+）；无 Intel Mac 安装包，需改用 Docker Compose。
- Docker Compose 方式：需 Docker 与 Compose，虚拟机至少 5 GiB 内存；模型与 Agent 运行在所连接的电脑上。
- 本地模型需按硬件 tier 选择，README 给出 Mac 16/24/32 GB 与 NVIDIA 8/12/24 GB 的推荐模型与量化方案。

### 使用限制

- 桌面应用处于 Beta 并仍在活跃开发，安装或更新可能遇到粗糙边缘，例如 Windows SmartScreen 对未签名安装包的警告、首次运行下载运行时与模型耗时较长。
- 无 Intel Mac 安装包；Linux 需 glibc 2.35 及以上。
- Docker Compose 容器只运行 Linger 服务端，模型与 Agent 需在连接的电脑上运行安装脚本。
- 默认 Compose 使用测试账号 owner@linger.local / test1234，正式使用需替换并修改密码。

### 开始使用

1. 按平台从 GitHub Releases 下载桌面应用并用 SHA256SUMS.txt 校验；Quick Install 会同时在本机设置 Linger 服务。
2. 或克隆仓库、复制 .env.example 为 .env 后运行 docker compose up --build --detach --wait，创建 owner 账号并打开 http://localhost:3000。
3. 在所连接电脑上运行 install.sh（macOS/Linux）或 install.ps1（Windows），由引导式安装器检测硬件并安装、验证本地模型。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-11-29T16:01:01.939698Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-11-29 · commit](https://github.com/simplexai-labs/linger/commit/31734a0d523c60b7a2c95dbf4e8e1cc4fda54f9b)，feat(chrome-extension): add Linger Chrome extension and async browser pairing。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为准入条件。

- [Official README](https://github.com/simplexai-labs/linger/blob/main/README.md)
- [Documentation](https://docs.heylinger.com/)

## English

Linger is an open-source personal agent that runs a Claude-class brain locally on your own PC, focused on local AI for consumer Macs and PCs. Its PolyStrata inference engine layers MoE experts across GPU, RAM and SSD so a 125B model runs on a 12 GB card with 64 GB of RAM, with no local token fees.

### Features

- Local models: PolyStrata keeps the busiest experts on the GPU and the rest in RAM or SSD, swapping on demand; the README lists speed figures for several MoE models on 8/12/32 GB GPUs.
- Model Autopilot: one command detects GPU, VRAM, RAM and bandwidth, recommends the best model that fits, and counts installation only after it answers a real question.
- Wiki and memory: Another Me files mail, calendar, Slack, meetings and files into a structured shared wiki each night; 95% on the LoCoMo long-term memory benchmark.
- Proactive Another Me: watches inbox, calendar and Slack, decides when to follow up by urgency and importance, and rewrites its own rules nightly via Dreaming.
- Desktop and browser: clicks and types on Mac, Windows and Linux desktops, reusing signed-in Chrome sessions; agent teams (team.md), background task delegation, model scheduling, bring-your-own-runtime (Claude Code, Codex, Pi) and voice.

### Requirements

- Desktop app (Beta): macOS 14.0+ Apple silicon, Windows x64, Linux x64 (glibc 2.35+); no Intel Mac package, use Docker Compose instead.
- Docker Compose: needs Docker with Compose and at least 5 GiB of memory for its VM; models and agents run on the connected computer.
- Local models are chosen by hardware tier; the README lists recommended models and quantizations for Mac 16/24/32 GB and NVIDIA 8/12/24 GB.

### Limitations

- The desktop app is Beta and under active development; installation or updates may hit rough edges such as Windows SmartScreen warnings on the unsigned installer and longer first-run setup while runtimes and models download.
- No Intel Mac package; Linux requires glibc 2.35 or newer.
- Docker Compose containers run only the Linger server; models and agents need an install script on the connected computer.
- The default Compose owner account is owner@linger.local / test1234; replace it and change the password for real use.

### Getting started

1. Download the desktop app for your platform from GitHub Releases and verify against SHA256SUMS.txt; Quick Install also sets up a Linger server on the machine.
2. Or clone the repo, copy .env.example to .env and run docker compose up --build --detach --wait, create the owner account and open http://localhost:3000.
3. On the connected computer run install.sh (macOS/Linux) or install.ps1 (Windows); the guided installer checks hardware and installs and verifies a local model.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-11-29T16:01:01.939698Z meets the total-Star threshold of 1,000.

Recent activity: 2026-11-29 commit feat(chrome-extension): add Linger Chrome extension and async browser pairing.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/simplexai-labs/linger/blob/main/README.md)
- [Documentation](https://docs.heylinger.com/)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/simplexai-labs/linger/commit/31734a0d523c60b7a2c95dbf4e8e1cc4fda54f9b) (2026-11-29T15:20:23Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489583&idx=1&sn=f696ab80e2aeacce57a1c6a63a02a229&chksm=e8be04f3dfc98de5f912e3da89572e367a783b330faa9cac869d44e57b401bf31d71b9678a47)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-29T16:01:01.939698Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "linger",
    "name": "Linger",
    "repository": "simplexai-labs/linger",
    "repo_node_id": "R_kgDOVo5wFA",
    "category": "ai",
    "summary": {
      "zh-CN": "运行在本机的开源个人智能体（桌面端与 Docker），内置 PolyStrata 分层本地推理、Wiki 长期记忆、桌面/浏览器自动化与多智能体协作。",
      "en": "Local-first personal agent app and Docker server featuring PolyStrata MoE offloading, nightly Wiki memory, desktop and Chrome automation, and multi-agent team workflows."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-29T16:01:01.939698Z",
        "en": "2026-11-29T16:01:01.939698Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "可完全运行在本机 PC 的开源个人 Agent，提供本地大模型推理、长期记忆、桌面自动化与多 Agent 协作。",
        "en": "An open-source personal agent that runs fully on your PC, with local model inference, long-term memory, desktop automation and agent teams."
      },
      "source_url": "https://github.com/simplexai-labs/linger/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/simplexai-labs/linger/commit/31734a0d523c60b7a2c95dbf4e8e1cc4fda54f9b",
        "occurred_at": "2026-11-29T15:20:23Z",
        "reviewed_at": "2026-11-29T16:01:01.939698Z",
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
        "url": "https://github.com/simplexai-labs/linger/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489583&idx=1&sn=f696ab80e2aeacce57a1c6a63a02a229&chksm=e8be04f3dfc98de5f912e3da89572e367a783b330faa9cac869d44e57b401bf31d71b9678a47"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "desktop-app",
        "web-ui",
        "browser-extension",
        "docker-service"
      ],
      "capabilities": [
        "polystrata-moe-local-llm-offloading",
        "hardware-aware-model-autopilot",
        "nightly-wiki-long-term-memory",
        "desktop-and-chrome-session-automation",
        "multi-agent-team-delegation"
      ],
      "inputs": [
        "natural-language-prompt",
        "desktop-screen",
        "browser-dom",
        "audio"
      ],
      "outputs": [
        "markdown",
        "desktop-screen",
        "text"
      ],
      "platforms": [
        "macos",
        "apple-silicon",
        "windows",
        "linux",
        "docker"
      ],
      "callable_entrypoint": "docker compose up --build --detach --wait",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "simplexai-labs/linger",
    "repo_node_id": "R_kgDOVo5wFA",
    "stargazers_count": 5377,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-11-29T16:01:01.939698Z",
    "source_url": "https://api.github.com/repos/simplexai-labs/linger"
  }
}
```

</details>
