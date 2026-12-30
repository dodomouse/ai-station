# LatentSync

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bytedance/LatentSync](https://github.com/bytedance/LatentSync)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6478 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:11.278302Z |

## 中文

用命令行或 Gradio 输入人像视频和配音音轨，LatentSync 通过音频条件潜扩散模型调整嘴部动作，输出与新语音同步的 MP4。

模型用 Whisper 提取语音特征，结合参考帧和遮罩帧生成画面。配音已有音轨时，可以保留原视频作为视觉参考，逐段检查口型与发音是否一致。

### 开始使用

在仓库根目录检查并执行 `source setup_env.sh`，确认 `checkpoints/` 下有 `latentsync_unet.pt` 和 `whisper/tiny.pt`。运行 `./inference.sh` 可用示例视频和 WAV 音轨生成 `video_out.mp4`。要换素材，可修改脚本里的 `--video_path`、`--audio_path` 和 `--video_out_path`，或运行 `python gradio_app.py`。

[使用说明](https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/README.md) · [固定版本的 inference.sh](https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/inference.sh) · [依赖清单](https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/requirements.txt)

### 环境与限制

安装脚本用 Conda 配置 Python 3.10.13 和 FFmpeg，并通过 `sudo apt` 安装 libgl1。上游给出的最低推理显存为 1.6 版 18 GB、1.5 版 8 GB。增大引导强度可能造成画面失真或抖动。

### 收录依据

配音流程可直接调用推理脚本，用新音轨驱动口型生成并保存视频。

[GitHub 快照来源](https://api.github.com/repos/bytedance/LatentSync)记录了 6,478 星，达到 1,000 星门槛。[2026-11-27 的 PR #359](https://github.com/bytedance/LatentSync/pull/359)有更新，提议支持 Apple Silicon 的 MPS 后端，复核时尚未合并。

本次为文档复核，未安装或运行上游项目。

## English

Supply a portrait video and a voice track through the CLI or Gradio. LatentSync uses audio-conditioned latent diffusion to produce an MP4 with lip movements matched to the new speech.

Whisper extracts speech features that guide generation alongside reference frames and masked frames. With a dubbed track ready, use the original footage as the visual reference and check mouth movements against the speech clip by clip.

### Getting started

Review and run `source setup_env.sh` from the repository root. Check for `latentsync_unet.pt` and `whisper/tiny.pt` under `checkpoints/`. Run `./inference.sh` to produce `video_out.mp4` from the sample video and WAV file. For other files, edit `--video_path`, `--audio_path` and `--video_out_path` in the script or run `python gradio_app.py`.

[README](https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/README.md) · [Pinned inference.sh](https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/inference.sh) · [Dependencies](https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/requirements.txt)

### Requirements and limits

The setup script uses Conda for Python 3.10.13 and FFmpeg and installs libgl1 with `sudo apt`. The documented minimum VRAM for inference is 18 GB for 1.6 and 8 GB for 1.5. Increasing the guidance scale can cause distortion or jitter.

### Review and sources

A dubbing pipeline can invoke the inference script to animate lips from a replacement track and save the resulting video.

The [GitHub snapshot](https://api.github.com/repos/bytedance/LatentSync) recorded 6,478 stars, meeting the 1,000-star threshold. [PR #359 on 2026-11-27](https://github.com/bytedance/LatentSync/pull/359) — The proposal to support MPS on Apple Silicon was updated and remained open at review time.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:11.278302Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "latentsync",
    "name": "LatentSync",
    "repository": "bytedance/LatentSync",
    "repo_node_id": "R_kgDONcBVgg",
    "category": "media",
    "summary": {
      "zh-CN": "用命令行或 Gradio 输入人像视频和配音音轨，LatentSync 通过音频条件潜扩散模型调整嘴部动作，输出与新语音同步的 MP4。",
      "en": "Supply a portrait video and a voice track through the CLI or Gradio. LatentSync uses audio-conditioned latent diffusion to produce an MP4 with lip movements matched to the new speech."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:11.278302Z",
        "en": "2026-12-30T04:21:11.278302Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "配音流程可直接调用推理脚本，用新音轨驱动口型生成并保存视频。",
        "en": "A dubbing pipeline can invoke the inference script to animate lips from a replacement track and save the resulting video."
      },
      "source_url": "https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/inference.sh"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "occurred_at": "2026-11-27T03:00:25Z",
        "url": "https://github.com/bytedance/LatentSync/pull/359",
        "reviewed_at": "2026-12-30T04:21:11.278302Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "有更新，提议支持 Apple Silicon 的 MPS 后端，复核时尚未合并。",
          "en": "The proposal to support MPS on Apple Silicon was updated and remained open at review time."
        }
      }
    ],
    "sources": [
      {
        "title": "inference.sh",
        "url": "https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/inference.sh"
      },
      {
        "title": "README.md",
        "url": "https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/README.md"
      },
      {
        "title": "requirements.txt",
        "url": "https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/requirements.txt"
      },
      {
        "title": "setup_env.sh",
        "url": "https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/setup_env.sh"
      },
      {
        "title": "gradio_app.py",
        "url": "https://github.com/bytedance/LatentSync/blob/a229c3948406bc2cf6eaf4873e662e70c6a04746/gradio_app.py"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/bytedance/LatentSync"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "video",
        "voice"
      ],
      "x_sources": [
        "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22video%20understanding%22%20OR%20%22video%20captioning%22%20OR%20PySceneDetect%20OR%20VideoLLaMA%20OR%20Qwen2.5-VL%29%20min_faves%3A5&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22object%20tracking%22%20OR%20SAM2%20OR%20%22segment%20anything%22%20OR%20ByteTrack%29%20min_faves%3A10&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "audio-conditioned-lip-sync",
        "face-animation",
        "video-preprocessing"
      ],
      "inputs": [
        "video",
        "audio",
        "model-weights"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "./inference.sh",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "bytedance/LatentSync",
    "repo_node_id": "R_kgDONcBVgg",
    "stargazers_count": 6478,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:06.316579Z",
    "source_url": "https://api.github.com/repos/bytedance/LatentSync"
  }
}
```

</details>
