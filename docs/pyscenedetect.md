# PySceneDetect

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5942 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:11.278284Z |

## 中文

通过 Python API 检测视频切镜并返回各段起止时间码，或用 scenedetect 命令行按镜头切分视频、保存代表帧。

硬切可从 `ContentDetector` 开始。遇到快速运镜时可以试用两遍分析的 `AdaptiveDetector`，淡入淡出则可选 `ThresholdDetector`。

### 开始使用

运行 `pip install scenedetect --upgrade` 后，用 `scenedetect -i video.mp4 save-images` 抽取各镜头的图片。要输出视频片段，改用 `scenedetect -i video.mp4 split-video`。只需时间范围时，在 Python 中执行 `from scenedetect import detect, ContentDetector`，再调用 `detect("video.mp4", ContentDetector())`。

[使用说明](https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/README.md) · [固定版本的 scenedetect/__init__.py](https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/scenedetect/__init__.py) · [依赖清单](https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/pyproject.toml)

### 环境与限制

源码包要求 Python 3.10 或更高版本。导出分段视频还需 FFmpeg 或 mkvmerge，官方 Docker 镜像已包含这两项依赖。

### 收录依据

视频分析智能体可按时间码索引镜头，把每段抽取的图片送给视觉模型生成描述。

[GitHub 快照来源](https://api.github.com/repos/Breakthrough/PySceneDetect)记录了 5,942 星，达到 1,000 星门槛。[2026-12-29 提交](https://github.com/Breakthrough/PySceneDetect/commit/2090c669bf0c076def64ef2c970bc22692638b8e)为 `split-video --expand` 可能遗漏视频末尾的情况增加了警告。

本次为文档复核，未安装或运行上游项目。

## English

Detect cuts in a video and return start and end timecodes through the Python API, or use the scenedetect CLI to split footage into shots and save sample frames.

Start with `ContentDetector` for hard cuts. Try the two-pass `AdaptiveDetector` for fast camera movement or `ThresholdDetector` for fades.

### Getting started

Run `pip install scenedetect --upgrade`, then `scenedetect -i video.mp4 save-images` to sample frames from each shot. Use `scenedetect -i video.mp4 split-video` to write clips. For time ranges alone, run `from scenedetect import detect, ContentDetector` in Python and call `detect("video.mp4", ContentDetector())`.

[README](https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/README.md) · [Pinned scenedetect/__init__.py](https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/scenedetect/__init__.py) · [Dependencies](https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/pyproject.toml)

### Requirements and limits

The package requires Python 3.10 or later. Exporting video segments also requires FFmpeg or mkvmerge. The official Docker image includes both.

### Review and sources

A video analysis agent can index shots by timecode and pass sampled frames to a vision model for captioning.

The [GitHub snapshot](https://api.github.com/repos/Breakthrough/PySceneDetect) recorded 5,942 stars, meeting the 1,000-star threshold. [Commit on 2026-12-29](https://github.com/Breakthrough/PySceneDetect/commit/2090c669bf0c076def64ef2c970bc22692638b8e) — The CLI now warns when `split-video --expand` could miss the end of a video.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:11.278284Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pyscenedetect",
    "name": "PySceneDetect",
    "repository": "Breakthrough/PySceneDetect",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDQ3MDQ0OQ==",
    "category": "media",
    "summary": {
      "zh-CN": "通过 Python API 检测视频切镜并返回各段起止时间码，或用 scenedetect 命令行按镜头切分视频、保存代表帧。",
      "en": "Detect cuts in a video and return start and end timecodes through the Python API, or use the scenedetect CLI to split footage into shots and save sample frames."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:11.278284Z",
        "en": "2026-12-30T04:21:11.278284Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "视频分析智能体可按时间码索引镜头，把每段抽取的图片送给视觉模型生成描述。",
        "en": "A video analysis agent can index shots by timecode and pass sampled frames to a vision model for captioning."
      },
      "source_url": "https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-29T04:29:59Z",
        "url": "https://github.com/Breakthrough/PySceneDetect/commit/2090c669bf0c076def64ef2c970bc22692638b8e",
        "reviewed_at": "2026-12-30T04:21:11.278284Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "为 `split-video --expand` 可能遗漏视频末尾的情况增加了警告。",
          "en": "The CLI now warns when `split-video --expand` could miss the end of a video."
        }
      }
    ],
    "sources": [
      {
        "title": "scenedetect/__init__.py",
        "url": "https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/scenedetect/__init__.py"
      },
      {
        "title": "README.md",
        "url": "https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/Breakthrough/PySceneDetect/blob/2090c669bf0c076def64ef2c970bc22692638b8e/pyproject.toml"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/Breakthrough/PySceneDetect"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "video",
        "voice"
      ],
      "x_sources": [
        "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "shot-boundary-detection",
        "scene-splitting",
        "frame-extraction",
        "fade-detection"
      ],
      "inputs": [
        "video"
      ],
      "outputs": [
        "text",
        "image",
        "video"
      ],
      "platforms": [
        "cross-platform",
        "docker"
      ],
      "callable_entrypoint": "scenedetect -i video.mp4 split-video",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Breakthrough/PySceneDetect",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDQ3MDQ0OQ==",
    "stargazers_count": 5942,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:06.316579Z",
    "source_url": "https://api.github.com/repos/Breakthrough/PySceneDetect"
  }
}
```

</details>
