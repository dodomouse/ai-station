# Rhubarb Lip Sync

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[DanielSWolf/rhubarb-lip-sync](https://github.com/DanielSWolf/rhubarb-lip-sync)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2977 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:11.278313Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:06.316579Z |

## 中文

Rhubarb Lip Sync 是根据语音录音自动生成 2D 角色口型同步（lip-sync）时间轴数据的开源 C++ 命令行工具，适用于电子游戏、2D 卡通动画以及 AI 配音角色视频流水线。

工具离线分析音频文件中的语音内容，按经典 Hanna-Barbera 6 种基础口型（`A`–`F`）及最多 3 种可选扩展口型（`G`、`H`、`X`，共 6 至 9 种口型）自动生成口型切换序列，可输出结构化 **JSON**、**TSV**、**XML** 或 Moho / OpenToonz `.dat` 文件，供编码智能体或动画引擎驱动角色说话画面。

### 主要功能

- 语音转 2D 口型时间轴 CLI：通过 `rhubarb` 命令行分析已有录音并导出 JSON、TSV、XML 或 `.dat`（支持 `--datFrameRate` 设置帧率、`--datUsePrestonBlair` 切换口型命名）格式的时间戳口型数据。
- 标准化 6–9 口型映射：采用行业通用的 `A`–`F` 六种基础音素口型及可选 `G`/`H`/`X` 扩展口型，降低角色立绘口型素材绘制成本。
- 主流动画与剪辑软件集成：仓库 `extras/` 自带 Adobe After Effects、Esoteric Software Spine 与 Magix Vegas Pro 集成脚本/工具，并原生兼容 Moho、OpenToonz 与 Visionaire Studio。

### 环境要求

- 可直接使用 GitHub Releases 提供的桌面端预编译发行包（macOS、Windows、Linux）。
- 从源码编译需要 C++ 编译器与 **CMake >= 3.24**（见根目录 `CMakeLists.txt`，附带 `package-osx.sh` 与 `package-win.bat` 打包脚本）。

### 使用限制

- 仅生成 2D 离散口型切换时间轴数据（viseme cues），不直接对真人照片或 3D 面部网格进行像素级嘴部图像合成，需搭配预先绘制的角色口型精灵图或动画工程使用。
- 仓库附带 `LICENSE.md`（GitHub API SPDX 识别为 `NOASSERTION`），分发或集成前请核对上游 `LICENSE.md` 具体条款；许可不决定本目录收录资格。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 从官方 [Releases](https://github.com/DanielSWolf/rhubarb-lip-sync/releases) 下载对应平台的 `rhubarb` 可执行程序（或使用 CMake >= 3.24 从源码构建）。
2. 为 2D 角色准备至少 `A`–`F` 六张基础口型图（可按需补充 `G`、`H`、`X`）。
3. 运行 `rhubarb` CLI 处理配音音频文件，导出 JSON、TSV、XML 或 `.dat` 口型时间轴文件，并在游戏/程序化视频引擎或 After Effects / Spine / OpenToonz 中绑定角色嘴部状态。

### 收录与来源

AI 时代任务可用性已依据官方 `README.adoc`、`CMakeLists.txt` 与插件目录核对。Star 为 2026-12-30T04:21:06.316579Z 的 GitHub API 快照（2977），满足总 Star ≥ 1,000 条件。

近期活动：[2026-11-26 · issue #174](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/174)（窗口内 issue 活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已解决。许可不作为本次准入条件。

- [官方 README / Official README.adoc](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/README.adoc)
- [CMake 构建清单 / CMakeLists.txt](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/CMakeLists.txt)
- [macOS 打包脚本 / package-osx.sh](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/package-osx.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/DanielSWolf/rhubarb-lip-sync)

## English

Rhubarb Lip Sync is an open-source C++ command-line tool that automatically generates 2D mouth-animation lip-sync timelines from voice recordings for computer games, animated cartoons, and programmatic character-video pipelines.

It analyzes spoken audio offline and maps speech onto six standard Hanna-Barbera basic mouth shapes (`A`–`F`) plus up to three optional extended shapes (`G`, `H`, `X`), exporting structured **JSON**, **TSV**, **XML**, or Moho/OpenToonz `.dat` cue files that AI animation scripts and game engines can consume directly.

### Features

- Offline voice-to-viseme CLI: analyzes dialog audio via the `rhubarb` executable and outputs timestamped mouth cues in JSON, TSV, XML, or `.dat` switch formats (including `--datFrameRate` and `--datUsePrestonBlair` options).
- Standardized 6-to-9 mouth-shape vocabulary: uses six mandatory basic mouth positions (`A`–`F`) and three optional extended positions (`G`, `H`, `X`) widely used in 2D character animation.
- Built-in animation tool integrations: ships plugins and companion tools under `extras/` for Adobe After Effects, Esoteric Software Spine, and Magix Vegas Pro, alongside native support for Moho, OpenToonz, and Visionaire Studio.

### Requirements

- Prebuilt release archives are published for Windows, macOS, and Linux on GitHub Releases.
- Building from source requires a C++ toolchain and **CMake >= 3.24** (`CMakeLists.txt`, with `package-osx.sh` and `package-win.bat` packaging scripts).

### Limitations

- Produces discrete 2D viseme timing cues rather than generative pixel-level talking-head video; characters still require drawn mouth-shape sprites (`A`–`F` minimum).
- Check `LICENSE.md` in the repository before redistribution (reported as `NOASSERTION` by GitHub SPDX detection); licensing does not determine catalog admission.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Download a release build from [GitHub Releases](https://github.com/DanielSWolf/rhubarb-lip-sync/releases) or compile `rhubarb` from source with CMake >= 3.24.
2. Prepare character mouth sprites for the six basic shapes `A`–`F` (and optionally `G`, `H`, `X`).
3. Run `rhubarb` on your voiceover recording to emit JSON, TSV, XML, or `.dat` lip-sync cues and drive your 2D character rig in code, Spine, After Effects, Moho, or OpenToonz.

### Review and sources

The documented AI-era task usability was reviewed against `README.adoc`, `CMakeLists.txt`, and the repository layout. The Star snapshot at 2026-12-30T04:21:06.316579Z is 2977, meeting the total-Star threshold of 1,000.

Recent activity: [2026-11-26 · issue #174](https://github.com/DanielSWolf/rhubarb-lip-sync/issues/174).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README.adoc](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/README.adoc)
- [CMake 构建清单 / CMakeLists.txt](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/CMakeLists.txt)
- [macOS 打包脚本 / package-osx.sh](https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/package-osx.sh)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/DanielSWolf/rhubarb-lip-sync)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:11.278313Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rhubarb-lip-sync",
    "name": "Rhubarb Lip Sync",
    "repository": "DanielSWolf/rhubarb-lip-sync",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NDU1ODE4MA==",
    "category": "media",
    "summary": {
      "zh-CN": "从语音录音离线自动生成 2D 角色口型同步时间轴的开源 C++ 命令行工具，支持 6–9 种标准音素口型映射，可导出 JSON、TSV、XML 与 Moho/OpenToonz .dat 文件并集成 After Effects 与 Spine。",
      "en": "Command-line C++ tool that analyzes voice recordings offline to generate 2D character lip-sync timelines across 6-9 standard mouth shapes in JSON, TSV, XML, and Moho/OpenToonz .dat formats, with integrations for After Effects, Spine, and Vegas Pro."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:11.278313Z",
        "en": "2026-12-30T04:21:11.278313Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 AI 语音合成与程序化 2D 动画/游戏制作链路中，可通过 rhubarb CLI 将 TTS 或真人配音自动转换为机器可读的 JSON/TSV/XML 口型时间戳序列。",
        "en": "Enables AI voiceover and programmatic 2D animation/game workflows to convert TTS or recorded speech audio into machine-readable JSON, TSV, XML, or .dat mouth-shape cue timelines via CLI."
      },
      "source_url": "https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/README.adoc"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/DanielSWolf/rhubarb-lip-sync/issues/174",
        "occurred_at": "2026-11-26T10:48:11Z",
        "reviewed_at": "2026-12-30T04:21:11.278313Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #174 在复核窗口内有活动更新，仅用于证明近三个日历月内仓库活跃，不代表问题已解决或实机运行验证。",
          "en": "Activity on issue #174 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that an issue was resolved."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README.adoc",
        "url": "https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/README.adoc"
      },
      {
        "title": "CMake 构建清单 / CMakeLists.txt",
        "url": "https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/CMakeLists.txt"
      },
      {
        "title": "macOS 打包脚本 / package-osx.sh",
        "url": "https://github.com/DanielSWolf/rhubarb-lip-sync/blob/9b9573cd21b253c9ba58739bbd1aa0b50b991bff/package-osx.sh"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/DanielSWolf/rhubarb-lip-sync"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "audio-to-2d-viseme-lip-sync-generation",
        "json-tsv-xml-and-moho-dat-mouth-cue-export",
        "six-to-nine-mouth-shape-phoneme-mapping",
        "spine-after-effects-and-opentoonz-integration"
      ],
      "inputs": [
        "audio"
      ],
      "outputs": [
        "json-yaml",
        "text"
      ],
      "platforms": [
        "cross-platform",
        "windows",
        "macos",
        "linux"
      ],
      "callable_entrypoint": "rhubarb",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "DanielSWolf/rhubarb-lip-sync",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NDU1ODE4MA==",
    "stargazers_count": 2977,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:06.316579Z",
    "source_url": "https://api.github.com/repos/DanielSWolf/rhubarb-lip-sync"
  }
}
```

</details>
