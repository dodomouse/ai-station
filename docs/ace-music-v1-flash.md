# ACE Music V1 Flash

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 8356 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:03.864786Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:58.100035Z |

## 中文

ACE Music V1 Flash 是专为本地实时流式推理训练的 Apache-2.0 开源全曲音乐生成系统，由改造自 Qwen3.5 2B 的循环 Transformer（Looped Transformer）语言模型、扩散 Transformer（DiT）与音频解码器组成，支持在个人电脑上以快于实时播放的速度从文本描述与可选歌词流式生成完整歌曲。

仓库同时提供跨平台 Tauri 桌面工作站（统一支持歌曲、语音与音效模型，以及分轨编辑、Spin 连续创作与音乐视频场景）、`acemusic` Python 执行引擎（含分轨 `stems.py`、MIDI `midi.py`、歌词 `lyrics.py` 与 LoRA `lora.py` 模块）、Rust CLI/核心库（`src/crates/acemusic`）以及面向编码智能体的 `skills/acemusic/SKILL.md` 与 `.claude-plugin` 插件。

### 主要功能

- **单条提示词生成最长 10 分钟完整立体声歌曲**：可根据风格描述与可选歌词生成最高 48 kHz 立体声完整曲目，支持 30 种语言人声演唱或纯器乐编曲，并在生成过程中边写边听。
- **多后端本地高速流式推理**：支持 Apple Silicon（`mlx` 后端）、PyTorch / vLLM 与 C++（`audiocpp`）推理后端，模型权重托管于 Hugging Face 与 ModelScope。
- **一体化创作编辑与智能体技能接入**：桌面端与 Python/Rust 模块覆盖音轨分离（Stems）、人声音符与歌词查看、MIDI 导出、LoRA 微调，并内置 `skills/acemusic/SKILL.md` 供 AI 智能体直接编排本地配乐与歌曲生成任务。

### 环境要求

- Python 模型执行器在 `pyproject.toml` 中要求 `Python >= 3.12`（依赖 `numpy>=2.3`、`scipy>=1.18`、`soundfile>=0.13`、`transformers>=5.20`、`safetensors>=0.8`、`py3langid>=0.3,<0.4` 等）。
- `mlx` 可选后端仅限 Apple Silicon（`darwin` + `arm64`）；从源码编译命令行或 Tauri 桌面端还需 Rust/Cargo 工具链，并下载对应的开源模型权重。

### 使用限制

