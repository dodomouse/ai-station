# V-JEPA 2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[facebookresearch/vjepa2](https://github.com/facebookresearch/vjepa2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5117 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:10.358635Z |

## 中文

V-JEPA 2 是 Meta FAIR 开源的视频自监督表征与动作条件世界模型 PyTorch 代码库，涵盖 V-JEPA 2、V-JEPA 2-AC 与 V-JEPA 2.1，可用于动作理解、行为预测、时空一致稠密特征提取以及基于单目目标图像的机械臂操作规划。

### 主要功能

- **V-JEPA 2 自监督视频编码与预测**：通过掩码潜空间特征预测学习物理世界表征，支持运动理解、人类动作预测与视频问答（如 EK100、SSv2、Diving48、MVP、TempCompass 评测）。
- **V-JEPA 2-AC 动作条件世界模型**：在少量机械臂轨迹交互数据上后训练，支持利用单目 RGB 相机与目标图像完成到达、抓取与放置等零样本规划任务。
- **V-JEPA 2.1 稠密特征配方**：结合稠密预测损失、多层深度自监督与图像/视频多模态分词器，提取时空一致的稠密视觉特征，并提供 `hubconf.py`、`configs/`、`evals/` 与 `notebooks/` 示例。

### 环境要求

- 需要 Python 与 PyTorch/CUDA GPU 环境，并按仓库 `requirements.txt` 与 `setup.py` 安装依赖。
- 加载预训练编码器或世界模型权重需下载上游发布的模型检查点。

### 使用限制

- 大规模视频自监督预训练需要多卡 GPU 算力；本地常见用法是加载预训练权重做特征提取、探针评测或机械臂规划实验。
- 真实机械臂控制（如 Franka 机械臂单目规划）需自行对接相机标定与机器人底层安全控制回路。

### 开始使用

克隆仓库后运行 `pip install -r requirements.txt` 与 `pip install -e .`，通过 `hubconf.py`（PyTorch Hub）或 `notebooks/`、`configs/` 与 `evals/` 中的配置加载预训练 V-JEPA 2 / 2.1 模型开展视频特征提取、评测或世界模型规划。

### 收录与来源

- 近期活动：[2026-12-29 · PR #211](https://github.com/facebookresearch/vjepa2/pull/211) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/facebookresearch/vjepa2) 于 `2026-12-30T04:01:03.692480Z` 记录 5117 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/README.md) · [hubconf.py](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/hubconf.py) · [setup.py](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/setup.py) · [requirements.txt](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/requirements.txt)

## English

V-JEPA 2 is Meta FAIR's official PyTorch codebase and model family (V-JEPA 2, V-JEPA 2-AC, and V-JEPA 2.1) for self-supervised video representation learning, dense spatiotemporal feature extraction, action anticipation, and latent action-conditioned world-model planning for robot manipulation.

### Features

- **V-JEPA 2 video encoder and predictor**: Pre-trained with masked latent feature prediction on video for motion understanding, action anticipation, and video QA benchmarks (EK100, SSv2, Diving48, MVP, TempCompass).
- **V-JEPA 2-AC world model**: Post-trained on robot trajectory interaction data to plan reaching, grasping, and pick-and-place manipulation from monocular RGB image goals without task-specific training.
- **V-JEPA 2.1 dense features**: Adds dense predictive loss, deep intermediate self-supervision, and multimodal image/video tokenizers, exposed via `hubconf.py`, `configs/`, `evals/`, and `notebooks/`.

### Requirements

- Python and a CUDA-capable PyTorch environment installed via `requirements.txt` and `setup.py`.
- Network access on first run to download released V-JEPA 2 / 2-AC / 2.1 model checkpoints.

### Limitations

- Full self-supervised pre-training targets multi-GPU clusters; typical local workflows consume pretrained checkpoints for feature extraction, probing, or planning.
- Physical robot execution (such as Franka arm control) requires external hardware drivers and safety interlocks outside this repository.

### Getting started

Clone the repository, install dependencies with `pip install -r requirements.txt` and `pip install -e .`, and load models via `hubconf.py` or run experiments using the templates under `configs/`, `evals/`, and `notebooks/`.

### Review and sources

- Recent activity: [2026-12-29 · PR #211](https://github.com/facebookresearch/vjepa2/pull/211) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/facebookresearch/vjepa2) recorded 5117 stars at `2026-12-30T04:01:03.692480Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/README.md) · [hubconf.py](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/hubconf.py) · [setup.py](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/setup.py) · [requirements.txt](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/requirements.txt)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:10.358635Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "vjepa2",
    "name": "V-JEPA 2",
    "repository": "facebookresearch/vjepa2",
    "repo_node_id": "R_kgDOOf3BiA",
    "category": "ai",
    "summary": {
      "zh-CN": "Meta FAIR 视频自监督编码器与动作条件世界模型 PyTorch 库（V-JEPA 2 / 2-AC / 2.1），支持稠密时空特征提取、动作预测及单目图像目标机械臂规划。",
      "en": "Meta FAIR PyTorch library and checkpoints for V-JEPA 2, 2-AC, and 2.1 self-supervised video encoders and action-conditioned world models for motion understanding, dense video features, and robot planning."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:10.358635Z",
        "en": "2026-12-30T04:01:10.358635Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供预训练视频自监督编码器（PyTorch Hub 入口 hubconf.py）与动作条件世界模型，可直接用于视频特征提取、动作预测与视觉机械臂操作规划。",
        "en": "Provides pretrained self-supervised video encoders via hubconf.py and latent action-conditioned world models for video understanding, dense feature extraction, and image-goal robot planning."
      },
      "source_url": "https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/facebookresearch/vjepa2/pull/211",
        "occurred_at": "2026-12-29T20:16:22Z",
        "reviewed_at": "2026-12-30T04:01:10.358635Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #211 在近三个月评估窗口内（2026-12-29）有更新活动记录；仅用于证明仓库活跃度，不代表变更已合并。",
          "en": "Pull request #211 recorded activity within the three-month review window on 2026-12-29; establishes repository activity only, not a merged change."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/README.md"
      },
      {
        "title": "hubconf.py",
        "url": "https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/hubconf.py"
      },
      {
        "title": "setup.py",
        "url": "https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/setup.py"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "self-supervised-video-representation-learning",
        "dense-spatiotemporal-feature-extraction",
        "human-action-anticipation-and-video-qa",
        "action-conditioned-world-model-robot-planning"
      ],
      "inputs": [
        "video",
        "image",
        "model-weights",
        "json-yaml"
      ],
      "outputs": [
        "vector-embedding",
        "model-weights",
        "sensor-telemetry"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "facebookresearch/vjepa2",
    "repo_node_id": "R_kgDOOf3BiA",
    "stargazers_count": 5117,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:03.692480Z",
    "source_url": "https://api.github.com/repos/facebookresearch/vjepa2"
  }
}
```

</details>
