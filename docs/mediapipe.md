# MediaPipe

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 38442 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:34.198791Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:30.118856Z |

## 中文

MediaPipe 提供跨平台端侧机器学习 SDK。Python 的 ObjectDetector 可在图片、视频帧和摄像头画面中检测目标，返回边界框、类别和置信度。

智能体可用检测结果筛选含猫的素材，把帧时间、目标位置和分数整理成索引，供剪辑者定位候选镜头。

### 主要功能

MediaPipe Tasks 提供视觉检测、音频分类和文本分类等接口。目标检测可按最低分数和类别筛选结果，边界框坐标以未旋转的输入图像为基准。需要自定义处理流程时，可用 Framework 的计算图连接处理节点。

### 环境要求

按 README 的 Python 设置指南准备 MediaPipe Tasks 环境，另备包含模型元数据的兼容 TensorFlow Lite 目标检测模型。Android、iOS 和 Web 各有独立的接入指南。

### 使用限制

`create_from_model_path` 默认创建单图检测器。处理视频时需通过选项启用视频模式，把解码帧和递增的毫秒时间戳传给 `detect_for_video`。直播模式下 `detect_async` 通过回调返回结果，为降低延迟可能丢帧。

### 开始使用

将本地测试图片和模型路径替换为实际文件。`detect` 返回 `DetectionResult` 对象，示例用 Python 将它序列化为 JSON。查看 `detections` 中每项的 `bounding_box` 和 `categories`，核对位置、类别名和分数。

```python
from dataclasses import asdict
import json
from mediapipe.tasks.python.vision import ObjectDetector
from mediapipe.tasks.python.vision.core import image

frame = image.Image.create_from_file("cats_and_dogs.jpg")
with ObjectDetector.create_from_model_path("detector.tflite") as detector:
    result = detector.detect(frame)
    print(json.dumps(asdict(result)))
```

### 收录与来源

