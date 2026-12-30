# OpenVoice

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 38515 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:44.152510Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:37.226266Z |

## 中文

OpenVoice 是由 MIT 与 MyShell 联合研发的 MIT 开源即时声音克隆（Instant Voice Cloning）与语音合成 Python 库（包含 OpenVoice V1 与 V2），可精准提取并复刻参考音频的音色特征（Tone color），并生成多语言、多口音及多风格语音。

开发者与 AI 智能体在构建多语种配音管线、有声内容制作或个性化对话角色时，可通过 `openvoice` Python 包及仓库附带的三份分步示例 Notebook（`demo_part1.ipynb`、`demo_part2.ipynb`、`demo_part3.ipynb`）控制情绪、口音、节奏、停顿与语调，实现零样本跨语言音色迁移。

### 主要功能

- **精准音色克隆与细粒度风格控制**：将音色特征与语音风格解耦，在复刻参考人声音色的同时灵活调节情绪、口音、语速节奏、停顿与语调。
- **零样本跨语种克隆**：即使参考音频语种或目标生成语种未出现在大规模多说话人训练集中，仍可实现跨语言音色克隆。
- **OpenVoice V2 原生多语种与音质提升**：V2 采用改进训练策略提升音频质量，原生支持英语、西班牙语、法语、中文、日语和韩语六种语言，且 V1 与 V2 均以 MIT 许可免费开放商用与科研用途。

### 环境要求

- `setup.py` 声明要求 `Python >= 3.9`，安装依赖涵盖 `librosa`、`faster-whisper`、`whisper-timestamped`、`pydub`、`wavmark`、`pypinyin`、`jieba`、`langid` 与 `gradio` 等（以及底层深度学习推理框架与模型检查点，详见仓库 `docs/USAGE.md`）。

### 使用限制

- `setup.py` 对多项 Python 依赖锁定了较早的精确版本号（例如 `numpy==1.22.0`、`librosa==0.9.1`、`faster-whisper==0.9.0`、`gradio==3.48.0`），在现代 Python 环境中安装时建议使用独立虚拟环境或容器以避免与其他新包冲突。
- 运行前需按 `docs/USAGE.md` 单独下载对应的 V1 / V2 预训练权重文件。
- 本次为文档复核，未安装或运行上游项目。PR 仅作为窗口内活动证据，不代表变更已合并。许可不作为本次准入条件。

### 开始使用

1. 创建独立的 Python 3.9+ 虚拟环境，克隆 `https://github.com/myshell-ai/OpenVoice` 并按仓库 `docs/USAGE.md` 安装依赖与下载 OpenVoice V1/V2 检查点。
2. 依次参考或运行仓库根目录的 [`demo_part1.ipynb`](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part1.ipynb)（基础风格控制克隆）、[`demo_part2.ipynb`](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part2.ipynb)（跨语种克隆）与 [`demo_part3.ipynb`](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part3.ipynb)（OpenVoice V2 原生多语种克隆）。
3. 在自定义 Python 脚本或智能体配音流程中导入 `openvoice` 模块传入参考人声音频与目标文本生成克隆语音。

### 收录与来源

