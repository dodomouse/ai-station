# NOCA

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/NOCA](https://github.com/NVIDIA/NOCA)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 7794 |
| 评估时间 / Evaluated at | 2026-12-22T16:00:51.243241Z |

## 中文

NOCA（NVIDIA-Labs Open Computer Agent）是面向研究者的实验性工具包，用于在隔离的目标机器上由 AI 智能体操作桌面应用、浏览器和终端，并观察、约束与审计其操作。

它帮助 AI 完成具体计算机操作任务并控制风险：目标机与智能体沙盒分离，沙盒由 NVIDIA OpenShell 提供文件系统与网络运行时管控，模型凭证留在沙盒之外，工具审批与执行事件可供事后分析。

### 主要功能

- CLI（Go）创建并管理虚拟机与 agent 沙盒、路由模型请求、启动并监控任务；Agent（Python，基于 Pydantic AI）运行在 OpenShell 沙盒内，具备 computer、browser、terminal 三类工具，容器镜像为 `ghcr.io/nvidia/noca`。
- 目标机上的 VM services 通过 HTTPS 控制器接受指令，按目标用户会话操作屏幕、浏览器与终端；目标机与 agent 沙盒完全分离。
- 三角色分工：planner 提出步骤，executor 通过 computer、browser 或 terminal 工具执行，assessor 对照任务要求评估结果；规划与执行可配置不同的 OpenAI 兼容端点，不内置模型权重。
- 可配置工具审批与输入请求，CLI 路由器把模型服务凭证挡在沙盒之外；任务状态与执行事件落盘，可读取日志、审批记录与结果并通过 CLI 控制继续或停止。
- 支持接入 MCP 服务器工具，以及不经模型、由本地编码智能体或操作员逐条决定控制器请求的 Lite 模式；官方 README 提供可复现示例任务与基准成绩。

### 环境要求

- 操作端（文章援引官方文档）：Linux amd64/arm64 且 systemd 用户服务可用，或 macOS Apple Silicon 且已登录 launchd 用户会话；WSL2 需满足 Linux 侧要求。
- 需要 Docker CLI 与可通过绝对 Unix socket 访问的 Linux 容器引擎；NOCA 自行解析并管理 OpenShell v0.1.4；默认在宿主端用 Cosign 验签 agent 镜像，自定义未签名镜像可显式跳过本次验签。
- 目标机需已登录桌面会话并具备平台权限：可用 Multipass 建 VM、通过 SSH 密码认证注册远程机器，或用 `vm add local` 注册操作端桌面；Linux 上视觉捕获和输入需要 X11。
- 需自备 OpenAI 兼容、支持看图与工具调用的模型服务端点；项目不自带任何模型权重，调用费用自理。

### 使用限制

- 定位为研究用实验性工具包，不是成品办公软件；部署涉及容器、虚拟机、验签与模型路由，配置成本较高。
- README 列出的 OSWorld、WebArena-Verified、MyPCBench、WeaveBench 成绩及任务 061 的轨迹是特定模型与环境下的基准记录；该轨迹不是快速上手教程或当前版本输出，对应数据集目前受限访问，结果随模型、任务与目标环境变化。
- 并行运行多台虚拟机与沙盒会带来明显的内存与磁盘占用；软件会自动获取 OpenShell 发行版、NOCA agent 镜像与 VM 服务归档等外部材料，使用者需自行核验其安全性与条款，软件按 `AS IS` 提供。
- NVIDIA 自研代码采用 Apache-2.0，第三方组件保留各自许可与署名要求。

### 开始使用

1. 按 [Quick Start](https://nvidia-noca.docs.buildwithfern.com/noca/docs/quickstart) 准备操作端环境、Docker/Cosign 与模型路由，命令与配置见 [CLI documentation](https://github.com/NVIDIA/NOCA/blob/main/docs/cli/README.md)。
2. 用 Multipass 或 SSH 准备已登录桌面的目标机并注册为 target，再从 [examples/demos/README.md](https://github.com/NVIDIA/NOCA/blob/main/examples/demos/README.md) 选择一个可复现示例任务。
3. 用 CLI 启动任务，观察审批与输入请求，用 `noca task result` 查看结果、用 `noca task respond` 回复确认；结束后清理沙盒与虚拟机。

### 收录与来源

AI 任务用途已依据官方 README 核对：它让智能体在隔离桌面上操作真实桌面应用、浏览器和终端，并提供安全策略、审批与轨迹审计。Star 为 2026-12-22T16:00:51Z 的快照（7794），达到总量 ≥1,000 条件，无需另外核对月净增。

近期活动：[2026-12-22 · commit](https://github.com/NVIDIA/NOCA/commit/e26b0e9b765433325c34fd5504e650d8fa470916)。合并 PR #82（feat/open-weight-model-compat），处于 2026-09-22 至 2026-12-22 的 3 个日历月活动窗口内。

本次为文档复核，未安装或运行上游项目；上述提交与基准记录仅证明窗口内活动，不代表运行验证。许可不作为本次准入条件。

- [Official README](https://github.com/NVIDIA/NOCA/blob/main/README.md)
- [Quick Start](https://nvidia-noca.docs.buildwithfern.com/noca/docs/quickstart)
- [Overview](https://nvidia-noca.docs.buildwithfern.com/noca/docs/overview)
- [CLI Reference](https://github.com/NVIDIA/NOCA/blob/main/docs/cli/README.md)
- [Architecture](https://github.com/NVIDIA/NOCA/blob/main/docs/architecture.md)
- [Examples](https://github.com/NVIDIA/NOCA/blob/main/examples/demos/README.md)
- [Paper (arXiv:2612.29645)](https://arxiv.org/abs/2612.29645)

## English

NOCA (NVIDIA-Labs Open Computer Agent) is an experimental toolkit for researchers studying secure computer use by AI agents across desktop applications, browsers and terminals on an isolated target machine.

It helps AI accomplish concrete computer-use tasks while bounding risk: the target machine is separate from the agent sandbox, NVIDIA OpenShell enforces filesystem and network runtime controls, model credentials stay outside the sandbox, and tool approvals plus execution events are saved for inspection.

### Features

- A Go CLI creates and manages VMs and agent sandboxes, routes model requests, and starts and monitors tasks. The Python agent, built on Pydantic AI, runs inside an OpenShell sandbox with computer, browser and terminal tools; its image is published as `ghcr.io/nvidia/noca`.
- VM services on the target machine accept HTTPS controller requests and act through the target user's session to control screen, browser and terminal.
- Three agent roles: a planner proposes steps, executors act through computer, browser or terminal tools, and an assessor evaluates results against task requirements. Planning and execution can use different OpenAI-compatible endpoints; no model weights are bundled.
- Configurable tool approvals and input requests, with the CLI router keeping provider credentials out of the sandbox. Task state and execution events are saved for log review, approval handling, and start/stop control.
- Supports tools from MCP servers, plus a Lite mode that sends direct controller requests without a model, driven by a local coding agent or operator. The README documents repeatable example tasks and benchmark results.

### Requirements

- Operator host (deployment requirements cited from official docs in the reviewed article): Linux amd64/arm64 with systemd user services, or macOS Apple Silicon with a logged-in launchd user session; WSL2 must satisfy the Linux requirements.
- Docker CLI and a Linux container engine reachable through an absolute Unix socket. NOCA parses and manages OpenShell v0.1.4 itself. Agent images are verified with Cosign by default; a custom unsigned image can explicitly skip verification for that run.
- A target machine with a logged-in desktop session and platform permissions: a Multipass VM, a remote machine registered over SSH password authentication, or `vm add local` for the operator's own desktop. Linux visual capture and input require X11.
- An OpenAI-compatible model endpoint capable of image understanding and tool calling; NOCA bundles no model weights and API costs are paid by the user.

### Limitations

- An experimental research toolkit rather than a finished office product; setup spans containers, VMs, image verification and model routing.
- The OSWorld, WebArena-Verified, MyPCBench and WeaveBench results and the task 061 trajectory in the README are recorded benchmark runs with specific models and environments. That trajectory is not quickstart output or a run of the current release, and its dataset is currently restricted; outcomes depend on the configured model, task and target environment.
- Running multiple VMs and sandboxes in parallel consumes substantial memory and disk. The software automatically retrieves external materials including OpenShell releases, NOCA agent images and VM service archives; users must review their security and terms, and the software is provided `AS IS`.
- NVIDIA-authored code is licensed under Apache-2.0; third-party components retain their own licenses and attribution requirements.

### Getting started

1. Follow the [Quick Start](https://nvidia-noca.docs.buildwithfern.com/noca/docs/quickstart) to prepare the operator host, Docker/Cosign and model routing; see the [CLI documentation](https://github.com/NVIDIA/NOCA/blob/main/docs/cli/README.md) for commands and configuration.
2. Prepare a target machine with a logged-in desktop using Multipass or SSH, register it as a target, and pick a repeatable task from [examples/demos/README.md](https://github.com/NVIDIA/NOCA/blob/main/examples/demos/README.md).
3. Start the task with the CLI, respond to approvals and input requests, inspect output with `noca task result` and reply with `noca task respond`; clean up the sandbox and VM when finished.

### Review and sources

The documented AI task use was reviewed: agents operate real desktop applications, browsers and terminals on an isolated target machine with sandbox policies, approvals and audit traces. The Star snapshot at 2026-12-22T16:00:51Z is 7794, meeting the total-Star threshold of 1,000; a monthly Star-growth check is therefore unnecessary.

Recent activity: [2026-12-22 · commit](https://github.com/NVIDIA/NOCA/commit/e26b0e9b765433325c34fd5504e650d8fa470916), merging PR #82 (feat/open-weight-model-compat), within the three-calendar-month window from 2026-09-22 to 2026-12-22.

This is a documentation review; the upstream software was not installed or run. The cited commit and benchmark records establish activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/NVIDIA/NOCA/blob/main/README.md)
- [Quick Start](https://nvidia-noca.docs.buildwithfern.com/noca/docs/quickstart)
- [Overview](https://nvidia-noca.docs.buildwithfern.com/noca/docs/overview)
- [CLI Reference](https://github.com/NVIDIA/NOCA/blob/main/docs/cli/README.md)
- [Architecture](https://github.com/NVIDIA/NOCA/blob/main/docs/architecture.md)
- [Examples](https://github.com/NVIDIA/NOCA/blob/main/examples/demos/README.md)
- [Paper (arXiv:2612.29645)](https://arxiv.org/abs/2612.29645)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/NVIDIA/NOCA/commit/e26b0e9b765433325c34fd5504e650d8fa470916) (2026-12-22T15:19:54Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490285&idx=1&sn=35fed6c458b4ae74ea86cd79d863d7b2&chksm=e8be0631dfc98f27743a5b6a819edd40b069ee4af2e868fca4327568abb76c38cefdd31ace11)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-22T16:00:51.243241Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "noca",
    "name": "NOCA",
    "repository": "NVIDIA/NOCA",
    "repo_node_id": "R_kgDOTfjnzQ",
    "category": "automation",
    "summary": {
      "zh-CN": "NVIDIA 实验性计算机操作智能体工具包（含 Go CLI 与 OpenShell 沙盒），让 AI 在隔离目标机的桌面、浏览器与终端执行任务并记录审批审计。",
      "en": "NVIDIA's experimental Go CLI and OpenShell-sandboxed computer-use agent toolkit operating isolated desktop, browser, and terminal targets with approvals and audit logs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-22T16:00:51.243241Z",
        "en": "2026-12-22T16:00:51.243241Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向研究者的实验性计算机使用工具包，让 AI 智能体在隔离目标机的桌面、浏览器与终端执行任务并审计操作。",
        "en": "Experimental toolkit for running AI computer-use agents on isolated desktop, browser and terminal targets with audited controls."
      },
      "source_url": "https://github.com/NVIDIA/NOCA/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/NOCA/commit/e26b0e9b765433325c34fd5504e650d8fa470916",
        "occurred_at": "2026-12-22T15:19:54Z",
        "reviewed_at": "2026-12-22T16:00:51.243241Z",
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
        "url": "https://github.com/NVIDIA/NOCA/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490285&idx=1&sn=35fed6c458b4ae74ea86cd79d863d7b2&chksm=e8be0631dfc98f27743a5b6a819edd40b069ee4af2e868fca4327568abb76c38cefdd31ace11"
      }
    ],
    "ai_profile": {
      "subdomain": "desktop-mobile-automation",
      "interfaces": [
        "cli",
        "docker-service",
        "http-api"
      ],
      "capabilities": [
        "isolated-vm-computer-use-agent",
        "openshell-sandbox-credential-isolation",
        "desktop-browser-terminal-control",
        "tool-approval-audit-logging"
      ],
      "inputs": [
        "natural-language-prompt",
        "desktop-screen",
        "browser-dom"
      ],
      "outputs": [
        "json-yaml",
        "text",
        "desktop-screen"
      ],
      "platforms": [
        "linux",
        "macos",
        "apple-silicon",
        "docker"
      ],
      "callable_entrypoint": "noca task result",
      "constraints": [
        "requires-docker",
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/NOCA",
    "repo_node_id": "R_kgDOTfjnzQ",
    "stargazers_count": 7794,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-22T16:00:51.243241Z",
    "source_url": "https://api.github.com/repos/NVIDIA/NOCA"
  }
}
```

</details>
