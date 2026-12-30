# RoboticsDiffusionTransformer (RDT-1B)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[thu-ml/RoboticsDiffusionTransformer](https://github.com/thu-ml/RoboticsDiffusionTransformer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1831 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:34.835751Z |

## 中文

RoboticsDiffusionTransformer（RDT-1B）是面向双臂灵巧操作与通用移动操作机器人的十亿参数扩散基座模型 PyTorch 实现，在超百万条多机器人轨迹上预训练，可根据自然语言指令与最多三路 RGB 相机画面预测未来 64 步机器人动作块。

### 主要功能

- 提供 10 亿参数的 `RDT-1B` 与低显存友好的 `RDT-170M` 预训练检查点，兼容单臂与双臂（如 ALOHA）、关节角或末端执行器位姿、位置或速度以及轮式底盘等多种动作空间。
- 包含基于 DeepSpeed 的预训练、自定义数据集微调与采样推理脚本（`pretrain.sh`、`finetune.sh`、`finetune_maniskill.sh`、`inference.sh`、`main.py`）。
- 提供 ManiSkill 仿真基准评测（`eval_sim/`）以及 AgileX/ALOHA 双臂实机部署示例。

### 环境要求

- 需要 Python 3.10.0 与支持 CUDA 的 GPU 环境，安装 PyTorch（示例 `torch==2.1.0`）、`flash-attn`、`deepspeed==0.14.2` 及 `requirements.txt` 中的依赖。
- 需从 Hugging Face 下载多模态编码器 `google/t5-v1_1-xxl` 与 `google/siglip-so400m-patch14-384` 并软链接至仓库根目录 `google/` 下。

### 使用限制

- 联合多模态编码器（尤其是 `t5-v1_1-xxl`）与 1B 扩散骨干对显卡显存和磁盘空间要求较高；若执行完整大规模预训练，数据缓冲区需预留至少 400 GB 存储空间。
- 实机双臂部署需根据目标机器人的状态维度、相机帧率与限位参数严格配置安全控制约束。

### 开始使用

创建 Python 3.10 Conda 环境并按说明安装 PyTorch、`flash-attn` 与 `requirements.txt`，将下载好的 `t5-v1_1-xxl` 和 `siglip-so400m-patch14-384` 软链接到 `google/` 目录，随后下载 `rdt-1b` 或 `rdt-170m` 权重并运行 `bash inference.sh`、`bash finetune.sh` 或 `bash finetune_maniskill.sh`。

### 收录与来源

