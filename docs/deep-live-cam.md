# Deep-Live-Cam

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 102039 |
| 评估时间 / Evaluated at | 2026-12-25T04:00:18.161898Z |

## 中文

Deep-Live-Cam 是基于单张源图像进行实时换脸与一键视频 deepfake 的 AI 媒体应用，面向 AI 生成媒体行业、角色动画与内容创作等用途，提供摄像头直播以及图像、视频导出。

### 主要功能

- 单图实时换脸：选择源人脸与摄像头即可进入 Live 预览，配合 OBS 等屏幕录制工具进行直播；也可对图片或视频执行换脸并导出结果到以目标视频命名的目录。
- 前额调整（Forehead）控制发际线与额头保留范围；Mouth Mask 保留原始嘴部动作。
- Face Mapping 可在同一画面中对多个主体分别映射不同源人脸，并支持多脸处理。
- 另有预构建 Ultimate 版本（deeplivecam.net）提供预配置依赖与硬件优化构建，属于独立付费分发，不是本仓库手动安装流程的一部分。

### 环境要求

- 必需（手动安装）：Python 3.11–3.14（推荐 3.14）、pip、git 与 FFmpeg；Windows 还需 Visual Studio 2022 运行库，Apple Silicon macOS 需 `python@3.14` 与 GUI 所需的 `python-tk@3.14`。建议使用虚拟环境。
- 模型：需将 `gfpgan-1024.onnx` 与 `inswapper_128_fp16.onnx` 放入 `models` 目录；若未预先放置，首次运行会下载模型（约 300MB）。
- 可选 GPU 加速：NVIDIA Ampere 及更新显卡可在基础依赖之上安装 `requirements-cuda.txt`（CUDA 13.2 与匹配驱动，使用 `--execution-provider cuda`）；较旧的 Turing 显卡使用 CUDA 12.8 组合。Apple Silicon 的 `requirements.txt` 自带 CoreML 执行提供程序（`--execution-provider coreml`）；Windows 可安装 `onnxruntime-directml==1.21.0`（`--execution-provider dml`）；Intel 可按需配对 `onnxruntime-openvino` 与对应 OpenVINO 版本（`--execution-provider openvino`）。无 GPU 时可用 CPU 运行 `python run.py`。
- 凭据：本工具使用本地 ONNX 权重，不需要模型服务 API 密钥。

### 使用限制

- 手动安装需要技术能力，README 明确提示不适合初学者；命令行参数被标注为未维护。
- 使用真实人物面部须取得本人同意，分享输出时应明确标注为 deepfake；软件内置内容限制检查，使用者须遵守适用法律与伦理规范并对最终用途负责。
- README 致谢指出所依赖的 insightface 模型仅限非商业研究用途，商业使用需另行核对模型许可；许可不作为本次准入条件，但影响实际使用范围。
- GPU 加速依赖具体硬件、驱动与版本配对，CPU 模式速度较慢。本次为文档复核，未安装或运行上游软件，也未验证输出效果。

### 开始使用

1. 安装 Python 3.14（推荐）与 FFmpeg，克隆仓库并创建虚拟环境，执行 `pip install -r requirements.txt`。
2. 下载 `gfpgan-1024.onnx` 与 `inswapper_128_fp16.onnx` 到 `models` 目录（或让首次运行自动下载约 300MB 模型）。
3. 运行 `python run.py`：选择源人脸图片与目标图片/视频后点击 Start，结果保存在以目标视频命名的目录；摄像头模式选择源图片后点击 Live，等待 10–30 秒预览，再用 OBS 等工具录制或推流。若有兼容 GPU，再按需安装上述可选加速依赖并指定 `--execution-provider`。

### 收录与来源

