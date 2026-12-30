# code2video-nano

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[nanolize/code2video-nano](https://github.com/nanolize/code2video-nano)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 26 |
| 评估时间 / Evaluated at | 2026-12-23T14:56:45Z |
| 快照时间 / Snapshot recorded at | 2026-12-23T14:56:45Z |

## 中文

`code2video-nano` 是 [nanolize](nanolize.md#中文) 配套公开的 21 个 Code2Video 程序化视频项目渲染源码与创作提示词仓库。仓库包含 23 组对照（共 46 个版本），每组将未使用技能的基线版本（`no-skill/`）与使用 Nano Skills（`nano-code2video`）生成的精简版本（`with-skill/`）并列呈现，用于研究和对照 AI 编码智能体生成程序化视频代码的写法、结构精简方式与渲染入口。

项目同时提供离线源码浏览器（`index.html`）、版本索引表（`sources.csv`）与文件清单（`files.csv`），便于在 AI 视频编程任务中直接检索创意简报（`PROMPT.md`）、场景源码与 `render.sh` 渲染脚本作为参考样本。

### 主要功能

- **21 个项目、23 组双版本对照（共 46 个版本）**：每个项目包含创作简报 `PROMPT.md`，以及 `no-skill/` 与 `with-skill/` 两个目录（其中 *Abyssal Bloom* 与 *Cyber Harbor Bridge* 各含 `variant-a/`、`variant-b/` 两组对照）。
- **多渲染技术栈覆盖**：涵盖 Blender Cycles / Blender 4.3 Cycles、ModernGL + GLSL、Three.js + WebGL 与纯 C++17 光线追踪器四类程序化视频管线。
- **离线浏览与结构化索引**：提供可本地打开的 `index.html` 离线源码对比页面、`sources.csv`（列出各版本入口脚本、主场景文件、创作要求与源文件数）以及 `files.csv`（按项目列出全部文件）。
- **可本地复现的渲染脚本约定**：每个版本附带 `render.sh`，支持通过 `PY`、`BLENDER`、`NODE_PATH`、`THREE_DIR`、`CHROMIUM_EXEC` 等环境变量覆盖本机工具或依赖路径。

### 环境要求

- **仅浏览提示词与源码对比**：下载仓库后用任意浏览器打开 `index.html`，或直接查阅各项目的 `PROMPT.md`、`sources.csv` 与源码文件，无需额外运行环境。
- **本地运行 `render.sh` 渲染视频**：按目标项目依赖准备 `ffmpeg`、`ffprobe` 与 Python（须在 `PATH` 中）；视具体渲染器还需要支持 EGL 的 GPU、Blender（含 Blender 4.3 Cycles 项目）、Node.js + Chromium（Three.js/WebGL 项目）或 C++17 编译器；在计算集群上须在自有资源配额内执行脚本。

### 使用限制

- 官方明确说明本次公开源码已做脱敏（移除了归档来源、实验账号、作业 ID 与会话记录）并通过静态检查，但**未对本次公开版逐一执行完整渲染验证**。
- 仓库在 GitHub 上未声明开源许可文件（API `license: null`），二次分发或商用前需自行向仓库维护者确认授权条款。
- 本仓库是提示词与渲染源码对照样本库，不包含 `nano-code2video` 技能本体或 `nanolize` 重写工具（见 [nanolize](nanolize.md#中文)）。
- **Star 门槛例外说明**：本词条按用户 2026-12-23 明确指令豁免本次 Star 条件收录，快照时仅 26 Star，未达 1,000 总 Star 或近一月净增 500 门槛。本次为文档复核，未安装或渲染上游项目。

### 开始使用

1. 克隆或下载 `https://github.com/nanolize/code2video-nano`，在浏览器中打开根目录的 `index.html` 浏览 21 个项目的创意简报与 `no-skill/`、`with-skill/` 源码差异，或查看 `sources.csv` 定位目标渲染器与主场景文件。
2. 若需本地渲染单个版本，先阅读对应项目的 `PROMPT.md` 与 `render.sh` 依赖说明，再按官方示例进入目录执行渲染（例如 `cd lantern-pavilion/no-skill && bash render.sh`，或切换到 `with-skill/` 渲染 Nano Skills 版本）。
3. 如本机工具位于自定义路径，按脚本说明通过 `PY`、`BLENDER`、`NODE_PATH`、`THREE_DIR` 或 `CHROMIUM_EXEC` 环境变量传入路径。

### 收录与来源

AI 任务用途已依据官方文档核对（提供面向 AI 编码智能体程序化视频生成的创作简报与 `no-skill` / `with-skill` 源码对照样本）。2026-12-23T14:56:45Z 的快照为 **26 Star**（建仓于 2026-12-18），未达总量 1,000 或近 1 个日历月净增 500 的门槛。用户于 2026-12-23 明确指令豁免本次 Star 门槛并单独收录，仅豁免本次 Star 条件；AI 任务用途与近 3 个日历月活动均已核对。

近期活动：[2026-12-18 · commit](https://github.com/nanolize/code2video-nano/commit/701287507fbae9b01802431abd4f904e9cea17bf)（补充各项目 Nano Skills 的 token 与成本降幅说明）。许可不作为准入条件；本次为文档复核，未安装或运行上游渲染脚本。

- [Official README](https://github.com/nanolize/code2video-nano/blob/main/README.md)
- [Version Index (`sources.csv`)](https://github.com/nanolize/code2video-nano/blob/main/sources.csv)
- [File Inventory (`files.csv`)](https://github.com/nanolize/code2video-nano/blob/main/files.csv)
- [Companion Toolkit (`NVlabs/nanolize`)](https://github.com/NVlabs/nanolize)

## English

`code2video-nano` is the companion source repository for [nanolize](nanolize.md#english), containing the creative briefs and rendering source code for 21 procedural Code2Video projects. Across 23 comparisons (46 total versions), each project pairs a baseline version (`no-skill/`) with a version written using Nano Skills (`with-skill/`), providing concrete prompt-and-code references for AI coding agents working on procedural video generation.

The repository includes an offline HTML source browser (`index.html`), a version index (`sources.csv`), and a file inventory (`files.csv`) to compare scene structures, prompts (`PROMPT.md`), and render scripts (`render.sh`).

### Features

- **21 projects, 23 paired comparisons (46 versions)**: Every project provides a `PROMPT.md` creative brief alongside `no-skill/` and `with-skill/` implementations (*Abyssal Bloom* and *Cyber Harbor Bridge* each provide two pairs under `variant-a/` and `variant-b/`).
- **Multiple procedural rendering stacks**: Covers Blender Cycles / Blender 4.3 Cycles, ModernGL + GLSL, Three.js + WebGL, and C++17 ray tracers.
- **Offline browsing and structured manifests**: Ships `index.html` for local side-by-side code inspection, `sources.csv` mapping each version's entry script, main scene file, brief, and file count, and `files.csv` listing all project files.
- **Configurable local render scripts**: Each version includes a `render.sh` script that honors environment overrides such as `PY`, `BLENDER`, `NODE_PATH`, `THREE_DIR`, and `CHROMIUM_EXEC` when used.

### Requirements

- **Browsing briefs and source comparisons only**: Download or clone the repository and open `index.html` in a browser, or read `PROMPT.md`, `sources.csv`, and source files directly.
- **Running `render.sh` locally**: Requires `ffmpeg`, `ffprobe`, and Python on `PATH` as needed by the chosen project, plus stack-specific dependencies such as a GPU with EGL support, Blender (including Blender 4.3 Cycles), Node.js and Chromium (Three.js/WebGL), or a C++17 toolchain; on compute clusters, run within your own allocation.

### Limitations

- The maintainers note that provenance metadata, experiment accounts, job IDs, and session logs were removed before release; the source passed static checks, but **full renders were not verified for this release**.
- No license file is declared in the GitHub repository (`license: null`); verify reuse terms with the maintainers before redistributing or using commercially.
- This repository provides reference prompts and paired rendering code rather than the `nano-code2video` skill or `nanolize` CLI itself (see [nanolize](nanolize.md#english)).
- **Star-threshold exception disclosure**: Included under an explicit user-directed Star-threshold waiver recorded on 2026-12-23; the snapshot records 26 Stars, below the 1,000 total and 500 monthly net-growth thresholds. This is a documentation review; no upstream render scripts were executed.

### Getting started

1. Clone or download `https://github.com/nanolize/code2video-nano`, open `index.html` offline to browse briefs and compare `no-skill/` vs. `with-skill/` code, or inspect `sources.csv` to locate entry scripts and renderers.
2. To render a project locally, read its `PROMPT.md` and `render.sh` dependencies, then run the entry script from the chosen version directory (for example `cd lantern-pavilion/no-skill && bash render.sh`, or use `with-skill/` for the Nano Skills version).
3. Pass local tool or package paths via `PY`, `BLENDER`, `NODE_PATH`, `THREE_DIR`, or `CHROMIUM_EXEC` where supported by the script.

### Review and sources

The documented AI task use was reviewed (creative briefs and paired `no-skill/` vs. `with-skill/` procedural video code supporting AI Code2Video generation and comparison). The snapshot at 2026-12-23T14:56:45Z records **26 Stars** (repository created 2026-12-18), below both the 1,000 total-Star threshold and the 500 monthly net-growth threshold.

The user explicitly authorized a one-time Star-threshold waiver on 2026-12-23 to include `nanolize/code2video-nano` separately. Only the Star criterion is waived for this review; AI task relevance and activity within the past three calendar months were still verified.

Recent activity: [2026-12-18 · commit](https://github.com/nanolize/code2video-nano/commit/701287507fbae9b01802431abd4f904e9cea17bf), documenting Nano Skills token and cost reductions for each project. Licensing is not an admission criterion; this is a documentation review and upstream software was not installed or run.

- [Official README](https://github.com/nanolize/code2video-nano/blob/main/README.md)
- [Version Index (`sources.csv`)](https://github.com/nanolize/code2video-nano/blob/main/sources.csv)
- [File Inventory (`files.csv`)](https://github.com/nanolize/code2video-nano/blob/main/files.csv)
- [Companion Toolkit (`NVlabs/nanolize`)](https://github.com/NVlabs/nanolize)

## Review evidence

本次依据用户提供的 GitHub 链接及 2026-12-23 明确的 Star 门槛豁免授权，通过 GitHub API 与官方文档（`README.md`、`sources.csv`）完成复核，未安装或运行上游渲染脚本。

Reviewed from the user-provided GitHub link under the explicit 2026-12-23 Star-threshold waiver using GitHub API metadata and official documentation (`README.md`, `sources.csv`); upstream render scripts were not installed or run.

- [GitHub activity](https://github.com/nanolize/code2video-nano/commit/701287507fbae9b01802431abd4f904e9cea17bf) (2026-12-18T19:24:57Z)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T14:56:45Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "user_directed_exception",
    "exception_id": "code2video-nano-star-2026-12-23"
  },
  "metadata": {
    "schema_version": 1,
    "id": "code2video-nano",
    "name": "code2video-nano",
    "repository": "nanolize/code2video-nano",
    "repo_node_id": "R_kgDOWY2c3g",
    "category": "media",
    "summary": {
      "zh-CN": "收录 21 个 Code2Video 创作简报、离线对比页与 23 组基线/技能版程序化视频渲染源码（含 render.sh），覆盖 Blender、GLSL、Three.js 与 C++17。",
      "en": "Reference corpus and offline HTML diff viewer of 21 Code2Video briefs (`PROMPT.md`) and 23 baseline-vs-skill rendering codebases across Blender, ModernGL/GLSL, Three.js, and C++17."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T14:56:45Z",
        "en": "2026-12-23T14:56:45Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体程序化视频生成（Code2Video）提供 21 个项目的创作简报（PROMPT.md）及 23 组 no-skill 与 Nano Skills 渲染源码对照参考。",
        "en": "Provides creative briefs (PROMPT.md) and 23 paired no-skill vs. Nano Skills rendering source comparisons across 21 projects as references for AI coding agents performing procedural Code2Video generation."
      },
      "source_url": "https://github.com/nanolize/code2video-nano/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/nanolize/code2video-nano/commit/701287507fbae9b01802431abd4f904e9cea17bf",
        "occurred_at": "2026-12-18T19:24:57Z",
        "reviewed_at": "2026-12-23T14:56:45Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体提交活动（补充各项目 Nano Skills token 与成本降幅说明），证明近 3 个日历月窗口内有维护活动；不代表运行验证。",
          "en": "A specific GitHub API commit documenting Nano Skills token and cost reductions establishes maintenance activity within the three-calendar-month window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/nanolize/code2video-nano/blob/main/README.md"
      },
      {
        "title": "Version Index (sources.csv)",
        "url": "https://github.com/nanolize/code2video-nano/blob/main/sources.csv"
      },
      {
        "title": "File Inventory (files.csv)",
        "url": "https://github.com/nanolize/code2video-nano/blob/main/files.csv"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "dataset-corpus",
        "web-ui",
        "cli"
      ],
      "capabilities": [
        "procedural-code2video-benchmark-corpus",
        "baseline-vs-skill-source-comparison",
        "blender-glsl-threejs-cpp-render-scripts",
        "offline-html-code-diff-browsing"
      ],
      "inputs": [
        "markdown",
        "source-code"
      ],
      "outputs": [
        "video",
        "source-code"
      ],
      "platforms": [
        "linux",
        "macos",
        "browser"
      ],
      "callable_entrypoint": "render.sh",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "nanolize/code2video-nano",
    "repo_node_id": "R_kgDOWY2c3g",
    "stargazers_count": 26,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T14:56:45Z",
    "source_url": "https://api.github.com/repos/nanolize/code2video-nano"
  }
}
```

</details>