AI 任务用途已依据官方文档、`setup.py` 与示例 Notebook 核对。Star 为 2026-12-30T04:21:37.226266Z 的 GitHub API 快照（38515），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-13 · PR #506](https://github.com/myshell-ai/OpenVoice/pull/506)（窗口内仓库 PR 活动更新）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/README.md)
- [安装清单 / setup.py](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/setup.py)
- [示例 Notebook / demo_part1.ipynb](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part1.ipynb)
- [项目主页 / Project page](https://research.myshell.ai/open-voice)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/myshell-ai/OpenVoice)

## English

OpenVoice is an MIT-licensed instant voice cloning Python library developed by researchers from MIT, Tsinghua University, and MyShell (covering OpenVoice V1 and V2) that clones reference speaker tone color while enabling flexible style and cross-lingual synthesis.

Developers and AI agents building dubbing pipelines, narrated media, or localized conversational voices can use the `openvoice` package and reference notebooks (`demo_part1.ipynb` through `demo_part3.ipynb`) to control emotion, accent, rhythm, pauses, and intonation across languages.

### Features

- **Tone color cloning with style control**: Clones a reference voice's timbre while permitting granular control over emotion, accent, rhythm, pauses, and intonation.
- **Zero-shot cross-lingual cloning**: Synthesizes cloned voices across source or target languages without requiring massive-speaker training coverage for those language pairs.
- **OpenVoice V2 native multilingual quality**: Delivers improved audio fidelity and native support for English, Spanish, French, Chinese, Japanese, and Korean under the MIT License for both commercial and research use.

### Requirements

- `Python >= 3.9` as declared in `setup.py`, along with pinned audio/NLP dependencies (`librosa`, `faster-whisper`, `whisper-timestamped`, `pydub`, `wavmark`, `pypinyin`, `jieba`, `langid`, `gradio`) and pretrained OpenVoice V1/V2 checkpoints documented in `docs/USAGE.md`.

### Limitations

- `setup.py` pins older exact package versions (such as `numpy==1.22.0`, `librosa==0.9.1`, `faster-whisper==0.9.0`, and `gradio==3.48.0`), so running inside a dedicated virtual environment is recommended to avoid dependency conflicts.
- Model checkpoints are not bundled directly in git and must be downloaded separately following `docs/USAGE.md`.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

### Getting started

1. Set up an isolated Python 3.9+ environment, clone `https://github.com/myshell-ai/OpenVoice`, and follow `docs/USAGE.md` to install dependencies and download V1/V2 checkpoints.
2. Walk through [`demo_part1.ipynb`](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part1.ipynb) (style control), [`demo_part2.ipynb`](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part2.ipynb) (cross-lingual), and [`demo_part3.ipynb`](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part3.ipynb) (OpenVoice V2).
3. Import `openvoice` in Python workflows to extract reference tone color and synthesize styled or multilingual speech.

### Review and sources

The documented AI task use was reviewed against the official README, `setup.py`, and demo notebooks. The Star snapshot at 2026-12-30T04:21:37.226266Z records 38515 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-13 · PR #506](https://github.com/myshell-ai/OpenVoice/pull/506).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/README.md)
- [安装清单 / setup.py](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/setup.py)
- [示例 Notebook / demo_part1.ipynb](https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part1.ipynb)
- [项目主页 / Project page](https://research.myshell.ai/open-voice)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/myshell-ai/OpenVoice)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:44.152510Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openvoice",
    "name": "OpenVoice",
    "repository": "myshell-ai/OpenVoice",
    "repo_node_id": "R_kgDOKzf7EQ",
    "category": "media",
    "summary": {
      "zh-CN": "MIT 与 MyShell 开源的即时音色克隆与跨语种语音合成 Python 库（V1/V2），支持细粒度情绪、口音、节奏控制及英西法中日韩原生多语种生成。",
      "en": "MIT-licensed instant voice cloning Python library (OpenVoice V1 and V2) supporting tone-color cloning, emotion/accent/rhythm control, zero-shot cross-lingual synthesis, and native EN/ES/FR/ZH/JA/KO speech."
    },
    "alternatives": [
      "cosyvoice",
      "f5-tts",
      "gpt-sovits"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:44.152510Z",
        "en": "2026-12-30T04:21:44.152510Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供可编程调用的 openvoice Python 库与分步 Notebook，支持从参考音频提取音色并按指定语种与情绪风格合成配音，适用于智能体多语种配音与语音克隆工作流。",
        "en": "Provides the `openvoice` Python SDK and reference notebooks for extracting reference speaker tone color and synthesizing styled, cross-lingual speech in automated dubbing and agent voice workflows."
      },
      "source_url": "https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/myshell-ai/OpenVoice/pull/506",
        "occurred_at": "2026-12-13T06:39:19Z",
        "reviewed_at": "2026-12-30T04:21:44.152510Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的 PR #506 更新活动，仅用于证明近 3 个日历月复核窗口内仓库存在活动，不代表变更已合并或实机运行验证。",
          "en": "The recorded GitHub PR #506 update establishes repository activity within the three-calendar-month review window; it does not prove a merged change or runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/README.md"
      },
      {
        "title": "安装清单 / setup.py",
        "url": "https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/setup.py"
      },
      {
        "title": "示例 Notebook / demo_part1.ipynb",
        "url": "https://github.com/myshell-ai/OpenVoice/blob/74a1d147b17a8c3092dd5430504bd83ef6c7eb23/demo_part1.ipynb"
      },
      {
        "title": "项目主页 / Project page",
        "url": "https://research.myshell.ai/open-voice"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/myshell-ai/OpenVoice"
      }
    ],
    "ai_profile": {
      "subdomain": "tts-speech-voice",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "instant-tone-color-voice-cloning",
        "granular-emotion-accent-rhythm-control",
        "zero-shot-cross-lingual-tts",
        "multilingual-v2-speech-synthesis"
      ],
      "inputs": [
        "text",
        "audio"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "import openvoice",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "myshell-ai/OpenVoice",
    "repo_node_id": "R_kgDOKzf7EQ",
    "stargazers_count": 38515,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:37.226266Z",
    "source_url": "https://api.github.com/repos/myshell-ai/OpenVoice"
  }
}
```

</details>
