# Video2X

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[k4yt3x/video2x](https://github.com/k4yt3x/video2x)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 23341 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:34.198971Z |

## 中文

智能体可以调用 `video2x` 批量处理低分辨率或低帧率素材。想放大画面时用 Real-ESRGAN 做超分辨率，想让运动更连贯时用 RIFE 在相邻帧间补帧。

### 主要功能

Video2X 6.4.0 提供命令行和 Windows 图形界面。除 Real-ESRGAN 外，放大模式还支持 Real-CUGAN、Anime4K v4 和兼容 MPV 的 GLSL 着色器。命令行可以指定输出编码器及其参数。

### 环境要求

Windows 可用安装包，Linux 可用发行版软件包或 AppImage。预编译程序要求 CPU 支持 AVX2，GPU 支持 Vulkan。Real-ESRGAN、Real-CUGAN 和 RIFE 通过 ncnn 和 Vulkan 运行。

### 使用限制

每次调用选择一个处理器。RIFE 的帧率倍数 `-m` 至少为 2。若还需改变分辨率，可把第一步的输出作为第二步的输入，另选放大处理器。

### 开始使用

下列两条命令可独立使用。第一条把 `input.mp4` 的帧率提高到原来的四倍，写入 `output.mp4`。第二条把 `input.mkv` 的宽高各放大四倍，以 `libx264rgb` 编码到 `output.mkv`。

```bash
video2x -i input.mp4 -o output.mp4 -m 4 -p rife --rife-model rife-v4.6
video2x -i input.mkv -o output.mkv -s 4 -p realesrgan --realesrgan-model realesrgan-plus -c libx264rgb -e crf=17 -e preset=veryslow -e tune=film
```

### 收录与来源

[2026-12-13 · PR #1501](https://github.com/k4yt3x/video2x/pull/1501) 在近三个月内有更新，合并状态未核实。[GitHub API](https://api.github.com/repos/k4yt3x/video2x) 在 2026-12-30T04:21:30.118856Z 记录了 23341 Star，达到 1,000 Star 收录门槛。X 搜索仅用于发现项目。

本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/README.md) · [tools/video2x/src/argparse.cpp](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/tools/video2x/src/argparse.cpp) · [CMakeLists.txt](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/CMakeLists.txt) · [src/libvideo2x.cpp](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/src/libvideo2x.cpp) · [GitHub API](https://api.github.com/repos/k4yt3x/video2x) · [X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22object%20tracking%22%20OR%20SAM2%20OR%20%22segment%20anything%22%20OR%20ByteTrack%29%20min_faves%3A10&src=typed_query&f=top)

## English

An agent can run `video2x` on a batch of low-resolution or low-frame-rate clips. Choose Real-ESRGAN for larger frames or RIFE to synthesize intermediate frames for smoother motion.

### Features

Video2X 6.4.0 offers a CLI and a Windows desktop interface. Upscaling options include Real-ESRGAN, Real-CUGAN, Anime4K v4 and MPV-compatible GLSL shaders. The CLI accepts an output encoder and encoder settings.

### Requirements

Use the Windows installer or a Linux package or AppImage. Prebuilt binaries require an AVX2-capable CPU. The GPU must support Vulkan. Real-ESRGAN, Real-CUGAN and RIFE run through ncnn and Vulkan.

### Limitations

Each invocation selects one processor. RIFE requires a frame rate multiplier `-m` of at least 2. To change resolution as well, feed the result into a separate upscaling pass.

### Getting started

These examples are independent. The first writes `output.mp4` at four times the frame rate of `input.mp4`. The second multiplies the width and height of `input.mkv` by four and encodes `output.mkv` with `libx264rgb`.

```bash
video2x -i input.mp4 -o output.mp4 -m 4 -p rife --rife-model rife-v4.6
video2x -i input.mkv -o output.mkv -s 4 -p realesrgan --realesrgan-model realesrgan-plus -c libx264rgb -e crf=17 -e preset=veryslow -e tune=film
```

### Review and sources

GitHub recorded an update to [2026-12-13 · PR #1501](https://github.com/k4yt3x/video2x/pull/1501) within the three-month review window. Merge status was not checked. The [GitHub API](https://api.github.com/repos/k4yt3x/video2x) snapshot at 2026-12-30T04:21:30.118856Z recorded 23341 stars, meeting the 1,000-star threshold. X searches served only as discovery sources.

This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/README.md) · [tools/video2x/src/argparse.cpp](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/tools/video2x/src/argparse.cpp) · [CMakeLists.txt](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/CMakeLists.txt) · [src/libvideo2x.cpp](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/src/libvideo2x.cpp) · [GitHub API](https://api.github.com/repos/k4yt3x/video2x) · [X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22object%20tracking%22%20OR%20SAM2%20OR%20%22segment%20anything%22%20OR%20ByteTrack%29%20min_faves%3A10&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:34.198971Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "video2x",
    "name": "Video2X",
    "repository": "k4yt3x/video2x",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjI3NTgxOTM=",
    "category": "media",
    "summary": {
      "zh-CN": "在 Windows 或 Linux 上用 Video2X 命令行和 Vulkan GPU 做视频超分辨率或补帧，用 Real-ESRGAN、Real-CUGAN 放大画面，或用 RIFE 输出高帧率视频。",
      "en": "Windows and Linux CLI for GPU video upscaling and frame interpolation. Enlarge frames with Real-ESRGAN or Real-CUGAN, or use RIFE to produce higher-frame-rate video on Vulkan."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:34.198971Z",
        "en": "2026-12-30T04:21:34.198971Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可以调用 `video2x` 批量处理低分辨率或低帧率素材。想放大画面时用 Real-ESRGAN 做超分辨率，想让运动更连贯时用 RIFE 在相邻帧间补帧。",
        "en": "An agent can run `video2x` on a batch of low-resolution or low-frame-rate clips. Choose Real-ESRGAN for larger frames or RIFE to synthesize intermediate frames for smoother motion."
      },
      "source_url": "https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/tools/video2x/src/argparse.cpp"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "occurred_at": "2026-12-13T15:06:07Z",
        "url": "https://github.com/k4yt3x/video2x/pull/1501",
        "detail": "updatedAt",
        "reviewed_at": "2026-12-30T04:21:34.198971Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 PR #1501 更新时间为 2026-12-13T15:06:07Z，在评估日前三个月内。仅据此确认活动，未核实合并状态。",
          "en": "GitHub recorded an update to PR #1501 at 2026-12-13T15:06:07Z, within the three-month review window. Merge status was not assessed."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/README.md"
      },
      {
        "title": "tools/video2x/src/argparse.cpp",
        "url": "https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/tools/video2x/src/argparse.cpp"
      },
      {
        "title": "CMakeLists.txt",
        "url": "https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/CMakeLists.txt"
      },
      {
        "title": "src/libvideo2x.cpp",
        "url": "https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/src/libvideo2x.cpp"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/k4yt3x/video2x"
      },
      {
        "title": "X 发现渠道 / Discovery on X 1",
        "url": "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 2",
        "url": "https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 3",
        "url": "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 4",
        "url": "https://x.com/search?q=github.com%20%28%22object%20tracking%22%20OR%20SAM2%20OR%20%22segment%20anything%22%20OR%20ByteTrack%29%20min_faves%3A10&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22object%20tracking%22%20OR%20SAM2%20OR%20%22segment%20anything%22%20OR%20ByteTrack%29%20min_faves%3A10&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "desktop-app"
      ],
      "capabilities": [
        "video-super-resolution",
        "video-upscaling",
        "frame-interpolation",
        "glsl-shader-filtering"
      ],
      "inputs": [
        "video"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "windows",
        "linux"
      ],
      "callable_entrypoint": "video2x -i input.mp4 -o output.mp4 -m 4 -p rife --rife-model rife-v4.6",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "k4yt3x/video2x",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjI3NTgxOTM=",
    "stargazers_count": 23341,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:30.118856Z",
    "source_url": "https://api.github.com/repos/k4yt3x/video2x"
  }
}
```

</details>
