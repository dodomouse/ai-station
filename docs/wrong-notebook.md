# 小马错题本 (PonyNote)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[margrop/wrong-notebook](https://github.com/margrop/wrong-notebook)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1145 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343533Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

`小马错题本 (PonyNote)`（`margrop/wrong-notebook`）是 MIT 开源、支持自托管的 AI 错题管理与家庭/学生复习平台，覆盖拍照或截图识题、AI 解析与错因诊断、分步配音 SVG 动画讲题、举一反三变式题训练、艾宾浩斯间隔复习、紧凑组卷打印与掌握度跟踪。

家长、学生与教育开发者可通过 Docker、NAS 套件、桌面端或 Android 客户端部署专属错题库，将纸质试卷错题转化为结构化知识点记录，生成带语音同步的分步几何/解题 SVG 动画，并导出 Markdown 或打印定制练习卷闭环批改。

### 主要功能

- **AI 拍照识题与有声 SVG 动画讲解**：支持拍照、截图或文字录入题目，自动生成答案解析、错因分析、知识点标签与 1–5 星难度评级，并可将解题思路渲染为与本地浏览器语音（Web Speech）或云端 TTS（MiniMax、千问、智谱 GLM-TTS、阶跃星辰、火山引擎豆包语音、OpenAI）同步的分步 SVG 动画。
- **举一反三、间隔复习与组卷打印闭环**：支持变式题自动生成与判题、基于作答历史的掌握度跟踪、艾宾浩斯今日复习计划、紧凑排版错题组卷打印、单题打印与导出 Markdown，以及纸质作答拍照回填批改。
- **全站共享真题库与多端部署**：管理员可导入小学、初中、高中多学科共享题库包（`margrop/wrong-notebook-question-bank`）供多账号按知识点选题或生成真题变式；支持 Docker（`amd64`/`arm64`）、npm、Windows/macOS/Linux 桌面版、飞牛 OS/群晖/威联通 NAS 套件及 Android 客户端。

### 环境要求

- 源码或 Node.js 环境运行要求 `Node.js >= 22.15`（基于 Next.js 与 Prisma 构建），自托管亦可直接使用官方 Docker 镜像（`Dockerfile`、`docker-compose.yml`）或各平台安装包。
- AI 识题、变式出题与云端自然语音讲题需在首次启动设置管理员后连接模型与语音服务（支持 MiniMax Code OAuth 网页免 API Key 登录，或配置硅基流动、火山引擎、OpenAI、Anthropic、Google GenAI 等接口）。

### 使用限制