Star 快照 102039（2026-12-25T04:00:18.161898Z），达到总量 ≥1,000 条件。近期活动：[2026-12-14 · commit](https://github.com/hacksider/Deep-Live-Cam/commit/b8ecb07079e4659ba186cd1a1b47b483b2081b94)（更新 README 版本号 2.8→2.9，窗口内文档提交计入活动）。AI 媒体用途依据官方 README 核对。许可不作为本次准入条件。

- [Official README](https://github.com/hacksider/Deep-Live-Cam/blob/main/README.md)
- [Models on Hugging Face](https://huggingface.co/hacksider/deep-live-cam/tree/main)

## English

Deep-Live-Cam is an AI media application for real-time face swap and one-click video deepfake from a single source image. It is positioned for the AI-generated media industry, character animation, and content creation, with live camera output plus image and video export.

### Features

- Single-image real-time face swap: pick a source face and camera for a Live preview that can be streamed with OBS or similar screen capture tools; image/video mode exports results into a directory named after the target video.
- Forehead adjustment controls how much of the target hairline and forehead is retained; Mouth Mask preserves original mouth movement.
- Face Mapping applies different source faces to multiple subjects in the same scene, with multi-face support.
- A separate pre-built Ultimate distribution (deeplivecam.net) offers preconfigured dependencies and hardware-optimized builds; it is not part of this repository's manual install.

### Requirements

- Required (manual install): Python 3.11–3.14 (3.14 recommended), pip, git, and FFmpeg. Windows also needs Visual Studio 2022 Runtimes; Apple Silicon macOS needs `python@3.14` and `python-tk@3.14` for the GUI. A virtual environment is recommended.
- Models: place `gfpgan-1024.onnx` and `inswapper_128_fp16.onnx` in the `models` folder. If they are absent, the first run downloads models (~300MB).
- Optional GPU acceleration: NVIDIA Ampere and newer GPUs can install `requirements-cuda.txt` on top of base requirements (CUDA 13.2 with a matching driver, launched with `--execution-provider cuda`); older Turing GPUs use CUDA 12.8 packages. Apple Silicon macOS wheels in `requirements.txt` include the CoreML execution provider (`--execution-provider coreml`); Windows can install `onnxruntime-directml==1.21.0` (`--execution-provider dml`); Intel can pair `onnxruntime-openvino` with a matching OpenVINO release (`--execution-provider openvino`). CPU mode runs with `python run.py`.
- Credentials: the tool uses local ONNX weights and requires no model-service API key.

### Limitations

- Manual installation requires technical skill and is explicitly not recommended for beginners. Command-line arguments are marked unmaintained.
- Using a real person's face requires their consent, and shared outputs should be clearly labeled as deepfakes. The software includes built-in content restrictions; users must comply with applicable law and ethical standards and take responsibility for end use.
- The README credits note that the underlying insightface model is for non-commercial research purposes only; commercial use requires separate license review. Licensing is not an admission criterion here, but it affects practical use.
- GPU acceleration depends on specific hardware, drivers, and version pairings, while CPU mode is slower. This is a documentation review; the upstream software was not installed or run, and output was not verified.

### Getting started

1. Install Python 3.14 (recommended) and FFmpeg, clone the repository, create a virtual environment, and run `pip install -r requirements.txt`.
2. Download `gfpgan-1024.onnx` and `inswapper_128_fp16.onnx` into `models` (or let the first run download ~300MB of models).
3. Run `python run.py`: choose a source face image and a target image or video, then click Start; output is saved in a directory named after the target video. For webcam mode, select a source image, click Live, wait 10–30 seconds for the preview, then capture or stream with OBS. Add optional GPU acceleration dependencies and `--execution-provider` only for compatible hardware.

### Review and sources

Star snapshot 102039 at 2026-12-25T04:00:18.161898Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-14 · commit](https://github.com/hacksider/Deep-Live-Cam/commit/b8ecb07079e4659ba186cd1a1b47b483b2081b94) (update README version from 2.8 to 2.9; documentation commits count as activity). The documented AI media use was reviewed against the official README. Licensing is not an admission criterion.

- [Official README](https://github.com/hacksider/Deep-Live-Cam/blob/main/README.md)
- [Models on Hugging Face](https://huggingface.co/hacksider/deep-live-cam/tree/main)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/hacksider/Deep-Live-Cam/commit/b8ecb07079e4659ba186cd1a1b47b483b2081b94) (2026-12-14T07:07:27Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T04:00:18.161898Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "deep-live-cam",
    "name": "Deep-Live-Cam",
    "repository": "hacksider/Deep-Live-Cam",
    "repo_node_id": "R_kgDOKXoMww",
    "category": "media",
    "summary": {
      "zh-CN": "使用本地 ONNX 模型的 Python 桌面图形应用（python run.py），凭单张源人脸图即可进行实时摄像头换脸、多脸映射及图片与视频导出。",
      "en": "Local Python/ONNX desktop GUI app (`python run.py`) for single-image real-time webcam face swapping and image/video face mapping with forehead and mouth-mask controls."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T04:00:18.161898Z",
        "en": "2026-12-25T04:00:18.161898Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "基于单张源图像进行实时换脸与一键视频 deepfake 的 AI 媒体应用，支持摄像头直播、图像与视频导出。",
        "en": "An AI media tool for real-time face swap and one-click video deepfake from a single source image, supporting live camera, image, and video output."
      },
      "source_url": "https://github.com/hacksider/Deep-Live-Cam/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/hacksider/Deep-Live-Cam/commit/b8ecb07079e4659ba186cd1a1b47b483b2081b94",
        "occurred_at": "2026-12-14T07:07:27Z",
        "reviewed_at": "2026-12-25T04:00:18.161898Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/hacksider/Deep-Live-Cam/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "desktop-app",
        "cli"
      ],
      "capabilities": [
        "single-image-realtime-webcam-face-swap",
        "multi-subject-video-face-mapping",
        "mouth-mask-and-forehead-preservation",
        "local-onnx-gpu-accelerated-inference"
      ],
      "inputs": [
        "image",
        "video"
      ],
      "outputs": [
        "image",
        "video"
      ],
      "platforms": [
        "windows",
        "macos",
        "apple-silicon",
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python run.py",
      "constraints": [
        "non-commercial-license",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "hacksider/Deep-Live-Cam",
    "repo_node_id": "R_kgDOKXoMww",
    "stargazers_count": 102039,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T04:00:18.161898Z",
    "source_url": "https://api.github.com/repos/hacksider/Deep-Live-Cam"
  }
}
```

</details>