- 近期活动：[2026-12-29 · PR #129](https://github.com/thu-ml/RoboticsDiffusionTransformer/pull/129) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/thu-ml/RoboticsDiffusionTransformer) 于 `2026-12-30T04:02:29.012194Z` 记录 1831 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/README.md) · [requirements.txt](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/requirements.txt) · [finetune.sh](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/finetune.sh) · [inference.sh](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/inference.sh) · [main.py](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/main.py)

## English

RoboticsDiffusionTransformer (RDT-1B) is the official PyTorch implementation of a 1B-parameter imitation-learning Diffusion Transformer pre-trained on over 1M multi-robot episodes for bimanual and mobile manipulation, predicting 64-step future action chunks from language instructions and up to three RGB camera views.

### Features

- Releases both `RDT-1B` (1B parameters) and `RDT-170M` (lower-VRAM variant), unifying single-arm, dual-arm (ALOHA), joint/end-effector, position/velocity, and wheeled-base action spaces.
- Provides DeepSpeed training, fine-tuning, and sampling entrypoints (`pretrain.sh`, `finetune.sh`, `finetune_maniskill.sh`, `inference.sh`, `main.py`).
- Includes ManiSkill simulation benchmark scripts (`eval_sim/`) and real-robot deployment examples for ALOHA/AgileX dual-arm hardware.

### Requirements

- Python 3.10.0 on a CUDA GPU machine with PyTorch (`torch==2.1.0`), `flash-attn`, `deepspeed==0.14.2`, and `requirements.txt`.
- Downloaded `google/t5-v1_1-xxl` and `google/siglip-so400m-patch14-384` encoders symlinked into the repository's `google/` directory.

### Limitations

- Loading `t5-v1_1-xxl`, `siglip`, and the 1B DiT policy demands substantial GPU VRAM and disk space (pre-training dataset buffering alone requires at least 400 GB of disk storage).
- Physical robot deployment requires careful calibration of camera views, action unnormalization, and hardware safety limits.

### Getting started

Set up the Python 3.10 Conda environment with PyTorch, `flash-attn`, and `requirements.txt`, symlink `t5-v1_1-xxl` and `siglip-so400m-patch14-384` under `google/`, fetch an `rdt-1b` or `rdt-170m` checkpoint, and run `bash inference.sh` or `bash finetune.sh`.

### Review and sources

- Recent activity: [2026-12-29 · PR #129](https://github.com/thu-ml/RoboticsDiffusionTransformer/pull/129) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/thu-ml/RoboticsDiffusionTransformer) recorded 1831 stars at `2026-12-30T04:02:29.012194Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/README.md) · [requirements.txt](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/requirements.txt) · [finetune.sh](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/finetune.sh) · [inference.sh](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/inference.sh) · [main.py](https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/main.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:34.835751Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "roboticsdiffusiontransformer",
    "name": "RoboticsDiffusionTransformer (RDT-1B)",
    "repository": "thu-ml/RoboticsDiffusionTransformer",
    "repo_node_id": "R_kgDOM8nGYA",
    "category": "ai",
    "summary": {
      "zh-CN": "面向双臂与移动操作机器人的十亿参数扩散 Transformer 基座模型（RDT-1B/170M），从语言指令与多视角 RGB 图像预测 64 步动作序列并支持 ManiSkill 与 ALOHA 部署。",
      "en": "PyTorch Diffusion Transformer foundation models (RDT-1B and RDT-170M) for bimanual and mobile robotic manipulation, predicting 64-step action chunks from language and multi-view RGB images."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:34.835751Z",
        "en": "2026-12-30T04:02:34.835751Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 RDT-1B/170M 预训练权重、DeepSpeed 微调脚本（finetune.sh）、推理脚本（inference.sh）及 ManiSkill 仿真评测管线。",
        "en": "Provides RDT-1B/170M checkpoints, DeepSpeed fine-tuning (finetune.sh), inference scripts (inference.sh), and ManiSkill simulation benchmarks for bimanual robot policies."
      },
      "source_url": "https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/thu-ml/RoboticsDiffusionTransformer/pull/129",
        "occurred_at": "2026-12-29T18:21:49Z",
        "reviewed_at": "2026-12-30T04:02:34.835751Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #129 在近三个月评估窗口内（2026-12-29）有更新活动记录；仅用于证明仓库活跃度，不代表变更已合并。",
          "en": "Pull request #129 recorded activity within the three-month review window on 2026-12-29; establishes repository activity only, not a merged change."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/README.md"
      },
      {
        "title": "finetune.sh",
        "url": "https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/finetune.sh"
      },
      {
        "title": "inference.sh",
        "url": "https://github.com/thu-ml/RoboticsDiffusionTransformer/blob/cd79363a1387e8f81c7724d070ef7e45fd23150f/inference.sh"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "bimanual-robot-manipulation-diffusion-policy",
        "multi-view-language-to-64-action-chunking",
        "deepspeed-vla-imitation-fine-tuning",
        "maniskill-and-aloha-robot-evaluation"
      ],
      "inputs": [
        "image",
        "natural-language-prompt",
        "sensor-telemetry",
        "model-weights",
        "json-yaml"
      ],
      "outputs": [
        "sensor-telemetry",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "bash inference.sh",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "thu-ml/RoboticsDiffusionTransformer",
    "repo_node_id": "R_kgDOM8nGYA",
    "stargazers_count": 1831,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:29.012194Z",
    "source_url": "https://api.github.com/repos/thu-ml/RoboticsDiffusionTransformer"
  }
}
```

</details>