- AI 识题、解析与云端 TTS 依赖外部在线模型服务或 OAuth 账号配额；纯本地浏览器 Web Speech 朗读虽免费，但音色与自然度受终端系统限制。
- 官方在线演示站采用所有访客共享的公共账号，文档明确提示切勿录入真实个人信息；AI 生成的题目解析与判题结果仍建议家长或教师结合原题复核。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 选择 Docker（`docker-compose.yml`）、npm（`wrong-notebook`）或从 [PonyNote 下载页](https://www.ponynote.com/download/) 获取桌面/NAS/Android 安装包启动服务。
2. 首次访问按界面向导创建管理员账号，并在模型设置中绑定 MiniMax Code OAuth 账号或第三方多模态模型 API 凭据。
3. 拍下或上传错题图片核对入库，体验分步 SVG 动画讲解、按知识点抽取变式练习，或按今日复习计划组卷打印并导出 Markdown。

### 收录与来源

AI 任务用途已依据中英文官方 README、`package.json` 及容器入口文件核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（1145），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · Commit f35ff4c](https://github.com/margrop/wrong-notebook/commit/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7)（智能练习页支持直接打印本题与导出 Markdown，PR #426）及 [2026-12-26 · Release v2026.12.26](https://github.com/margrop/wrong-notebook/releases/tag/v2026.12.26)。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [中文 README / Chinese README](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/README.md)
- [英文 README / English README](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/README.en.md)
- [包清单 / package.json](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/package.json)
- [容器构建文件 / Dockerfile](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/Dockerfile)
- [容器启动脚本 / docker-entrypoint.sh](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/docker-entrypoint.sh)
- [官方网站 / Official website](https://www.ponynote.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/margrop/wrong-notebook)

## English

`PonyNote (wrong-notebook)` (`margrop/wrong-notebook`) is an MIT-licensed, self-hostable AI wrong-question notebook and study-review system supporting photo/screenshot question capture, step-by-step narrated SVG animated explanations, knowledge-point tagging, variant drill generation, Ebbinghaus spaced-repetition scheduling, worksheet printing, and mastery tracking.

Families, students, and educators can self-host `PonyNote` via Docker, NAS packages, desktop installers, or Android apps to turn missed exam questions into structured study records, generate voice-synchronized SVG walkthroughs, and print or export targeted Markdown review sheets.

### Features

- **AI question recognition and narrated SVG animations**: Captures questions from photos, screenshots, or text to produce solutions, error-cause analysis, knowledge tags, and 1–5 star difficulty ratings, plus step-by-step SVG animations synchronized with browser Web Speech or cloud TTS providers (MiniMax, Qwen, Zhipu GLM-TTS, StepFun, Volcengine Doubao, OpenAI).
- **Closed-loop spaced review and worksheet printing**: Generates variant practice problems with auto-grading, tracks mastery across answer history, schedules Ebbinghaus daily reviews, assembles compact printable exam sheets (with Markdown export and photo re-upload grading), and manages multi-account progress.
- **Shared question banks and multi-platform packages**: Supports admin-imported shared K–12 question banks (`margrop/wrong-notebook-question-bank`) for zero-token topic drills or AI variant generation, with builds for Docker (`amd64`/`arm64`), npm, Windows, macOS, Linux, fnOS/Synology/QNAP NAS, and Android.

### Requirements

- Running from source or npm requires `Node.js >= 22.15` (built on Next.js and Prisma); self-hosting is also supported through the official `Dockerfile` / `docker-compose.yml` or prebuilt platform installers.
- After completing the first-run administrator wizard, AI OCR/explanations and cloud TTS require connecting an AI provider (supports API-key-free login via MiniMax Code OAuth as well as SiliconFlow, Volcengine, OpenAI, Anthropic, and Google GenAI credentials).

### Limitations

- AI question parsing, variant generation, and natural cloud TTS depend on online model services or OAuth account quotas; offline Web Speech narration depends on the client device's built-in voices.
- The public demo site uses a shared account visible to all visitors and must not be used for personal data; AI-generated solutions and grading should be verified against source coursework.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Deploy with Docker (`docker-compose.yml`), npm (`wrong-notebook`), or download a desktop/NAS/Android package from [ponynote.com/download](https://www.ponynote.com/download/).
2. Follow the first-launch wizard to create an administrator account and configure MiniMax Code OAuth or your preferred multimodal LLM/TTS provider.
3. Photograph or upload a missed question to verify OCR output, step through its narrated SVG explanation, practice generated variants, and print or export Markdown review worksheets.

### Review and sources

The AI educational workflow and deployment options were reviewed against `README.md`, `README.en.md`, `package.json`, `Dockerfile`, and `docker-entrypoint.sh`. The Star snapshot at 2026-12-30T05:34:14.618574Z records 1145 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · Commit f35ff4c](https://github.com/margrop/wrong-notebook/commit/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7) (direct single-question printing and Markdown export on the smart practice page, #426) and [2026-12-26 · Release v2026.12.26](https://github.com/margrop/wrong-notebook/releases/tag/v2026.12.26).

This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [中文 README / Chinese README](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/README.md)
- [英文 README / English README](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/README.en.md)
- [包清单 / package.json](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/package.json)
- [容器构建文件 / Dockerfile](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/Dockerfile)
- [容器启动脚本 / docker-entrypoint.sh](https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/docker-entrypoint.sh)
- [官方网站 / Official website](https://www.ponynote.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/margrop/wrong-notebook)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343533Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "wrong-notebook",
    "name": "PonyNote (wrong-notebook)",
    "name_zh": "小马错题本 (PonyNote)",
    "repository": "margrop/wrong-notebook",
    "repo_node_id": "R_kgDOVOL_MA",
    "category": "knowledge",
    "summary": {
      "zh-CN": "支持 Docker、NAS、桌面与 Android 自托管的 MIT 开源 AI 错题本，提供拍照识题解析、有声分步 SVG 动画讲题、举一反三变式训练、艾宾浩斯复习与组卷打印导出。",
      "en": "MIT-licensed self-hosted AI wrong-question notebook (Web, Docker, NAS, desktop, and Android) supporting photo question recognition, narrated step-by-step SVG animations, variant drills, spaced repetition, and printable/Markdown worksheets."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343533Z",
        "en": "2026-12-30T05:34:22.343533Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "结合多模态大模型与 TTS 语音合成完成拍照识题、错因分析、分步 SVG 动画配音讲题、变式出题与拍照批改，构成完整的 AI 辅助错题复习闭环。",
        "en": "Integrates multimodal LLMs and TTS synthesis for photo question extraction, error diagnosis, voice-synchronized SVG animated explanations, variant problem generation, and photo-based worksheet grading."
      },
      "source_url": "https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/margrop/wrong-notebook/commit/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7",
        "occurred_at": "2026-12-29T13:19:38Z",
        "reviewed_at": "2026-12-30T05:34:22.343533Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "默认分支提交支持智能练习页直接打印单题与导出 Markdown（#426），证明近 3 个日历月窗口内活跃维护。",
          "en": "Default-branch commit adding single-question printing and Markdown export on the smart practice page (#426) within the three-calendar-month review window."
        }
      },
      {
        "type": "release",
        "url": "https://github.com/margrop/wrong-notebook/releases/tag/v2026.12.26",
        "occurred_at": "2026-12-26T11:26:16Z",
        "reviewed_at": "2026-12-30T05:34:22.343533Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "发布 v2026.12.26 正式版本，属于复核窗口内的有效发布记录。",
          "en": "Published release v2026.12.26 within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "中文 README / Chinese README",
        "url": "https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/README.md"
      },
      {
        "title": "英文 README / English README",
        "url": "https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/README.en.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/package.json"
      },
      {
        "title": "容器构建文件 / Dockerfile",
        "url": "https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/Dockerfile"
      },
      {
        "title": "容器启动脚本 / docker-entrypoint.sh",
        "url": "https://github.com/margrop/wrong-notebook/blob/f35ff4cc4a4fcf8fcc846cd41f639ff8876fc9d7/docker-entrypoint.sh"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://www.ponynote.com"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/margrop/wrong-notebook"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "personal-productivity-utilities",
      "interfaces": [
        "web-ui",
        "desktop-app",
        "mobile-app",
        "docker-service"
      ],
      "capabilities": [
        "ocr-wrong-question-capture",
        "narrated-svg-step-by-step-tutoring",
        "spaced-repetition-mastery-tracking",
        "variant-exercise-and-worksheet-printing",
        "shared-question-bank-management"
      ],
      "inputs": [
        "image",
        "text",
        "natural-language-prompt"
      ],
      "outputs": [
        "svg-diagram",
        "audio",
        "markdown",
        "html-css"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux",
        "android",
        "docker",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "margrop/wrong-notebook",
    "repo_node_id": "R_kgDOVOL_MA",
    "stargazers_count": 1145,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/margrop/wrong-notebook"
  }
}
```

</details>
