# Magnitude

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 13364 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:14.949208Z |

## 中文

Magnitude 是一个开源推理引擎，把模型分布到 GPU、内存和 SSD，使它们能在普通 Mac 与 PC 上运行。它支持 Apple Silicon、NVIDIA、AMD、Intel 或纯 CPU，并可一键接入 Pi、OpenCode、Hermes、Codex 等已在使用的代理。

它帮助 AI 完成任务的方式是通过 OpenAI 兼容 API 提供本地开源模型服务；模型下载后无需 token 费用或 API 密钥，提示词与文件留在本机。

### 主要功能

- 把稀疏 MoE 专家分层放到显存、系统内存与 NVMe SSD，按 token 预测并预取后续专家。
- 下载模型时按实际芯片自动编译并优化内核，匹配推测解码草稿模型。
- 自动探测机器配置并推荐合适模型；为并发代理提供弹性 KV 内存与共享前缀缓存。
- 提供桌面安装包、纯 CLI 安装与 Docker 安装三种入口。
- 完全本地、私密，Apache 2.0 许可。

### 环境要求

- 必需：macOS、Linux 或 Windows，配备 Apple Silicon、NVIDIA、AMD、Intel GPU 或仅 CPU；显存至少容纳模型的活跃专家。
- 可选：服务器可只装 CLI；可选 Docker 容器安装；更快的 NVMe SSD 可改善溢出到磁盘时的速度。
- 凭据：本地推理无需 API 密钥；与其他代理对接通过 OpenAI 兼容 API，不要求任何提供方密钥。

### 使用限制

- 仅支持受支持模型族的 Hugging Face GGUF 模型；热门开放权重模型族有专门优化内核。
- 显存与内存能缓存的专家越多越快，大量溢出时速度取决于 SSD 性能。
- 使用前需下载模型；下载后无需联网。
- 官方基准是在特定机器（Mac mini M5 Pro、RTX 3090、DGX Spark、RTX 5090）上测得，不代表所有硬件表现。

### 开始使用

1. 下载对应系统的安装包（macOS DMG、Windows exe、Linux deb/rpm/pacman），或使用纯 CLI 的 curl 脚本。
2. 搭建服务器时可只装 CLI，Docker 是替代方案。
3. 一键连接所用代理，或通过 OpenAI 兼容 API 对接。
4. 下载推荐的 GGUF 模型后开始对话。

### 来源

近三个月活动：[2026-12-09 · commit](https://github.com/magnitudedev/magnitude/commit/21103e15283cad5a6119ba30d1a2779e5cf440a3)（更新 Cargo.lock 依赖）。Star 快照 13364，评估时间 2026-12-09T04:04:14Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/magnitudedev/magnitude/blob/main/README.md)
- [Documentation](https://docs.magnitude.dev)
- [CLI-only installation](https://docs.magnitude.dev/installation/cli-only)

## English

Magnitude is an open-source inference engine that spreads models across your GPU, RAM, and SSD so they run on everyday Macs and PCs. It works on Apple Silicon, NVIDIA, AMD, Intel, or CPU only, and connects in one click to agents such as Pi, OpenCode, Hermes, and Codex.

It supports AI tasks by serving local open-weight models through an OpenAI-compatible API; once a model is downloaded there are no token costs or API keys, and prompts and files stay on the machine.

### Features

- Streams sparse MoE experts across VRAM, system RAM, and NVMe SSD, predicting and prefetching upcoming experts per token.
- Compiles and tunes kernels on the actual chip at download time and pairs models with speculative decoding drafters.
- Profiles the machine and recommends models; offers flexible KV memory and shared prefix caches for concurrent agents.
- Provides desktop installers, CLI-only install, and Docker images.
- Fully local and private under Apache 2.0.

### Requirements

- Required: macOS, Linux, or Windows with any Apple Silicon, NVIDIA, AMD, or Intel GPU, or CPU only. VRAM must fit at least the active experts of a model.
- Optional: CLI-only install for servers; Docker container install; a faster NVMe SSD improves spill performance.
- Credentials: none for local inference; agent integration uses the OpenAI-compatible API and does not require any provider key.

### Limitations

- Only GGUF models in supported families are covered; optimized kernels exist for the most popular open-weight families.
- The more experts cached in VRAM and RAM, the faster it runs; heavy spill depends on SSD speed.
- A model must be downloaded first; no internet is needed afterwards.
- Published benchmarks were measured on specific machines and are not a general guarantee.

### Getting started

1. Download the installer for your OS (DMG, Windows exe, or Linux deb/rpm/pacman), or use the CLI-only curl script.
2. For a server, install CLI only; Docker is an alternative.
3. Connect an agent in one click, or integrate via the OpenAI-compatible API.
4. Download a recommended GGUF model and start using it.

### Sources

Recent activity: [2026-12-09 · commit](https://github.com/magnitudedev/magnitude/commit/21103e15283cad5a6119ba30d1a2779e5cf440a3) (Cargo.lock dependency update). Star snapshot 13364, evaluated at 2026-12-09T04:04:14Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/magnitudedev/magnitude/blob/main/README.md)
- [Documentation](https://docs.magnitude.dev)
- [CLI-only installation](https://docs.magnitude.dev/installation/cli-only)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/magnitudedev/magnitude/commit/21103e15283cad5a6119ba30d1a2779e5cf440a3) (2026-12-09T02:18:52Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:14.949208Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "magnitude",
    "name": "Magnitude",
    "repository": "magnitudedev/magnitude",
    "repo_node_id": "R_kgDOS4cbDA",
    "category": "ai",
    "summary": {
      "zh-CN": "把稀疏 MoE GGUF 模型分层调度至 GPU、内存与 SSD 的本地推理引擎，提供桌面端、CLI、Docker 与 OpenAI 兼容 API。",
      "en": "Local GGUF inference engine (desktop app, CLI, Docker, and OpenAI-compatible API) that tiers sparse MoE experts across GPU, RAM, and NVMe SSD for local coding agents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:14.949208Z",
        "en": "2026-12-09T04:04:14.949208Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把开源模型分布到 GPU、内存与 SSD 的本地推理引擎，可一键接入多种编码代理。",
        "en": "An open-source inference engine that spreads models across GPU, RAM and SSD and connects to coding agents."
      },
      "source_url": "https://github.com/magnitudedev/magnitude/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/magnitudedev/magnitude/commit/21103e15283cad5a6119ba30d1a2779e5cf440a3",
        "occurred_at": "2026-12-09T02:18:52Z",
        "reviewed_at": "2026-12-09T04:04:14.949208Z",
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
        "url": "https://github.com/magnitudedev/magnitude/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli",
        "http-api",
        "desktop-app",
        "docker-service"
      ],
      "capabilities": [
        "gpu-ram-ssd-moe-offloading",
        "predictive-expert-prefetching",
        "openai-compatible-local-serving",
        "speculative-decoding-compilation"
      ],
      "inputs": [
        "model-weights",
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "apple-silicon",
        "linux",
        "windows",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "magnitudedev/magnitude",
    "repo_node_id": "R_kgDOS4cbDA",
    "stargazers_count": 13364,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:14.949208Z",
    "source_url": "https://api.github.com/repos/magnitudedev/magnitude"
  }
}
```

</details>
