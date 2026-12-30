# Audacity

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[audacity/audacity](https://github.com/audacity/audacity)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 19506 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:11.278274Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:06.316579Z |

## 中文

Audacity 是跨 Windows、macOS 与 GNU/Linux 等操作系统的经典开源多轨数字音频编辑器与录音软件（GPLv3 许可），广泛用于人声录制、播客剪辑、波形审查、音频效果处理及 AI 语音/音乐生成产物的离线后期混音与母带整理。

当前上游仓库主干（`master`）正推进基于 Muse Framework 与 C++20 的 **Audacity 4** 全新界面与架构重构（已有 `Audacity-4.0.x` / `4.1.0-beta` 系列发布），同时保留 `audacity3` 分支用于 Audacity 3.x 系列维护。

### 主要功能

- **跨平台多轨音频录制与编辑**：提供桌面可视化多轨波形编辑、剪裁拼接、录音与工程管理能力，适用于对 TTS 配音、声音克隆样本及 AI 生成分轨（Stems）进行人工精修与对齐。
- **内置效果器与 VST3 插件生态**：包含音频效果处理框架（如 `au3/src/DoEffect.h`）及 VST3 相关插件宿主支持。
- **新一代 Audacity 4 模块化架构**：主分支结合 `muse` 子模块与既有 `au3/` 核心代码推进全新跨平台 UI 与单元测试覆盖体系。

### 环境要求

- 终端用户可直接从官方网站（`audacityteam.org`）或 GitHub Releases 下载 Windows、macOS 或 Linux 桌面安装包运行。
- 从源码编译 `master`（Audacity 4）时，`CMakeLists.txt` 要求 `CMake >= 3.24`、支持 `C++20` 的 C/C++ 编译器及完整初始化的 Git 子模块（`muse`、`muse_deps`），具体步骤见仓库 `BUILDING.md`。

### 使用限制

- 上游 README 明确提醒：`master` 分支正在进行 Audacity 4 的大规模结构重构，对初次参与的新贡献者不够友好；针对 Audacity 3.x 提交补丁需基于 `audacity3` 分支（参考 `release-3.7.0` 的构建说明）。
- 软件主体采用 GPLv3 许可（大部分代码文件为 GPLv2-or-later，`au3/lib-src` 第三方库与 VST3 相关代码有单独条款，文档默认采用 CC-BY 3.0；仓库同时提供 `AI_POLICY.md`）。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 普通音频录制与后期编辑可直接访问 [Audacity 官方网站](https://www.audacityteam.org) 或 [GitHub Releases](https://github.com/audacity/audacity/releases) 获取对应系统的二进制版本，并参阅 [入门手册](https://www.audacityteam.org/manual/getting-started/)。
2. 如需从源码构建 Audacity 4，克隆仓库并拉取子模块，阅读根目录 `BUILDING.md` 配置 CMake 3.24+ 与 C++20 编译工具链。
3. 在 AI 音视频工作流中，可将 TTS、语音分离或 AI 配乐导出的 WAV/MP3 多轨音频导入 Audacity 进行波形检查、降噪裁剪与混音导出。

### 收录与来源

AI 任务用途已依据官方文档与构建清单核对。Star 为 2026-12-30T04:21:06.316579Z 的 GitHub API 快照（19506），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/audacity/audacity/commit/997a7061bd6dfc947125a8637b5a9fdbae9cd2da)（`Don't ask to save when closing a new project that hasn't been changed…`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/README.md)
- [CMake 构建清单 / CMakeLists.txt](https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/CMakeLists.txt)
- [主程序入口 / Main source (`src/app/main.cpp`)](https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/src/app/main.cpp)
- [入门手册 / Getting started manual](https://www.audacityteam.org/manual/getting-started/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/audacity/audacity)

## English

Audacity is a cross-platform, GPLv3-licensed open-source multi-track digital audio editor and recorder for Windows, macOS, and GNU/Linux, widely used for recording reference voice samples, inspecting waveforms, applying effects, and mixing/mastering audio stems in creator and AI media workflows.

The upstream `master` branch actively develops **Audacity 4** on a C++20 and Muse Framework architecture (with `Audacity-4.0.x` and `4.1.0-beta` releases), while maintaining the `audacity3` branch for 3.x patches.

### Features

- **Multi-track desktop recording and editing**: Provides offline multi-track audio recording, waveform editing, trimming, and mixing across Windows, macOS, and Linux.
- **Effects pipeline and VST3 support**: Includes built-in effect execution (`au3/src/DoEffect.h`) and VST3-related plugin integration.
- **Audacity 4 C++20 / Muse Framework architecture**: Combines the `muse` framework submodule with core `au3/` audio processing modules under CMake.

### Requirements

- End users can install prebuilt desktop releases for Windows, macOS, or GNU/Linux from `audacityteam.org` or GitHub Releases.
- Building Audacity 4 from `master` requires `CMake >= 3.24`, a `C++20`-capable compiler, and initialized Git submodules (`muse`, `muse_deps`) as detailed in `BUILDING.md`.

### Limitations

- Upstream warns that `master` is undergoing major structural refactoring for Audacity 4; contributors targeting Audacity 3.x must branch from `audacity3` and follow its 3.x `BUILDING.md`.
- Audacity is primarily an interactive GUI desktop editor rather than a headless CLI audio processor, and is licensed under GPLv3 (with distinct terms in `LICENSE.txt` for `/au3/lib-src`, VST3 code, and CC-BY 3.0 documentation, plus an upstream `AI_POLICY.md`).
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Download the desktop installer for your platform from [audacityteam.org](https://www.audacityteam.org) or [GitHub Releases](https://github.com/audacity/audacity/releases) and consult the [getting-started manual](https://www.audacityteam.org/manual/getting-started/).
2. To build Audacity 4 from source, clone the repository with submodules and follow `BUILDING.md` using CMake 3.24+ and a C++20 compiler.
3. Import recorded voice prompts, cloned TTS outputs, or separated music stems for multi-track alignment, effects processing, and final export.

### Review and sources

The documented AI task use was reviewed against the official README and `CMakeLists.txt`. The Star snapshot at 2026-12-30T04:21:06.316579Z records 19506 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/audacity/audacity/commit/997a7061bd6dfc947125a8637b5a9fdbae9cd2da) (`Don't ask to save when closing a new project that hasn't been changed…`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/README.md)
- [CMake 构建清单 / CMakeLists.txt](https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/CMakeLists.txt)
- [主程序入口 / Main source (`src/app/main.cpp`)](https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/src/app/main.cpp)
- [入门手册 / Getting started manual](https://www.audacityteam.org/manual/getting-started/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/audacity/audacity)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:11.278274Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "audacity",
    "name": "Audacity",
    "repository": "audacity/audacity",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjkyMTczNg==",
    "category": "media",
    "summary": {
      "zh-CN": "跨 Windows、macOS 与 Linux 的 GPLv3 开源多轨桌面数字音频编辑器与录音工具，支持波形精修、内置效果器与 VST3 插件后期混音。",
      "en": "GPLv3 cross-platform desktop multi-track digital audio editor and recorder for Windows, macOS, and Linux supporting waveform editing, audio effects, VST3 plugins, and offline voice/stem post-production."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:11.278274Z",
        "en": "2026-12-30T04:21:11.278274Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 AI 语音克隆样本采集、TTS 旁白剪辑及 AI 音乐分轨混音工作流中提供免费离线的跨平台多轨波形审查、录音与音频后期处理能力。",
        "en": "Serves AI voice-cloning, TTS narration, and stem-separation workflows as an offline cross-platform desktop DAW/editor for recording clean reference audio, inspecting waveforms, and mastering multi-track outputs."
      },
      "source_url": "https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/audacity/audacity/commit/997a7061bd6dfc947125a8637b5a9fdbae9cd2da",
        "occurred_at": "2026-12-29T15:04:03Z",
        "reviewed_at": "2026-12-30T04:21:11.278274Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的仓库代码提交，证明近 3 个日历月复核窗口内有活跃开发维护，不代表实机运行验证。",
          "en": "The recorded GitHub commit establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/README.md"
      },
      {
        "title": "CMake 构建清单 / CMakeLists.txt",
        "url": "https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/CMakeLists.txt"
      },
      {
        "title": "主程序入口 / Main source (src/app/main.cpp)",
        "url": "https://github.com/audacity/audacity/blob/997a7061bd6dfc947125a8637b5a9fdbae9cd2da/src/app/main.cpp"
      },
      {
        "title": "入门手册 / Getting started manual",
        "url": "https://www.audacityteam.org/manual/getting-started/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/audacity/audacity"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "multitrack-digital-audio-editing",
        "cross-platform-audio-recording",
        "audio-effects-and-vst3-processing"
      ],
      "inputs": [
        "audio"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "audacity/audacity",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjkyMTczNg==",
    "stargazers_count": 19506,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:06.316579Z",
    "source_url": "https://api.github.com/repos/audacity/audacity"
  }
}
```

</details>