[2026-12-30 · Commit 53648e5](https://github.com/google-ai-edge/mediapipe/commit/53648e5174b5f83e1bf1641a1a5935406e07e7c5) · 该提交没有公开说明，仅据此确认复核窗口内有仓库活动。 [GitHub API](https://api.github.com/repos/google-ai-edge/mediapipe) 在 2026-12-30T04:21:30.118856Z 记录了 38442 Star，达到总量 1,000 的门槛。

本次为文档复核，未安装或运行上游项目。X 搜索链接仅用于记录发现渠道。

[README.md](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/README.md) · [object_detector.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/vision/object_detector.py) · [__init__.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/vision/__init__.py) · [object_detector_test.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/test/vision/object_detector_test.py) · [detections.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/components/containers/detections.py) · [package.json](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/package.json) · [Package.swift](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/Package.swift)

## English

MediaPipe provides cross-platform SDKs for on-device machine learning. Its Python ObjectDetector returns bounding boxes, categories and confidence scores for images, video frames and camera streams.

An agent can filter footage for cats and index frame times, object locations and scores so an editor can jump to candidate shots.

### Features

MediaPipe Tasks includes vision, audio classification and text classification APIs. Filter detections by minimum score and category. Boxes use the pixel coordinates of the unrotated input image. The lower-level Framework connects processing nodes in custom graphs.

### Requirements

Follow the Python setup guide linked in the README and supply a compatible TensorFlow Lite object detection model with model metadata. Separate setup guides cover Android, iOS and web apps.

### Limitations

`create_from_model_path` creates a single-image detector. For video, select video mode through the options and pass decoded frames with increasing millisecond timestamps to `detect_for_video`. In live stream mode, `detect_async` delivers results through a callback and may drop frames to reduce latency.

### Getting started

Substitute your local image and model paths below. The example serializes the `DetectionResult` returned by `detect` to JSON in Python. Inspect `bounding_box` and `categories` for each entry in `detections` to check the location, category name and score.

```python
from dataclasses import asdict
import json
from mediapipe.tasks.python.vision import ObjectDetector
from mediapipe.tasks.python.vision.core import image

frame = image.Image.create_from_file("cats_and_dogs.jpg")
with ObjectDetector.create_from_model_path("detector.tflite") as detector:
    result = detector.detect(frame)
    print(json.dumps(asdict(result)))
```

### Review and sources

[2026-12-30 · Commit 53648e5](https://github.com/google-ai-edge/mediapipe/commit/53648e5174b5f83e1bf1641a1a5935406e07e7c5) · The commit has no public description. Its timestamp establishes activity within the review window. The [GitHub API](https://api.github.com/repos/google-ai-edge/mediapipe) snapshot at 2026-12-30T04:21:30.118856Z recorded 38442 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. X search links record discovery only.

[README.md](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/README.md) · [object_detector.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/vision/object_detector.py) · [__init__.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/vision/__init__.py) · [object_detector_test.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/test/vision/object_detector_test.py) · [detections.py](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/components/containers/detections.py) · [package.json](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/package.json) · [Package.swift](https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/Package.swift)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:34.198791Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mediapipe",
    "name": "MediaPipe",
    "repository": "google-ai-edge/mediapipe",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTE4MjAxMDA=",
    "category": "media",
    "summary": {
      "zh-CN": "MediaPipe 提供跨平台端侧机器学习 SDK。Python 的 ObjectDetector 可在图片、视频帧和摄像头画面中检测目标，返回边界框、类别和置信度。",
      "en": "MediaPipe provides cross-platform SDKs for on-device machine learning. Its Python ObjectDetector returns bounding boxes, categories and confidence scores for images, video frames and camera streams."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:34.198791Z",
        "en": "2026-12-30T04:21:34.198791Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用检测结果筛选含猫的素材，把帧时间、目标位置和分数整理成索引，供剪辑者定位候选镜头。",
        "en": "An agent can filter footage for cats and index frame times, object locations and scores so an editor can jump to candidate shots."
      },
      "source_url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/vision/object_detector.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-ai-edge/mediapipe/commit/53648e5174b5f83e1bf1641a1a5935406e07e7c5",
        "occurred_at": "2026-12-30T00:35:59Z",
        "reviewed_at": "2026-12-30T04:21:34.198791Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交没有公开说明，仅据此确认复核窗口内有仓库活动。",
          "en": "The commit has no public description. Its timestamp establishes activity within the review window."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/README.md"
      },
      {
        "title": "object_detector.py",
        "url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/vision/object_detector.py"
      },
      {
        "title": "__init__.py",
        "url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/vision/__init__.py"
      },
      {
        "title": "object_detector_test.py",
        "url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/test/vision/object_detector_test.py"
      },
      {
        "title": "detections.py",
        "url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/mediapipe/tasks/python/components/containers/detections.py"
      },
      {
        "title": "package.json",
        "url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/package.json"
      },
      {
        "title": "Package.swift",
        "url": "https://github.com/google-ai-edge/mediapipe/blob/53648e5174b5f83e1bf1641a1a5935406e07e7c5/Package.swift"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/google-ai-edge/mediapipe"
      },
      {
        "title": "X 发现源 / X discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / X discovery 2",
        "url": "https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / X discovery 3",
        "url": "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / X discovery 4",
        "url": "https://x.com/search?q=github.com%20%28Parler-TTS%20OR%20MeloTTS%20OR%20OpenVoice%20OR%20Bark%20OR%20Zonos%20OR%20Sesame%29%20min_faves%3A3&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28Parler-TTS%20OR%20MeloTTS%20OR%20OpenVoice%20OR%20Bark%20OR%20Zonos%20OR%20Sesame%29%20min_faves%3A3&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk",
        "js-ts-sdk"
      ],
      "capabilities": [
        "on-device-object-detection",
        "video-frame-localization",
        "live-stream-inference",
        "audio-classification",
        "text-classification"
      ],
      "inputs": [
        "image",
        "video",
        "model-weights",
        "audio",
        "text"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "android",
        "ios",
        "browser"
      ],
      "callable_entrypoint": "from mediapipe.tasks.python.vision import ObjectDetector",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "google-ai-edge/mediapipe",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTE4MjAxMDA=",
    "stargazers_count": 38442,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:30.118856Z",
    "source_url": "https://api.github.com/repos/google-ai-edge/mediapipe"
  }
}
```

</details>
