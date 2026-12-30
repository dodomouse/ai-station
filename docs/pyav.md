# PyAV

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PyAV-Org/PyAV](https://github.com/PyAV-Org/PyAV)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3363 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

PyAV 是 FFmpeg 底层 C 库的 Pythonic 绑定，以轻量抽象暴露容器（containers）、流（streams）、数据包（packets）、编解码器（codecs）与帧（frames）级精确控制，并支持与 NumPy、Pillow 等 Python 图像科学计算生态直接互操作。

它帮助 Codex、Gemini 等 AI 智能体完成免费、本地化的帧级视频与程序动画导出任务：智能体可以直接编写 Python 脚本，通过 `av.open`、`add_stream`、`av.VideoFrame.from_ndarray` 配合编码与混流（如官方样例 `examples/numpy/generate_video.py`），将 NumPy/Pillow 渲染帧与音频流直接编码封装为视频文件，避免子进程管道与临时帧文件开销。

### 主要功能

- 精确底层媒体控制：直接访问 FFmpeg 的容器、音视频流、packet、编解码器上下文与 frame，适合对像素格式、帧率、码率和混流时序有严格要求的程序。
- NumPy / Pillow 互操作：支持将 NumPy 数组或 Pillow 图像直接转换为 `av.VideoFrame` 并逐帧编码，也可解码视频帧为数组供视觉模型或图像处理流程消费。
- 音视频封装与转码：在同一容器内创建视频与音频流，完成帧级程序动画渲染、音频混流与无临时文件直出。
- 预编译自带 FFmpeg 的 Wheel：PyPI 为 Linux、macOS 和 Windows 提供内置 FFmpeg 的二进制 wheel，安装 `pip install av` 即可开箱使用；也支持通过 `conda-forge` 安装。

### 环境要求

- Python 3.12 及以上版本（官方 README 明确要求）。
- Linux、macOS 或 Windows 平台可直接通过 `pip install av` 或 `conda install av -c conda-forge` 安装预编译包。
- 若从源码包编译（`pip install av --no-binary av`），系统需具备 FFmpeg 9.x 开发头文件与 `pkg-config`；直接从 Git 源码构建另需 Nim 2.2+ 与 `nimext`。

### 使用限制

- 官方 README 明确提示：PyAV 面向需要精确控制的场景，不会替用户屏蔽底层媒体复杂度或自动做所有编码决策（需自行配置分辨率、像素格式、flush/drain 编码器等）。
- Python 版本门槛较高（要求 Python 3.12+），不适用于旧版 Python 运行时。
- 从源码编译依赖较重，建议优先使用 PyPI wheel 或 conda-forge 预编译包。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 在 Python 3.12+ 环境中安装 PyAV：运行 `pip install av`（或 `conda install av -c conda-forge`）。
2. 参考仓库样例 `examples/numpy/generate_video.py`，将 NumPy 帧逐帧编码为 MP4：

```python
import numpy as np
import av

fps = 24
container = av.open("test.mp4", mode="w")
stream = container.add_stream("mpeg4", rate=fps)
stream.cctx.width = 480
stream.cctx.height = 320
stream.cctx.pix_fmt = "yuv420p"

for frame_i in range(4 * fps):
    img = np.zeros((320, 480, 3), dtype=np.uint8)
    frame = av.VideoFrame.from_ndarray(img, format="rgb24")
    for packet in stream.encode(frame):
        container.mux(packet)

container.mux(stream.drain())
container.close()
```

3. 更多编解码、音频混流与滤镜用法可查阅官方文档 `pyav.basswood.io`。

### 收录与来源

AI 任务用途已依据官方 README 与 `examples/numpy/generate_video.py` 核对。Star 为 2026-12-25T07:23:19Z 的快照，数值 3363，达到总量 ≥1,000 条件。近期活动：[2026-12-23 · commit](https://github.com/PyAV-Org/PyAV/commit/c79ec3c274b744fe51d6c690243715fda9f1b1c2)。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/PyAV-Org/PyAV/blob/main/README.md)
- [NumPy video generation example](https://github.com/PyAV-Org/PyAV/blob/main/examples/numpy/generate_video.py)
- [PyAV documentation](https://pyav.basswood.io)

## English

PyAV is a Pythonic binding for the FFmpeg libraries that provides lightweight, precise access to media containers, streams, packets, codecs, and frames while interoperating directly with Python packages such as NumPy and Pillow.

It helps AI agents such as Codex and Gemini execute free, local frame-level video encoding and programmatic animation export: agents can write Python scripts using `av.open`, `add_stream`, and `av.VideoFrame.from_ndarray` (as demonstrated in `examples/numpy/generate_video.py`) to encode NumPy/Pillow frames and mux audio directly into output videos without shelling out or writing temporary image files.

### Features

- Precise media control: exposes FFmpeg containers, streams, packets, codec contexts, and frames for exact control over pixel format, frame rate, encoding, and muxing.
- NumPy and Pillow interoperability: converts NumPy arrays and Pillow images to and from `av.VideoFrame` for both programmatic animation export and video-frame extraction.
- In-process encoding and audio muxing: adds video and audio streams to an output container and flushes packets directly in Python.
- Bundled binary wheels: PyPI ships binary wheels for Linux, macOS, and Windows with FFmpeg bundled (`pip install av`), alongside `conda-forge` packages.

### Requirements

- Python 3.12 or later (per the official README).
- Install prebuilt wheels on Linux, macOS, or Windows via `pip install av` or `conda install av -c conda-forge`.
- Building from a source distribution (`pip install av --no-binary av`) requires FFmpeg 9.x development files and `pkg-config`; building from a Git checkout additionally requires Nim 2.2+ and `nimext`.

### Limitations

- The official README emphasizes that PyAV does not abstract away media complexity or make encoding decisions automatically; callers must manage codec settings, pixel formats, and encoder draining.
- Requires Python 3.12+, excluding older Python runtimes.
- Source builds have non-trivial native dependencies (FFmpeg dev libraries and, from Git, Nim/`nimext`), so binary wheels or conda packages are preferred.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Install PyAV in a Python 3.12+ environment with `pip install av` (or `conda install av -c conda-forge`).
2. Encode NumPy frames to an MP4 video following `examples/numpy/generate_video.py`:

```python
import numpy as np
import av

fps = 24
container = av.open("test.mp4", mode="w")
stream = container.add_stream("mpeg4", rate=fps)
stream.cctx.width = 480
stream.cctx.height = 320
stream.cctx.pix_fmt = "yuv420p"

for frame_i in range(4 * fps):
    img = np.zeros((320, 480, 3), dtype=np.uint8)
    frame = av.VideoFrame.from_ndarray(img, format="rgb24")
    for packet in stream.encode(frame):
        container.mux(packet)

container.mux(stream.drain())
container.close()
```

3. Consult the official documentation at `pyav.basswood.io` for audio muxing, decoding, and filter workflows.

### Review and sources

The documented AI task use was reviewed against the official README and `examples/numpy/generate_video.py`. The Star snapshot at 2026-12-25T07:23:19Z is 3363, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-23 · commit](https://github.com/PyAV-Org/PyAV/commit/c79ec3c274b744fe51d6c690243715fda9f1b1c2). This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/PyAV-Org/PyAV/blob/main/README.md)
- [NumPy video generation example](https://github.com/PyAV-Org/PyAV/blob/main/examples/numpy/generate_video.py)
- [PyAV documentation](https://pyav.basswood.io)

## Review evidence

本次依据 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/PyAV-Org/PyAV/commit/c79ec3c274b744fe51d6c690243715fda9f1b1c2) (2026-12-23T16:49:41Z)
- [Official README](https://github.com/PyAV-Org/PyAV/blob/main/README.md)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:28:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pyav",
    "name": "PyAV",
    "repository": "PyAV-Org/PyAV",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2ODU0NjEx",
    "category": "media",
    "summary": {
      "zh-CN": "FFmpeg 底层 C 库的 Python 绑定，支持通过 av.open 与 add_stream 从 NumPy/Pillow 逐帧编码视频并混流音频。",
      "en": "Pythonic FFmpeg library bindings supporting frame-accurate video encoding from NumPy/Pillow arrays, audio muxing, and animation export via av.open and add_stream."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:28:00Z",
        "en": "2026-12-25T07:28:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 Codex、Gemini 等 AI 智能体提供免费本地帧级视频编码与程序动画导出能力，可直接调用 Python API（av.open、add_stream、av.VideoFrame.from_ndarray，参考 examples/numpy/generate_video.py）将 NumPy/Pillow 帧与音轨封装为视频。",
        "en": "Provides AI agents like Codex and Gemini with a free local Python workflow for frame-level video encoding from NumPy/Pillow frames, audio muxing, and programmatic animation export directly via av.open, add_stream, and av.VideoFrame.from_ndarray (as in examples/numpy/generate_video.py)."
      },
      "source_url": "https://github.com/PyAV-Org/PyAV/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PyAV-Org/PyAV/commit/c79ec3c274b744fe51d6c690243715fda9f1b1c2",
        "occurred_at": "2026-12-23T16:49:41Z",
        "reviewed_at": "2026-12-25T07:28:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体提交活动，证明近 3 个日历月复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API commit establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/PyAV-Org/PyAV/blob/main/README.md"
      },
      {
        "title": "NumPy video generation example",
        "url": "https://github.com/PyAV-Org/PyAV/blob/main/examples/numpy/generate_video.py"
      },
      {
        "title": "PyAV documentation",
        "url": "https://pyav.basswood.io"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "ffmpeg-frame-encoding",
        "numpy-pillow-video-interop",
        "audio-video-muxing",
        "container-stream-transcoding"
      ],
      "inputs": [
        "image",
        "audio",
        "video"
      ],
      "outputs": [
        "video",
        "audio",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "av.open",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "PyAV-Org/PyAV",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2ODU0NjEx",
    "stargazers_count": 3363,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:19Z",
    "source_url": "https://api.github.com/repos/PyAV-Org/PyAV"
  }
}
```

</details>
