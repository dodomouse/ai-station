# FramePack

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[lllyasviel/FramePack](https://github.com/lllyasviel/FramePack)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 17622 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:44.152440Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:37.226266Z |

## 中文

FramePack 能把一张照片变成短片。上传参考图，描述画面应该怎样动，就能在本地 Gradio 界面查看分段生成的画面，并取得 30 fps 的 MP4。

### 主要功能

模型把历史帧压缩成固定长度的上下文，逐段预测新画面。可固定随机种子，调整目标时长、采样步数和 MP4 压缩参数，比较不同动作提示词的效果。

### 环境要求

上游列出 Windows 或 Linux、支持 FP16 和 BF16 的 NVIDIA RTX 30、40 或 50 系列显卡，以及至少 6 GB 显存。初次下载 Hugging Face 模型的流量超过 30 GB。Linux 推荐独立的 Python 3.10 环境。

### 使用限制

6 GB 是上游给出的最低显存要求，生成耗时还取决于显卡和帧数。默认演示采用逆向采样，预览中可能先出现结尾动作。下方命令启动交互界面，未核实可直接提交生成任务的无头接口。

### 开始使用

1. 在 Linux 项目目录运行 `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu126`，再运行 `pip install -r requirements.txt`。
2. 用 `python demo_gradio.py` 启动界面。使用 Windows 一键包时，解压后依次运行 `update.bat` 和 `run.bat`。
3. 例如上传一张帆船照片，在 `Prompt` 填入 `The sailboat glides slowly to the right as ripples spread across the lake.`，将目标时长设为 5 秒，点击 `Start Generation`。
4. 在 `Finished Frames` 查看已生成的片段，等采样结束后到 `./outputs/` 取最终 MP4。

### 收录与来源

[2026-12-12 · PR #844](https://github.com/lllyasviel/FramePack/pull/844) · PR #844 在复核窗口内有更新记录。该时间来自 updatedAt，不能据此判断是否合并。 [GitHub API](https://api.github.com/repos/lllyasviel/FramePack) 在 2026-12-30T04:21:37.226266Z 记录了 17622 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/README.md) · [demo_gradio.py](https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/demo_gradio.py) · [requirements.txt](https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/requirements.txt)

[X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/heybhumi_/status/2133034354582659127) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top)

## English

FramePack animates a still photo from a description of motion. Its local Gradio interface shows sections as they appear and saves video at 30 fps in MP4 format.

### Features

The model packs previous frames into a fixed-length context and predicts the next section of video. Hold the seed constant to compare prompts, or adjust the target duration, sampling steps and MP4 compression.

### Requirements

Upstream lists Windows or Linux and an NVIDIA RTX 30, 40 or 50 series GPU with FP16 and BF16 support and at least 6 GB of VRAM. The initial Hugging Face model downloads exceed 30 GB. An isolated Python 3.10 environment is recommended on Linux.

### Limitations

The 6 GB figure is a memory minimum. Rendering time varies with the GPU and frame count. Inverted sampling in the default demo can show the ending before the opening action. The launcher opens an interactive UI. No headless job submission interface was verified.

### Getting started

1. In the repository on Linux, run `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu126` followed by `pip install -r requirements.txt`.
2. Launch the UI with `python demo_gradio.py`. For the Windows one-click package, extract it and run `update.bat` followed by `run.bat`.
3. For example, upload a sailboat photo and enter `The sailboat glides slowly to the right as ripples spread across the lake.` in `Prompt`. Set a target of five seconds and click `Start Generation`.
4. Preview completed sections in `Finished Frames`. After sampling finishes, retrieve the final MP4 from `./outputs/`.

### Review and sources

[2026-12-12 · PR #844](https://github.com/lllyasviel/FramePack/pull/844) · PR #844 was updated within the review window. Its updatedAt timestamp does not establish that the PR was merged. The [GitHub API](https://api.github.com/repos/lllyasviel/FramePack) snapshot at 2026-12-30T04:21:37.226266Z recorded 17622 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X links record discovery only.

[README.md](https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/README.md) · [demo_gradio.py](https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/demo_gradio.py) · [requirements.txt](https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/requirements.txt)

[X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/heybhumi_/status/2133034354582659127) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:44.152440Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "framepack",
    "name": "FramePack",
    "repository": "lllyasviel/FramePack",
    "repo_node_id": "R_kgDOOYcqJw",
    "category": "media",
    "summary": {
      "zh-CN": "本地 Gradio 图生视频工具，用参考图和动作提示词逐段生成 30 fps MP4，支持固定种子、时长设置和中途预览。",
      "en": "Local Gradio image-to-video app that generates a 30 fps MP4 in sections from a reference image and motion prompt, with seed, duration and live preview controls."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:44.152440Z",
        "en": "2026-12-30T04:21:44.152440Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用户可让扩散模型按动作描述为静态图片生成后续画面，在分段预览中检查运动方向，再选用生成的 MP4。",
        "en": "A video diffusion model animates a still image from a motion prompt. Section previews let the user check movement before selecting the resulting MP4."
      },
      "source_url": "https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/demo_gradio.py"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/lllyasviel/FramePack/pull/844",
        "occurred_at": "2026-12-12T15:13:06Z",
        "reviewed_at": "2026-12-30T04:21:44.152440Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #844 在复核窗口内有更新记录。该时间来自 updatedAt，不能据此判断是否合并。",
          "en": "PR #844 was updated within the review window. Its updatedAt timestamp does not establish that the PR was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/README.md"
      },
      {
        "title": "demo_gradio.py",
        "url": "https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/demo_gradio.py"
      },
      {
        "title": "requirements.txt",
        "url": "https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/requirements.txt"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/lllyasviel/FramePack"
      },
      {
        "title": "X 发现渠道 / Discovery on X 1",
        "url": "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 2",
        "url": "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 3",
        "url": "https://x.com/heybhumi_/status/2133034354582659127"
      },
      {
        "title": "X 发现渠道 / Discovery on X 4",
        "url": "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/heybhumi_/status/2133034354582659127",
      "https://x.com/search?q=github.com%20%28%22frame%20interpolation%22%20OR%20RIFE%20OR%20%22video%20upscaling%22%20OR%20%22video%20matting%22%20OR%20ProPainter%29%20min_faves%3A3&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "image-to-video",
        "next-frame-section-prediction",
        "frame-context-packing",
        "progressive-video-preview",
        "mp4-export"
      ],
      "inputs": [
        "image",
        "natural-language-prompt"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "windows",
        "linux",
        "cuda-gpu",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "lllyasviel/FramePack",
    "repo_node_id": "R_kgDOOYcqJw",
    "stargazers_count": 17622,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:37.226266Z",
    "source_url": "https://api.github.com/repos/lllyasviel/FramePack"
  }
}
```

</details>
