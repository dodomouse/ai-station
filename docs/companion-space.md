# Companion-Space

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Johnson-Durui/Companion-Space](https://github.com/Johnson-Durui/Companion-Space)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1005 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343520Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

Companion-Space（伴学空间）是采用 Apache-2.0 许可开源的本地一对一 AI 白板伴学与间隔复习软件：学习者可拖入课本书页照片、PDF、PPT 或纯文本，点选看不懂的句子开启交互式白板讲解，由 AI 老师边画边问、定位概念误解（Misconception unpacking）、引导用自己的话复述，并按 FSRS 算法安排后续间隔复习。

应用默认仅监听本机 `127.0.0.1`（`http://127.0.0.1:8000/`），无遥测统计上报，支持复用本机已登录的编程 CLI 订阅（Codex、Claude Code、Gemini CLI、Copilot CLI、Antigravity）、本地离线模型（Ollama、LM Studio）或加密保存在本机的云端服务商 API Key。

### 主要功能

- **划句开讲与交互白板概念纠偏**：解析书页照片、PDF、PPT 或文本中的句子位置，从学生卡住的原句切入，先追问学生的直观理解以定位潜在误解，再结合白板作图、变式追问与学生复述完成闭环辅导。
- **练习题双重独立求解核对与 FSRS 复习**：备课阶段生成的练习题会在不给答案的情况下独立重解核对（代码位于 `services/api/app/teaching/check_items.py`），两次结果一致才用于提问；本地数据库记录初始误解与复述状态，按 FSRS 算法调度次日及后续复习，并支持整本书/PPT 建课与单题解答。
- **多渠道模型接入与完全离线运行**：可自动发现本机已登录的 CLI 订阅，也可接入 Ollama / LM Studio 实现数据零出境，或配置本机加密存储的 API Key；未接模型时亦可直接浏览内置示范课。
- **多角色动态立绘老师与语音选项**：内置 19 位风格各异的老师（15 位支持呼吸、眨眼、转头与口型同步立绘，4 位布偶角色，并提供 `tools/tutorpack` 自定义工具），可选微软在线语音、本机 TTS（含 `START-LOCAL-TTS.ps1` / `START-LOCAL-AVATAR.ps1`）或纯字幕模式。
- **教学对话评测脚本**：`evals/` 目录提供多角色模拟学生与逐句核查评测脚本（如 `python evals/page_lesson.py table --out docs/lessons --language zh`）。

### 环境要求

- **Windows 免配置发行包**：可从 GitHub Releases 下载 `windows-x64.zip` 便携包（内置运行时，无需单独安装 Python 或 Node.js），解压后运行 `启动 Start.bat`（或 `.\start.bat` / `start.ps1`）。
- **macOS、Linux 或源码运行**：需安装 `Git`、`Python >= 3.12` 与 `Node.js >= 24`，执行 `sh ./start.sh` 启动本机服务（仓库亦提供 `docker-compose.yml`）。
- **模型与多模态要求**：正式讲课需接入本地模型、CLI 订阅或 API Key；导入拍照书页需所选模型具备图像视觉理解能力。

### 使用限制

- 上游 README 明确说明当前界面与课程内容均为中文，且未内置年龄验证与家长控制功能（未成年人使用需成人协助配置）。
- AI 讲解仍可能出错，关键结论需回到原课本核对；2.0 讲课流程仅在 `claude-opus-5-6` 上做过完整实测，其他模型通道按公开文档对接并通过模拟服务测试。
- 整本书课程地图抽取准确度仍在改进中（README 披露 2026-11-17 评测在两门自编课程上的知识点召回率为 12.5% 与 20%，尚未达到 85% 目标）。
- Windows 发布包未购买商业代码签名（系统可能弹出拦截提示，需核对 SHA-256 后手动允许运行）；手机通过普通局域网 HTTP 访问时浏览器不允许调用麦克风，Docker Desktop 环境尚未经人工实测。
- 本次为文档复核，未安装或运行上游项目。所引提交与发行版仅证明复核窗口内仓库存在维护活动，不代表运行验证。许可不作为本次准入条件。

### 开始使用

1. Windows 用户可下载最新 `windows-x64.zip` 核对 SHA-256 后解压运行 `启动 Start.bat`；macOS / Linux 用户克隆仓库后执行 `sh ./start.sh`（国内网络可附加 `--mirror cn`），浏览器将打开 `http://127.0.0.1:8000/`。
2. 先浏览内置示范课，或在设置中选择本机 CLI 订阅、已启动的 Ollama / LM Studio 本地模型，或填入服务商 API Key，并按提示选择语音或纯字幕模式。
3. 拖入一页课本图片、PDF、PPT 或文字，点选看不懂的那一句并点击“开讲”开始白板互动辅导。

### 收录与来源

AI 任务用途已依据官方中英文 README、`package.json` 与启动脚本核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（1005），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-23 · commit](https://github.com/Johnson-Durui/Companion-Space/commit/ab25389b32b0daad4c4852239a30f96e29aaa2ef)（`Build 1.0.0 smoke data with bundled runtime so host Python needs only…`）及同日发布的 [v2.0.0 Release](https://github.com/Johnson-Durui/Companion-Space/releases/tag/v2.0.0)。

本次为文档复核，未安装或运行上游项目。所引提交与发行版仅作为窗口内活动证据，不代表实机运行验证。许可不作为本次准入条件（仓库采用 Apache-2.0 许可）。

- [官方中文 README / Official README](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/README.md)
- [官方英文 README / English README (`README.en.md`)](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/README.en.md)
- [启动脚本 / Startup script (`start.sh`)](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/start.sh)
- [包清单 / package.json](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/package.json)
- [在线课堂演示 / Online demo](https://johnson-durui.github.io/Companion-Space/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Johnson-Durui/Companion-Space)

## English

Companion-Space (`伴学空间`) is an Apache-2.0-licensed local 1-on-1 AI whiteboard tutoring and FSRS spaced-review application. Learners drop a textbook page photo, PDF, PPT, or text snippet into the local web UI, highlight the confusing sentence, and work through an interactive whiteboard lesson where an AI tutor probes prior reasoning, unpacks misconceptions visually, verifies transfer with newly solved problems, asks the learner to explain the concept back, and schedules spaced review.

The server binds exclusively to `127.0.0.1` (`http://127.0.0.1:8000/`) with no telemetry, and connects to existing local coding-CLI subscriptions (Codex, Claude Code, Gemini CLI, Copilot CLI, Antigravity), local offline models (Ollama, LM Studio), or locally encrypted provider API keys.

### Features

- **Sentence-anchored whiteboard tutoring**: Locates sentences on uploaded page photos, PDFs, PPTs, or text, starts from the learner's exact sticking point, surfaces underlying misconceptions before drawing step-by-step diagrams on the whiteboard, and prompts self-explanation.
- **Double-checked practice problems and FSRS review**: Practice items generated during lesson planning are re-solved without the answer key (`services/api/app/teaching/check_items.py`) and only presented when both solutions agree; local database storage tracks misconceptions and schedules FSRS spaced review, alongside full-book/PPT course creation and single-problem solving.
- **Flexible model routing including fully offline mode**: Reuses logged-in local CLI subscriptions, connects to Ollama or LM Studio with zero data leaving the machine, or accepts encrypted API keys; built-in demo lessons work without configuring a model.
- **Animated tutor personas and voice modes**: Ships 19 tutor personas (15 animated portraits with breathing, blinking, head movement, and lip sync plus 4 puppet tutors, extensible via `tools/tutorpack`) with choices of Microsoft online TTS, local TTS (`START-LOCAL-TTS.ps1` / `START-LOCAL-AVATAR.ps1`), or subtitles-only.
- **Reproducible lesson evaluation suite**: Includes multi-dialog evaluation scripts under `evals/` (such as `python evals/page_lesson.py table --out docs/lessons --language zh`).

### Requirements

- **Windows portable bundle**: Download the `windows-x64.zip` asset from GitHub Releases (bundles its own runtime without requiring separate Python or Node.js installations) and run `启动 Start.bat` (`.\start.bat` / `start.ps1`).
- **macOS, Linux, or running from source**: Requires `Git`, `Python >= 3.12`, and `Node.js >= 24`, launched via `sh ./start.sh` (a `docker-compose.yml` configuration is also included).
- **Model backend**: Live tutoring requires a local Ollama/LM Studio model, a supported local CLI subscription, or an API key; photographed pages require a vision-capable model.

### Limitations

- The upstream README notes that the interface and lessons are currently Chinese-only, and there are no built-in age-verification or parental-control features.
- AI tutors can still make mistakes, so key conclusions should be checked against textbooks; v2.0 tutoring was tested end-to-end only on `claude-opus-5-6`, while other providers were wired from public docs and tested against mocks.
- Whole-book curriculum mapping remains experimental (the README reports 12.5% and 20% concept recall on two test courses in its 2026-11-17 benchmark versus an 85% target).
- Windows release archives are unsigned (verify SHA-256 hashes before bypassing SmartScreen), mobile browsers block microphone access over plain LAN HTTP, and Docker Desktop has not been manually tested.
- This is a documentation review; the upstream software was not installed or run. Cited commits and releases establish activity within the review window, not runtime validation. Licensing is not an admission criterion.

### Getting started

1. On Windows, unpack `windows-x64.zip` from GitHub Releases after verifying its SHA-256 checksum and launch `启动 Start.bat`; on macOS or Linux, clone the repository and run `sh ./start.sh` (append `--mirror cn` if needed) to open `http://127.0.0.1:8000/`.
2. Preview the built-in sample lessons or connect an existing CLI subscription, a running Ollama / LM Studio instance, or a provider API key, then choose local/online voice or subtitle-only mode.
3. Drop a page image, PDF, PPT, or text snippet into the workspace, click the sentence that is unclear, and start the whiteboard session.

### Review and sources

The documented AI task use was reviewed against the official Chinese and English README files, `package.json`, and startup scripts. The Star snapshot at 2026-12-30T05:34:14.618574Z records 1005 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-23 · commit](https://github.com/Johnson-Durui/Companion-Space/commit/ab25389b32b0daad4c4852239a30f96e29aaa2ef) (`Build 1.0.0 smoke data with bundled runtime so host Python needs only…`) and the [v2.0.0 release](https://github.com/Johnson-Durui/Companion-Space/releases/tag/v2.0.0).

This is a documentation review; the upstream software was not installed or run. The cited commit and release establish activity within the review window, not runtime validation. Licensing is not an admission criterion (Apache-2.0 licensed).

- [官方中文 README / Official README](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/README.md)
- [官方英文 README / English README (`README.en.md`)](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/README.en.md)
- [启动脚本 / Startup script (`start.sh`)](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/start.sh)
- [包清单 / package.json](https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/package.json)
- [在线课堂演示 / Online demo](https://johnson-durui.github.io/Companion-Space/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Johnson-Durui/Companion-Space)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343520Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "companion-space",
    "name": "Companion-Space",
    "aliases": {
      "zh-CN": [
        "伴学空间"
      ],
      "en": [
        "Companion Space"
      ]
    },
    "repository": "Johnson-Durui/Companion-Space",
    "repo_node_id": "R_kgDOT8cP5Q",
    "category": "knowledge",
    "summary": {
      "zh-CN": "Apache-2.0 开源的本地一对一 AI 交互白板伴学与 FSRS 间隔复习软件（伴学空间），支持拖入书页图片/PDF/PPT 划句开讲、定位概念误解、出题双重核验及接入本地 CLI 订阅或 Ollama。",
      "en": "Apache-2.0 local 1-on-1 AI interactive whiteboard tutoring and FSRS spaced-review app supporting page/PDF/PPT sentence highlighting, misconception unpacking, double-checked practice problems, and local CLI or Ollama models."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343520Z",
        "en": "2026-12-30T05:34:22.343520Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "直接基于多模态大模型、本地 Ollama/LM Studio 与编程 CLI 订阅构建本地一对一交互白板伴学、概念误解诊断、出题双重求解核验与 FSRS 间隔复习工作流。",
        "en": "Connects local Ollama/LM Studio models, coding-CLI subscriptions, or API keys to run local 1-on-1 whiteboard tutoring, misconception diagnosis, double-checked practice generation, and FSRS spaced review."
      },
      "source_url": "https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Johnson-Durui/Companion-Space/commit/ab25389b32b0daad4c4852239a30f96e29aaa2ef",
        "occurred_at": "2026-12-23T19:02:26Z",
        "reviewed_at": "2026-12-30T05:34:22.343520Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的仓库提交，证明近 3 个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub commit establishes repository activity within the three-calendar-month review window; it does not constitute runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方中文 README / Official README",
        "url": "https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/README.md"
      },
      {
        "title": "官方英文 README / English README (README.en.md)",
        "url": "https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/README.en.md"
      },
      {
        "title": "启动脚本 / Startup script (start.sh)",
        "url": "https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/start.sh"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/Johnson-Durui/Companion-Space/blob/ab25389b32b0daad4c4852239a30f96e29aaa2ef/package.json"
      },
      {
        "title": "在线课堂演示 / Online demo",
        "url": "https://johnson-durui.github.io/Companion-Space/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/Johnson-Durui/Companion-Space"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "web-ui",
        "desktop-app",
        "docker-service"
      ],
      "capabilities": [
        "interactive-whiteboard-ai-tutoring",
        "misconception-detection-and-unpacking",
        "fsrs-spaced-repetition-review-scheduling",
        "local-cli-and-ollama-model-routing",
        "verified-practice-question-generation"
      ],
      "inputs": [
        "image",
        "pdf-document",
        "office-doc-ppt-xlsx",
        "text",
        "natural-language-prompt"
      ],
      "outputs": [
        "html-css",
        "audio",
        "text"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux",
        "docker",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Johnson-Durui/Companion-Space",
    "repo_node_id": "R_kgDOT8cP5Q",
    "stargazers_count": 1005,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/Johnson-Durui/Companion-Space"
  }
}
```

</details>
