# LTX-Video

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 11905 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:44.152428Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:37.226266Z |

## 中文

LTX-Video 保留了 v0.9.x 视频生成模型的推理代码，适合复现实验或维护旧工作流。可以用一段文字生成视频，也可以指定首帧或多个关键帧来控制镜头。

### 主要功能

`inference.py` 接受提示词、图片或短视频、目标帧号和随机种子。将素材路径与起始帧号一一配对，就能组合多个参考画面，或向前、向后延长视频。Python 程序可用 `from ltx_video.inference import infer, InferenceConfig` 导入同一套推理逻辑。

### 环境要求

包要求 Python 3.10 及以上。上游测试环境包括 Python 3.10.5 与 CUDA 12.2，以及使用 PyTorch 2.3.0 的 macOS MPS。推理依赖包括 torchvision、PyAV 和带 FFmpeg 的 imageio。本地缺少配置指定的模型权重时，脚本会从 Hugging Face 下载。

### 使用限制

上游已停止积极开发 v0.9.x，建议新项目使用另一仓库中的 LTX-2.5。续写视频时，输入片段长度应为 `8n+1` 帧（如 17 帧），条件起始帧号应为 8 的倍数。生成时建议宽高分别取 32 的倍数，帧数取 `8n+1`，避免额外填充与裁剪。

### 开始使用

在项目根目录激活虚拟环境，运行 `python -m pip install -e .\[inference\]`。准备纸船照片 `boat.png`，用它作为第 0 帧，按 README 的图生视频参数运行以下示例。

```bash
python inference.py --prompt "A paper boat drifts across a pond. The camera follows it from above." --conditioning_media_paths boat.png --conditioning_start_frames 0 --height 512 --width 768 --num_frames 81 --seed 42 --pipeline_config configs/ltxv-13b-0.9.8-distilled.yaml
```

示例请求生成 768 × 512、共 81 帧的视频。默认在 `outputs/YYYY-MM-DD/` 下查找 MP4，日志会显示实际文件名。

### 收录与来源

[2026-11-02 · Commit 50f0aef](https://github.com/Lightricks/LTX-Video/commit/50f0aef1297574a4b29acbdb874e3a363a6d5f2e) · 该提交合并了 alexanderar 提交的 PR #305。 [GitHub API](https://api.github.com/repos/Lightricks/LTX-Video) 在 2026-12-30T04:21:37.226266Z 记录了 11905 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/README.md) · [ltx_video/inference.py](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/ltx_video/inference.py) · [inference.py](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/inference.py) · [pyproject.toml](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/pyproject.toml)

[X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top)

## English

LTX-Video preserves the v0.9.x inference code for reproducing experiments and maintaining existing workflows. Generate a clip from text alone or guide the shot with a first frame or several keyframes.

### Features

`inference.py` accepts a prompt, images or short clips, frame indices and a seed. Pair each media path with a start frame to combine visual references or extend footage forward or backward. Python callers can access the same inference code with `from ltx_video.inference import infer, InferenceConfig`.

### Requirements

The package requires Python 3.10 or later. Upstream tested Python 3.10.5 with CUDA 12.2 and also tested macOS MPS with PyTorch 2.3.0. Inference dependencies include torchvision, PyAV and imageio with FFmpeg. The script downloads missing checkpoint files from Hugging Face.

### Limitations

Active development of v0.9.x has ended. Upstream recommends LTX-2.5 in a separate repository for new projects. For video extension, supply `8n+1` frames per clip (for example, 17) and place the clip at a multiple of eight frames. Choose output dimensions divisible by 32 and `8n+1` frames to avoid extra padding and cropping.

### Getting started

Activate a virtual environment at the repository root and run `python -m pip install -e .\[inference\]`. Save a paper boat photo as `boat.png` and use it at frame zero in this example based on the README image-to-video command.

```bash
python inference.py --prompt "A paper boat drifts across a pond. The camera follows it from above." --conditioning_media_paths boat.png --conditioning_start_frames 0 --height 512 --width 768 --num_frames 81 --seed 42 --pipeline_config configs/ltxv-13b-0.9.8-distilled.yaml
```

This requests 81 frames at 768 × 512. Look for the MP4 under `outputs/YYYY-MM-DD/` by default. The log reports the generated filename.

### Review and sources

[2026-11-02 · Commit 50f0aef](https://github.com/Lightricks/LTX-Video/commit/50f0aef1297574a4b29acbdb874e3a363a6d5f2e) · The commit merged PR #305 from alexanderar. The [GitHub API](https://api.github.com/repos/Lightricks/LTX-Video) snapshot at 2026-12-30T04:21:37.226266Z recorded 11905 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X links record discovery only.

[README.md](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/README.md) · [ltx_video/inference.py](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/ltx_video/inference.py) · [inference.py](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/inference.py) · [pyproject.toml](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/pyproject.toml)

[X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:44.152428Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ltx-video",
    "name": "LTX-Video",
    "repository": "Lightricks/LTX-Video",
    "repo_node_id": "R_kgDONSZYfg",
    "category": "media",
    "summary": {
      "zh-CN": "LTX-Video v0.9.x 的命令行和 Python 推理工具，支持文生视频、图生视频、多关键帧动画和双向视频续写，输出 MP4。",
      "en": "CLI and Python inference for legacy LTX-Video v0.9.x models, supporting text-to-video, image-to-video, multi-keyframe animation and bidirectional video extension to MP4."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:44.152428Z",
        "en": "2026-12-30T04:21:44.152428Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可把分镜图片和目标帧号成对传入推理脚本，用提示词描述镜头运动，生成连接多个关键帧的视频。",
        "en": "An agent can pair storyboard images with frame indices and describe camera motion in a prompt to generate a video connecting the keyframes."
      },
      "source_url": "https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/ltx_video/inference.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Lightricks/LTX-Video/commit/50f0aef1297574a4b29acbdb874e3a363a6d5f2e",
        "occurred_at": "2026-11-02T19:25:42Z",
        "reviewed_at": "2026-12-30T04:21:44.152428Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交合并了 alexanderar 提交的 PR #305。",
          "en": "The commit merged PR #305 from alexanderar."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/README.md"
      },
      {
        "title": "ltx_video/inference.py",
        "url": "https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/ltx_video/inference.py"
      },
      {
        "title": "inference.py",
        "url": "https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/inference.py"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/pyproject.toml"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Lightricks/LTX-Video"
      },
      {
        "title": "X 发现渠道 / Discovery on X 1",
        "url": "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 2",
        "url": "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 3",
        "url": "https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 4",
        "url": "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "text-to-video",
        "image-to-video",
        "multi-keyframe-conditioning",
        "bidirectional-video-extension",
        "video-to-video",
        "mp4-export"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "video"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "cuda-gpu",
        "macos"
      ],
      "callable_entrypoint": "from ltx_video.inference import infer, InferenceConfig",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Lightricks/LTX-Video",
    "repo_node_id": "R_kgDONSZYfg",
    "stargazers_count": 11905,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:37.226266Z",
    "source_url": "https://api.github.com/repos/Lightricks/LTX-Video"
  }
}
```

</details>
