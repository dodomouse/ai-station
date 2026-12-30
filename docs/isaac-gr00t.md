# NVIDIA Isaac GR00T

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 8549 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:17.980214Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:05.567509Z |

## 中文

NVIDIA Isaac GR00T（当前主线为 GR00T N1.7 General Availability）是面向通用人形、半人形及双臂机器人的开源视觉-语言-动作（Vision-Language-Action, VLA）基础模型与参考软件栈；仓库代码采用 Apache-2.0 许可，模型权重采用 NVIDIA Open Model License。

GR00T N1.7 将视觉语言基础模型骨干（Cosmos-Reason2-2B / Qwen3-VL）与连续动作去噪的扩散 Transformer（DiT）动作头相结合，并在跨构型机器人演示及 20,000 小时 EgoScale 人类视频数据上预训练，支持 LeRobot 数据格式转换、零样本推理、微调（`launch_finetune.py`）、基准评测及面向数据中心与 Jetson AGX Thor 的 TensorRT 部署。

### 主要功能

- 跨构型 VLA 基础模型：接收自然语言指令、相机图像与机器人状态等多模态输入，输出连续操控动作，适配双臂、半人形与全身人形机器人（如 Unitree G1、AgiBot G1 等）。
- 完整后训练与评测工作流：提供 GR00T LeRobot 数据格式与内置 `demo_data`、推理示例（`getting_started/GR00T_inference.ipynb`、`gr00t/policy/policy.py`）、微调入口（`launch_finetune.py`）与仿真评测基准。
- 高频边缘与服务器部署：配合 TensorRT 在 NVIDIA RTX PRO 6000 Blackwell Server Edition 上可达约 40 Hz，在 Jetson AGX Thor 上可达约 28 Hz，并附带 `docker/build.sh` 与部署脚本。

### 环境要求

- Python **>=3.12, <3.13**（`pyproject.toml` 声明，使用 PyTorch 2.9.0 与 `uv.lock`）。
- 操作系统与硬件：面向 Linux（`x86_64` 与 `aarch64`，含 NVIDIA 独立 GPU、GB200 与 Jetson Thor 平台）及 CUDA GPU 环境。
- 音视频解码依赖：`torchcodec==0.8.0` 仅兼容 **FFmpeg 4 至 7**，不支持 FFmpeg 8（在默认搭载 FFmpeg 8 的 Ubuntu 25.10+/26.04 上需额外安装 `FFmpeg < 8` 运行时；`aarch64` Linux 需使用仓库 `scripts/deployment/dgpu/wheels/` 内预编译 wheel）。

### 使用限制

- Python 版本严格限定在 3.12（`>=3.12,<3.13`），且 `deepspeed==0.17.6` 仅在 `x86_64` Linux 发布标准 PyPI wheel，边缘 `aarch64` / Jetson 部署应按仓库专用配置或 Docker 构建。
- 代码与模型权重分别适用 Apache-2.0 与 NVIDIA Open Model License，商用或再分发前应分别核对代码与权重条款。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在配备 NVIDIA GPU 的 Linux 环境中准备 Python 3.12 与 FFmpeg 4–7，克隆仓库（含子模块）或使用 `docker/build.sh` 构建容器环境。
2. 从 Hugging Face（`nvidia/gr00t-n17` 集合）获取预训练检查点，并使用仓库内置 `demo_data` 或将自有演示数据转换为 GR00T LeRobot 格式。
3. 参照 `getting_started/GR00T_inference.ipynb` 调用 `gr00t` 策略接口运行零样本推理，或通过 `launch_finetune.py` 在目标机器人构型上微调与评测。

### 收录与来源

