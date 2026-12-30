# Octo

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[octo-models/octo](https://github.com/octo-models/octo)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1884 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:17.980240Z |

## 中文

Octo 是基于 JAX/Flax 实现的开源通用机器人策略（Generalist Robotic Policy）与微调代码库，采用在 80 万条多样化机器人轨迹上预训练的 Transformer 扩散策略架构，支持多路 RGB 相机观测以及自然语言指令或目标图像条件控制。

### 主要功能

- 提供 `Octo-Base`（93M 参数）与 `Octo-Small`（27M 参数）两款预训练检查点，可通过 `OctoModel.load_pretrained("hf://rail-berkeley/octo-base-1.5")` 直接加载推理。
- 采用模块化 Transformer 注意力结构，只需少量目标域示范数据即可通过 `scripts/finetune.py` 快速适配全新的传感器输入、动作空间与机械臂构型。
- 内置可独立复用的 Open X-Embodiment 数据加载器（`octo/data/dataset.py`），以及零样本推理、微调、Gym 仿真推演和 WidowX 实机评测示例。

### 环境要求

- 需要 Python 3.10 环境，通过 `pip install -e .` 与 `pip install -r requirements.txt` 安装依赖，并按硬件安装对应版本的 JAX（如 CUDA GPU 版 `jax[cuda11_pip]==0.4.20` 或 TPU 版 `jax[tpu]==0.4.20`）。
- 首次加载 `hf://rail-berkeley/...` 预训练权重需访问 Hugging Face。

### 使用限制

- 代码库基于固定版本的 JAX/Flax 生态（示例固定 `jax==0.4.20`），升级新版 JAX/CUDA 驱动时需留意依赖版本兼容性。
- 迁移至未在预训练中覆盖的机械臂末端或相机视角时，通常需要采集目标域小样本数据进行微调与动作归一化校准。

### 开始使用

在 Python 3.10 虚拟环境中执行 `pip install -e .`、`pip install -r requirements.txt` 并配置对应 GPU/CPU 版 JAX 后，运行 `python scripts/finetune.py --config.pretrained_path=hf://rail-berkeley/octo-small-1.5 --debug` 验证安装，或在 Python 中调用 `from octo.model.octo_model import OctoModel` 加载预训练策略。

### 收录与来源

- 近期活动：[2026-12-22 · PR #181](https://github.com/octo-models/octo/pull/181) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/octo-models/octo) 于 `2026-12-30T04:02:05.567509Z` 记录 1884 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/README.md) · [setup.py](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/setup.py) · [requirements.txt](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/requirements.txt) · [octo/data/dataset.py](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/octo/data/dataset.py)

## English

Octo is an open-source JAX/Flax library and pretrained checkpoint suite for transformer-based diffusion generalist robot policies trained on 800k Open X-Embodiment trajectories, supporting multi-camera RGB inputs and language or goal-image conditioning.

### Features

- Ships pretrained `Octo-Base` (93M parameters) and `Octo-Small` (27M parameters) checkpoints loadable via `OctoModel.load_pretrained("hf://rail-berkeley/octo-base-1.5")`.
- Uses a modular attention backbone so policies can be fine-tuned (`scripts/finetune.py`) to new sensory inputs, action spaces, and robot morphologies on modest compute budgets.
- Includes a standalone Open X-Embodiment data loader (`octo/data/dataset.py`) plus examples for inference, fine-tuning, Gym rollouts, and WidowX real-robot evaluation.

### Requirements

- Python 3.10 with `pip install -e .` and `pip install -r requirements.txt`, paired with a matching JAX installation (such as `jax[cuda11_pip]==0.4.20` for NVIDIA GPUs or `jax[tpu]==0.4.20` for TPUs).
- Network access on initial load to fetch `hf://rail-berkeley/...` checkpoints from Hugging Face.

### Limitations

- Targets the JAX 0.4.x software stack (`jax==0.4.20` in upstream instructions), requiring version alignment with local CUDA/cuDNN drivers.
- Deploying onto custom robot hardware or novel action spaces generally requires fine-tuning on a target-domain demonstration dataset and physical safety bounds.

### Getting started

Create a Python 3.10 environment, run `pip install -e .` and `pip install -r requirements.txt`, install JAX for your accelerator, verify setup with `python scripts/finetune.py --config.pretrained_path=hf://rail-berkeley/octo-small-1.5 --debug`, and load policies via `from octo.model.octo_model import OctoModel`.

### Review and sources

- Recent activity: [2026-12-22 · PR #181](https://github.com/octo-models/octo/pull/181) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/octo-models/octo) recorded 1884 stars at `2026-12-30T04:02:05.567509Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/README.md) · [setup.py](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/setup.py) · [requirements.txt](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/requirements.txt) · [octo/data/dataset.py](https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/octo/data/dataset.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:17.980240Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "octo",
    "name": "Octo",
    "repository": "octo-models/octo",
    "repo_node_id": "R_kgDOK5NVjg",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 80 万条轨迹预训练的 JAX Transformer 扩散通用机器人策略库（Octo-Base/Small），支持语言与目标图像条件推理、新动作空间微调及 OpenX 数据加载。",
      "en": "JAX transformer-diffusion generalist robot policy library (Octo-Base/Small) pre-trained on 800k trajectories for language/goal-image robot control, fine-tuning, and Open X-Embodiment data loading."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:17.980240Z",
        "en": "2026-12-30T04:02:17.980240Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 OctoModel Python 接口、scripts/finetune.py 微调脚本与 Open X-Embodiment 数据加载器，支持基于自然语言或目标图像的机械臂策略推理与迁移。",
        "en": "Provides the OctoModel Python API, scripts/finetune.py workflow, and Open X-Embodiment dataloader for language- or goal-image-conditioned robot policy inference and adaptation."
      },
      "source_url": "https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/octo-models/octo/pull/181",
        "occurred_at": "2026-12-22T06:34:06Z",
        "reviewed_at": "2026-12-30T04:02:17.980240Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #181 在近三个月评估窗口内（2026-12-22）有更新活动记录；仅用于证明仓库活跃度，不代表变更已合并。",
          "en": "Pull request #181 recorded activity within the three-month review window on 2026-12-22; establishes repository activity only, not a merged change."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/README.md"
      },
      {
        "title": "setup.py",
        "url": "https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/setup.py"
      },
      {
        "title": "octo/data/dataset.py",
        "url": "https://github.com/octo-models/octo/blob/241fb3514b7c40957a86d869fecb7c7fc353f540/octo/data/dataset.py"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "transformer-diffusion-generalist-robot-policy",
        "language-and-goal-image-conditioned-control",
        "cross-morphology-robot-policy-fine-tuning",
        "open-x-embodiment-dataset-loading"
      ],
      "inputs": [
        "image",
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
        "macos",
        "cuda-gpu"
      ],
      "callable_entrypoint": "from octo.model.octo_model import OctoModel",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "octo-models/octo",
    "repo_node_id": "R_kgDOK5NVjg",
    "stargazers_count": 1884,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:05.567509Z",
    "source_url": "https://api.github.com/repos/octo-models/octo"
  }
}
```

</details>