- `pyproject.toml` 明确说明当前版本下界（如 `Python >= 3.12`、`transformers >= 5.20`、`numpy >= 2.3`）均按发版验证版本设定，更早版本未经测试；此外 `mlx` 后端对底层采样解码轮次做了精确函数替换并严格锁定版本，`py3langid` 也须保持 `< 0.4`。
- 流式首包延迟与实时率取决于本机 GPU / Apple Silicon 硬件算力与显存/统一内存容量。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 阅读 [官方文档站点](https://ace-music.github.io/ACE-Music-V1-Flash/) 或 [GitHub Releases](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases) 安装桌面应用或配置 Python 3.12+ / Rust 本地环境，并从 Hugging Face 或 ModelScope 拉取 `ACE-Music-V1-Flash` 权重。
2. 在桌面工作室或通过 `acemusic` CLI / Python 引擎输入曲风描述与歌词，流式试听生成的 48 kHz 歌曲并进行分轨（Stems）或 MIDI 处理。
3. 在编码智能体工作流中加载仓库内的 [`skills/acemusic/SKILL.md`](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/skills/acemusic/SKILL.md)（或 `.claude-plugin`），自动化生成视频配乐或完整人声歌曲。

### 收录与来源

AI 任务用途已依据官方文档、`pyproject.toml`、`Cargo.toml` 与智能体技能文件核对。Star 为 2026-12-30T04:20:58.100035Z 的 GitHub API 快照（8356），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-30 · commit](https://github.com/ACE-Music/ACE-Music-V1-Flash/commit/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce)（`Merge pull request #363 from ACE-Music/claude/vietnamese-ui`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/README.md)
- [Python 构建清单 / pyproject.toml](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/pyproject.toml)
- [智能体技能 / Agent Skill (`skills/acemusic/SKILL.md`)](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/skills/acemusic/SKILL.md)
- [Rust CLI 源码 / Rust crate (`src/crates/acemusic/src/main.rs`)](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/src/crates/acemusic/src/main.rs)
- [官方文档 / Official documentation](https://ace-music.github.io/ACE-Music-V1-Flash/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/ACE-Music/ACE-Music-V1-Flash)

## English

ACE Music V1 Flash is an Apache-2.0-licensed local-first full-song generation system combining a looped 2B language model (modified from Qwen3.5 2B), a diffusion transformer (DiT), and an audio decoder across MLX, PyTorch/vLLM, and C++ backends to stream complete songs faster than real-time playback.

The repository ships a Tauri desktop studio (unifying song, speech, and sound-effect models with stem tracks, vocal note/word inspection, and music-video scenes), the `acemusic` Python package (`engine.py`, `stems.py`, `midi.py`, `lyrics.py`, `lora.py`), a Rust CLI crate (`src/crates/acemusic`), and an in-repo Agent Skill (`skills/acemusic/SKILL.md`) plus `.claude-plugin`.

### Features

- **Streaming full-song synthesis**: Generates up to 10-minute 48 kHz stereo songs—instrumental or sung across 30 languages—from a text description and optional lyrics while streaming audio as it is generated.
- **Multi-backend local inference**: Supports Apple Silicon (`mlx`), PyTorch/vLLM, and C++ (`audiocpp`) execution with open weights published on Hugging Face and ModelScope.
- **Studio tooling and coding-agent skill**: Includes stem separation, MIDI and lyrics handling, LoRA utilities, a Tauri desktop workspace, a Rust CLI, and `skills/acemusic/SKILL.md` for AI agent automation.

### Requirements

- The Python executor (`pyproject.toml`) requires `Python >= 3.12` with `numpy>=2.3`, `scipy>=1.18`, `soundfile>=0.13`, `transformers>=5.20`, `safetensors>=0.8`, and `py3langid>=0.3,<0.4`.
- The `[mlx]` extra targets Apple Silicon (`darwin` `arm64`) only; building the Rust CLI or Tauri desktop app from source requires a Rust/Cargo toolchain plus downloaded model weights.

### Limitations

- `pyproject.toml` enforces strict modern version floors (`Python >= 3.12`, `transformers >= 5.20`, `py3langid < 0.4`) and exact internal hooks for `mlx` decoding; older Python/dependency versions are untested upstream.
- Time-to-first-audio and streaming throughput depend on local GPU or Apple Silicon hardware capacity.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Follow the [documentation guide](https://ace-music.github.io/ACE-Music-V1-Flash/) or [GitHub Releases](https://github.com/ACE-Music/ACE-Music-V1-Flash/releases) to install the desktop studio or set up the Python 3.12+ / Rust runtime with weights from Hugging Face or ModelScope.
2. Provide a musical prompt and optional lyrics in the studio UI, CLI, or `acemusic` Python package to stream 48 kHz songs and inspect separated stems or MIDI.
3. Install [`skills/acemusic/SKILL.md`](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/skills/acemusic/SKILL.md) (or `.claude-plugin`) in your coding agent to automate local song and soundtrack generation.

### Review and sources

The documented AI task use was reviewed against the official README, `pyproject.toml`, `Cargo.toml`, and `skills/acemusic/SKILL.md`. The Star snapshot at 2026-12-30T04:20:58.100035Z records 8356 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-30 · commit](https://github.com/ACE-Music/ACE-Music-V1-Flash/commit/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce) (`Merge pull request #363 from ACE-Music/claude/vietnamese-ui`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/README.md)
- [Python 构建清单 / pyproject.toml](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/pyproject.toml)
- [智能体技能 / Agent Skill (`skills/acemusic/SKILL.md`)](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/skills/acemusic/SKILL.md)
- [Rust CLI 源码 / Rust crate (`src/crates/acemusic/src/main.rs`)](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/src/crates/acemusic/src/main.rs)
- [官方文档 / Official documentation](https://ace-music.github.io/ACE-Music-V1-Flash/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/ACE-Music/ACE-Music-V1-Flash)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:03.864786Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ace-music-v1-flash",
    "name": "ACE Music V1 Flash",
    "repository": "ACE-Music/ACE-Music-V1-Flash",
    "repo_node_id": "R_kgDOWPDXgw",
    "category": "media",
    "summary": {
      "zh-CN": "基于循环 2B 语言模型与 DiT 的开源本地流式全曲音乐生成系统，支持 30 语种人声或器乐 48 kHz 歌曲合成，跨 MLX/PyTorch/vLLM/C++ 并提供桌面端、CLI、Python 库与 Agent Skill。",
      "en": "Apache-2.0 local streaming full-song generator built on a looped 2B LM and DiT across MLX, PyTorch/vLLM, and C++, producing up to 10-minute 48 kHz songs in 30 languages with a desktop app, CLI, Python SDK, and Agent Skill."
    },
    "alternatives": [
      "yue",
      "audiocraft"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:03.864786Z",
        "en": "2026-12-30T04:21:03.864786Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供可在本地流式生成多语种人声与器乐完整歌曲的 acemusic Python/Rust 引擎、桌面工作台及 skills/acemusic/SKILL.md，便于 AI 智能体自动化制作配乐与歌曲并处理分轨和 MIDI。",
        "en": "Provides local streaming text-to-song synthesis via a desktop studio, Rust CLI, `acemusic` Python modules (stems, MIDI, lyrics, LoRA), and an installable `skills/acemusic/SKILL.md` coding-agent skill."
      },
      "source_url": "https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ACE-Music/ACE-Music-V1-Flash/commit/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce",
        "occurred_at": "2026-12-30T01:29:36Z",
        "reviewed_at": "2026-12-30T04:21:03.864786Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的合并提交（Merge pull request #363），证明近 3 个日历月复核窗口内有活跃开发维护，不代表实机运行验证。",
          "en": "The recorded GitHub merge commit (Merge pull request #363) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/README.md"
      },
      {
        "title": "Python 构建清单 / pyproject.toml",
        "url": "https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/pyproject.toml"
      },
      {
        "title": "智能体技能 / Agent Skill (skills/acemusic/SKILL.md)",
        "url": "https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/skills/acemusic/SKILL.md"
      },
      {
        "title": "Rust CLI 源码 / Rust crate (src/crates/acemusic/src/main.rs)",
        "url": "https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/bbf91c1036c7a5bbc79e3948947ac7ef8ee558ce/src/crates/acemusic/src/main.rs"
      },
      {
        "title": "官方文档 / Official documentation",
        "url": "https://ace-music.github.io/ACE-Music-V1-Flash/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/ACE-Music/ACE-Music-V1-Flash"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "desktop-app",
        "python-sdk",
        "rust-crate",
        "agent-skill"
      ],
      "capabilities": [
        "local-streaming-full-song-generation",
        "multilingual-vocal-and-instrumental-synthesis",
        "looped-transformer-dit-music-inference",
        "stem-separation-midi-and-lora-tooling",
        "coding-agent-music-generation-skill"
      ],
      "inputs": [
        "natural-language-prompt",
        "text",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows",
        "apple-silicon",
        "cuda-gpu"
      ],
      "callable_entrypoint": "import acemusic",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "ACE-Music/ACE-Music-V1-Flash",
    "repo_node_id": "R_kgDOWPDXgw",
    "stargazers_count": 8356,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:58.100035Z",
    "source_url": "https://api.github.com/repos/ACE-Music/ACE-Music-V1-Flash"
  }
}
```

</details>