AI 时代任务可用性已依据官方 README、`pyproject.toml` 与策略/部署源码路径核对。Star 为 2026-12-30T04:02:05.567509Z 的 GitHub API 快照（8549），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-08 · commit](https://github.com/NVIDIA/Isaac-GR00T/commit/83485ee431d67abd90f3d7032e917df368bef05f)（`fix(deployment): run the Thor image on the IGX Thor Blackwell dGPU`）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/pyproject.toml)
- [策略模块 / gr00t/policy/policy.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/policy/policy.py)
- [推理入门笔记本 / GR00T_inference.ipynb](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/getting_started/GR00T_inference.ipynb)
- [官方网站 / Official website](https://developer.nvidia.com/isaac/gr00t)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/NVIDIA/Isaac-GR00T)

## English

NVIDIA Isaac GR00T (currently GR00T N1.7 General Availability) is an open Vision-Language-Action (VLA) foundation model and reference stack for generalized humanoid, semi-humanoid, and bimanual robot manipulation, with Apache-2.0 licensed code and model weights under the NVIDIA Open Model License.

Combining a VLM backbone (Cosmos-Reason2-2B / Qwen3-VL) with a diffusion transformer continuous-action head—and pretrained on cross-embodiment robot demonstrations plus 20K hours of EgoScale human video—it provides LeRobot-compatible data tooling, zero-shot inference, fine-tuning (`launch_finetune.py`), benchmark evaluation, and TensorRT deployment up to Jetson AGX Thor.

### Features

- Cross-embodiment humanoid VLA architecture: maps language instructions, camera observations, and robot state into continuous denoised actions across bimanual, semi-humanoid, and humanoid embodiments.
- End-to-end data, fine-tuning, and evaluation stack: includes GR00T LeRobot data formatting, bundled `demo_data`, `getting_started/GR00T_inference.ipynb`, `gr00t/policy/policy.py`, and `launch_finetune.py`.
- High-rate GPU and edge deployment: achieves ~40 Hz on NVIDIA RTX PRO 6000 Blackwell Server Edition and ~28 Hz on Jetson AGX Thor with TensorRT, accompanied by Docker build tooling (`docker/build.sh`).

### Requirements

- Python **>=3.12, <3.13** (`pyproject.toml`, paired with PyTorch 2.9.0).
- Linux (`x86_64` or `aarch64`, including NVIDIA discrete GPUs, GB200, and Jetson Thor) with NVIDIA CUDA GPUs.
- FFmpeg **4 through 7** for `torchcodec==0.8.0` (FFmpeg 8 on Ubuntu 25.10+/26.04 is unsupported without installing an `FFmpeg < 8` runtime; `aarch64` Linux uses the prebuilt wheel in `scripts/deployment/dgpu/wheels/`).

### Limitations

- Pins Python strictly to 3.12 (`>=3.12,<3.13`) and relies on Linux/CUDA wheels (`deepspeed==0.17.6` publishes standard PyPI wheels only for `x86_64` Linux).
- Code (Apache-2.0) and model weights (NVIDIA Open Model License) carry separate license terms that should be reviewed prior to commercial deployment; licensing does not determine catalog admission.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Set up a Linux CUDA system with Python 3.12 and FFmpeg 4–7 (or build the Docker image with `docker/build.sh`).
2. Download a GR00T N1.7 checkpoint from the `nvidia/gr00t-n17` Hugging Face collection and prepare bundled `demo_data` or custom demonstrations in GR00T LeRobot format.
3. Run zero-shot inference following `getting_started/GR00T_inference.ipynb` (`import gr00t`) or adapt to your embodiment via `launch_finetune.py`.

### Review and sources

The documented AI-era task usability was reviewed against the official README, `pyproject.toml`, and policy/deployment modules. The Star snapshot at 2026-12-30T04:02:05.567509Z is 8549, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-08 · commit](https://github.com/NVIDIA/Isaac-GR00T/commit/83485ee431d67abd90f3d7032e917df368bef05f) (`fix(deployment): run the Thor image on the IGX Thor Blackwell dGPU`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md)
- [Python 包清单 / pyproject.toml](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/pyproject.toml)
- [策略模块 / gr00t/policy/policy.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/policy/policy.py)
- [推理入门笔记本 / GR00T_inference.ipynb](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/getting_started/GR00T_inference.ipynb)
- [官方网站 / Official website](https://developer.nvidia.com/isaac/gr00t)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/NVIDIA/Isaac-GR00T)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:17.980214Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "isaac-gr00t",
    "name": "NVIDIA Isaac GR00T",
    "aliases": {
      "en": [
        "GR00T N1.7",
        "Isaac-GR00T"
      ],
      "zh-CN": [
        "GR00T N1.7",
        "Isaac-GR00T"
      ]
    },
    "repository": "NVIDIA/Isaac-GR00T",
    "repo_node_id": "R_kgDOOG946w",
    "category": "ai",
    "summary": {
      "zh-CN": "NVIDIA 开源通用人形与双臂机器人视觉-语言-动作（VLA）基础模型栈（GR00T N1.7），结合 VLM 骨干与扩散动作头，提供 LeRobot 格式微调、零样本推理、基准评测及 TensorRT/Jetson Thor 部署。",
      "en": "NVIDIA's open Vision-Language-Action (VLA) foundation model stack (GR00T N1.7) for humanoid and bimanual robots, pairing a VLM backbone with a diffusion transformer action head for zero-shot inference, LeRobot-format fine-tuning, evaluation, and TensorRT/Jetson Thor deployment."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:17.980214Z",
        "en": "2026-12-30T04:02:17.980214Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供预训练人形机器人 VLA 权重、Python 策略推理接口、LeRobot 数据微调脚本与 TensorRT/Docker 部署工具链，用于多模态具身操作任务。",
        "en": "Provides pretrained humanoid VLA model weights, Python policy APIs, LeRobot-compatible fine-tuning scripts, and TensorRT/Docker deployment tooling for multimodal robotic manipulation."
      },
      "source_url": "https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/Isaac-GR00T/commit/83485ee431d67abd90f3d7032e917df368bef05f",
        "occurred_at": "2026-12-08T17:45:23Z",
        "reviewed_at": "2026-12-30T04:02:17.980214Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复 IGX Thor Blackwell dGPU 镜像运行配置的仓库提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Commit fixing Thor image execution on IGX Thor Blackwell dGPU establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md"
      },
      {
        "title": "Python 包清单 / pyproject.toml",
        "url": "https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/pyproject.toml"
      },
      {
        "title": "策略模块 / gr00t/policy/policy.py",
        "url": "https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/policy/policy.py"
      },
      {
        "title": "推理入门笔记本 / GR00T_inference.ipynb",
        "url": "https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/getting_started/GR00T_inference.ipynb"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://developer.nvidia.com/isaac/gr00t"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/NVIDIA/Isaac-GR00T"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "cli",
        "docker-service"
      ],
      "capabilities": [
        "humanoid-vision-language-action-inference",
        "cross-embodiment-diffusion-action-policy",
        "lerobot-format-demonstration-finetuning",
        "tensorrt-and-jetson-thor-robot-deployment"
      ],
      "inputs": [
        "image",
        "video",
        "natural-language-prompt",
        "sensor-telemetry",
        "model-weights"
      ],
      "outputs": [
        "sensor-telemetry",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "cuda-gpu",
        "docker"
      ],
      "callable_entrypoint": "import gr00t",
      "constraints": [
        "requires-gpu",
        "linux-only",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/Isaac-GR00T",
    "repo_node_id": "R_kgDOOG946w",
    "stargazers_count": 8549,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:05.567509Z",
    "source_url": "https://api.github.com/repos/NVIDIA/Isaac-GR00T"
  }
}
```

</details>
