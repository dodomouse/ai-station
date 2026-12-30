# MMAudio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[hkchengrex/MMAudio](https://github.com/hkchengrex/MMAudio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2519 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

视频制作脚本可调用 `demo.py` 为无声片段生成环境声和动作音效，也可省略 `--video` 仅根据文字合成音频。

### 主要功能

可设置时长和负面提示词。若要在剪辑软件中单独混音，用 `--skip_video_composite` 跳过视频合成。

### 环境要求

上游仅在 Ubuntu 测试。需要 Python 3.9 及以上、PyTorch 2.5.1 及以上和匹配的 torchvision、torchaudio。上游报告半精度推理约占 6 GB 显存。

### 使用限制

训练片段为 8 秒，时长相差较大时质量可能下降。输出有时会混入含混的人声或背景音乐。

### 开始使用

安装 PyTorch 后，在源码目录运行 `pip install -e .`，再执行 `python demo.py --duration=8 --video=rain.mp4 --prompt "rain on glass"`。首次运行会下载权重，在 `output` 目录查看 FLAC 和 MP4 文件。

### 收录与来源

[2026-12-20 · Issue #104](https://github.com/hkchengrex/MMAudio/issues/104) · 用户询问无声镜头音效评测应选用的模型权重。 [GitHub API](https://api.github.com/repos/hkchengrex/MMAudio) 在 2026-12-29T07:19:41Z 记录了 2519 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/README.md) · [Demo CLI](https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/demo.py)

## English

A video pipeline can call `demo.py` to add ambience and action sounds to silent clips or omit `--video` for text-only audio generation.

### Features

Set the duration and a negative prompt. Use `--skip_video_composite` to keep the audio separate for mixing in an editor.

### Requirements

Upstream tested on Ubuntu only. Use Python 3.9+, PyTorch 2.5.1+ and matching torchvision and torchaudio packages. The authors report about 6 GB of GPU memory for 16-bit inference.

### Limitations

Quality may drop when the duration differs substantially from the eight-second training clips. Unintelligible voices or unwanted background music can appear.

### Getting started

After installing PyTorch, run `pip install -e .` in the source directory, then `python demo.py --duration=8 --video=rain.mp4 --prompt "rain on glass"`. The first run downloads the weights. Check `output` for FLAC and MP4 files.

### Review and sources

[2026-12-20 · Issue #104](https://github.com/hkchengrex/MMAudio/issues/104) · A user asked which checkpoint to use for a listening test on silent film clips. The [GitHub API](https://api.github.com/repos/hkchengrex/MMAudio) snapshot at 2026-12-29T07:19:41Z recorded 2519 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/README.md) · [Demo CLI](https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/demo.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T07:23:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mmaudio",
    "name": "MMAudio",
    "repository": "hkchengrex/MMAudio",
    "repo_node_id": "R_kgDONaLDzA",
    "category": "media",
    "summary": {
      "zh-CN": "基于 PyTorch 的视频音效合成工具（demo.py），可根据无声视频画面与文字提示生成同步环境声和动作音效，输出独立 FLAC 与带音轨 MP4。",
      "en": "PyTorch CLI and inference toolkit (demo.py) synthesizing synchronized Foley and ambient sound effects from silent video clips and text prompts into FLAC and MP4."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T07:23:28Z",
        "en": "2026-12-29T07:23:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "视频制作脚本可调用 `demo.py` 为无声片段生成环境声和动作音效，也可省略 `--video` 仅根据文字合成音频。",
        "en": "A video pipeline can call `demo.py` to add ambience and action sounds to silent clips or omit `--video` for text-only audio generation."
      },
      "source_url": "https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/demo.py"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/hkchengrex/MMAudio/issues/104",
        "occurred_at": "2026-12-20T12:48:36Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "用户询问无声镜头音效评测应选用的模型权重。",
          "en": "A user asked which checkpoint to use for a listening test on silent film clips."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/README.md"
      },
      {
        "title": "Demo CLI",
        "url": "https://github.com/hkchengrex/MMAudio/blob/974010a026c731054592d8f777218bd9d85a6c24/demo.py"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "video-to-audio-foley-synthesis",
        "text-to-sound-effect-generation",
        "synchronized-mp4-audio-compositing",
        "standalone-flac-track-export"
      ],
      "inputs": [
        "video",
        "natural-language-prompt"
      ],
      "outputs": [
        "audio",
        "video"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python demo.py --duration=8 --video=rain.mp4 --prompt \"rain on glass\"",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "hkchengrex/MMAudio",
    "repo_node_id": "R_kgDONaLDzA",
    "stargazers_count": 2519,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:41Z",
    "source_url": "https://api.github.com/repos/hkchengrex/MMAudio"
  }
}
```

</details>
