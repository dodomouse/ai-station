# OpenVLA-OFT

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[moojink/openvla-oft](https://github.com/moojink/openvla-oft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1459 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:03.572755Z |

## 中文

OpenVLA-OFT 是面向视觉-语言-动作（VLA）机器人策略的高效微调与加速推理框架，结合并行解码动作块、连续 L1 回归/扩散动作头、多视角相机与本体状态投影以及 LoRA 微调，大幅提升 OpenVLA 在 LIBERO 仿真与 ALOHA 双臂实机任务上的推理速度和成功率。

### 主要功能

- 支持从多视角图像（如第三视角相机与腕部相机）、机器人本体状态（proprioception）和自然语言任务描述并行生成连续未来动作序列（`get_vla_action`）。
- 提供微调、LoRA 权重合并与推理部署脚本：`vla-scripts/finetune.py`、`vla-scripts/merge_lora_weights_and_save.py` 与 `vla-scripts/deploy.py`。
- 内置完整的 LIBERO 仿真任务集（`experiments/robot/libero/`）与真实世界 ALOHA 双臂机器人微调评测流程。

### 环境要求

- 需要 Python `>=3.8` 的 Conda 环境（按 `SETUP.md` 与 `pyproject.toml` 安装依赖，并在可编辑安装后配置 `flash_attn`）。
- 推理显存需求：LIBERO 仿真任务需单卡约 16 GB VRAM，ALOHA 机器人任务需单卡约 18 GB VRAM；使用默认 `bfloat16` 训练需 1–8 张 27–80 GB 显存 GPU。

### 使用限制

- 微调与全精度/bfloat16 训练对显存要求较高（27–80 GB 级 GPU），消费级低显存设备主要用于加载已微调权重推理或开启量化选项试验。
- 针对新任务数据集推理时必须匹配对应的动作反归一化键值（`unnorm_key`）、相机输入数量及本体状态维度。

### 开始使用

按仓库说明创建 Conda 环境并执行可编辑安装后，可在 Python 中从 `experiments.robot.openvla_utils` 导入 `get_vla`、`get_processor`、`get_action_head`、`get_proprio_projector` 与 `get_vla_action`，加载如 `moojink/openvla-7b-oft-finetuned-libero-spatial` 的 Hugging Face 预训练权重对观测数据生成动作块，或调用 `vla-scripts/finetune.py` 微调自定义数据。

### 收录与来源

- 近期活动：[2026-12-29 · PR #167](https://github.com/moojink/openvla-oft/pull/167) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/moojink/openvla-oft) 于 `2026-12-30T04:01:31.798481Z` 记录 1459 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/README.md) · [pyproject.toml](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/pyproject.toml) · [vla-scripts/finetune.py](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/vla-scripts/finetune.py) · [vla-scripts/deploy.py](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/vla-scripts/deploy.py)

## English

OpenVLA-OFT is an Optimized Fine-Tuning (OFT) framework for OpenVLA Vision-Language-Action robot policies, combining parallel action-chunk generation, continuous L1-regression or diffusion MLP action heads, multi-camera plus proprioceptive inputs, and LoRA fine-tuning across LIBERO simulation and ALOHA bimanual hardware.

### Features

- Generates continuous future robot action chunks (`get_vla_action`) from multi-camera RGB observations (e.g., third-person plus wrist camera), proprioceptive state, and natural-language task descriptions.
- Includes fine-tuning, LoRA weight merging, and policy deployment scripts (`vla-scripts/finetune.py`, `vla-scripts/merge_lora_weights_and_save.py`, `vla-scripts/deploy.py`).
- Provides end-to-end recipes and pretrained Hugging Face checkpoints for LIBERO simulation benchmarks and real-world ALOHA robot manipulation.

### Requirements

- Python `>=3.8` in a Conda environment configured per `SETUP.md` and `pyproject.toml` (with `flash_attn` installed after editable package setup).
- GPU requirements: ~16 GB VRAM for LIBERO inference, ~18 GB VRAM for ALOHA inference, and 1–8 GPUs with 27–80 GB VRAM for default `bfloat16` training.

### Limitations

- Training in `bfloat16` requires 27–80 GB class data-center or workstation GPUs.
- Inference and deployment must match the checkpoint's `unnorm_key`, camera count (`num_images_in_input`), and proprioceptive dimension (`PROPRIO_DIM`).

### Getting started

Set up the Conda environment per `SETUP.md`, import `get_vla` and `get_vla_action` from `experiments.robot.openvla_utils` with `GenerateConfig` to load a pretrained checkpoint such as `moojink/openvla-7b-oft-finetuned-libero-spatial` and generate action chunks, or launch `vla-scripts/finetune.py` on custom robot demonstrations.

### Review and sources

- Recent activity: [2026-12-29 · PR #167](https://github.com/moojink/openvla-oft/pull/167) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/moojink/openvla-oft) recorded 1459 stars at `2026-12-30T04:01:31.798481Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/README.md) · [pyproject.toml](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/pyproject.toml) · [vla-scripts/finetune.py](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/vla-scripts/finetune.py) · [vla-scripts/deploy.py](https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/vla-scripts/deploy.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:03.572755Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openvla-oft",
    "name": "OpenVLA-OFT",
    "repository": "moojink/openvla-oft",
    "repo_node_id": "R_kgDOOAwQEw",
    "category": "ai",
    "summary": {
      "zh-CN": "面向 OpenVLA 视觉-语言-动作模型的高速微调与连续动作块推理框架，支持多视角图像与本体状态输入、L1/扩散动作头、LoRA 微调及 LIBERO/ALOHA 部署。",
      "en": "Optimized Fine-Tuning (OFT) framework for OpenVLA Vision-Language-Action robot policies with parallel continuous action chunking, multi-camera plus proprioceptive inputs, LoRA fine-tuning, and LIBERO/ALOHA evaluation."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:03.572755Z",
        "en": "2026-12-30T04:02:03.572755Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 get_vla_action Python 推理接口与 vla-scripts/finetune.py、deploy.py 脚本，将视觉图像、本体状态与语言指令高速映射为连续机械臂动作序列。",
        "en": "Exposes the get_vla_action Python API plus vla-scripts/finetune.py and deploy.py for high-speed VLA policy fine-tuning and continuous action chunk generation."
      },
      "source_url": "https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/moojink/openvla-oft/pull/167",
        "occurred_at": "2026-12-29T17:34:02Z",
        "reviewed_at": "2026-12-30T04:02:03.572755Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #167 在近三个月评估窗口内（2026-12-29）有更新活动记录；仅用于证明仓库活跃度，不代表变更已合并。",
          "en": "Pull request #167 recorded activity within the three-month review window on 2026-12-29; establishes repository activity only, not a merged change."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/pyproject.toml"
      },
      {
        "title": "vla-scripts/finetune.py",
        "url": "https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/vla-scripts/finetune.py"
      },
      {
        "title": "vla-scripts/deploy.py",
        "url": "https://github.com/moojink/openvla-oft/blob/e4287e94541f459edc4feabc4e181f537cd569a8/vla-scripts/deploy.py"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "parallel-action-chunk-vla-inference",
        "continuous-l1-and-diffusion-action-heads",
        "lora-vla-robot-policy-fine-tuning",
        "libero-and-aloha-manipulation-evaluation"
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
        "cuda-gpu"
      ],
      "callable_entrypoint": "from experiments.robot.openvla_utils import get_vla, get_vla_action",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "moojink/openvla-oft",
    "repo_node_id": "R_kgDOOAwQEw",
    "stargazers_count": 1459,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:31.798481Z",
    "source_url": "https://api.github.com/repos/moojink/openvla-oft"
  }
}
```

</details>
