# StarVLA

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[starVLA/starVLA](https://github.com/starVLA/starVLA)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4059 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:34.835670Z |

## 中文

StarVLA 是面向通用具身机器人视觉-语言-动作（VLA）模型研发的模块化 Python 代码库，将模型骨干、数据加载、训练器、配置、部署与仿真评测解耦为可插拔组件，便于快速原型开发、微调和基准评测。

### 主要功能

- 采用高内聚、低耦合的分层结构组织 `starVLA/model`、`starVLA/dataloader`、`starVLA/training`（含 `train_starvla.py`、`train_starvlm.py`、`train_starRUA.py`）与 `deployment/`。
- 提供多模态骨干与扩展配方（如基于 MoE 视觉语言模型的 `starMoE` 与 `QwenOFT`、面向人形全身移动操作的 OpenLambda / λ₀、以及 VLAct 持续预训练相关集成）。
- 集成 LIBERO、SIMPLE、HUMANO、RoboCasa365 等机器人仿真基准微调与评测示例。

### 环境要求

- 需要 Python 3.10 及以上版本（见 `pyproject.toml`）以及支持 CUDA 的 GPU 训练/推理环境，按 `requirements.txt` 与对应仿真基准说明安装依赖。
- 预训练模型与评测数据集需从 Hugging Face（`StarVLA`）或对应基准仓库获取。

### 使用限制

- 默认开发分支 `starVLA_dev` 持续合入新特性，可能存在临时不稳定；复现已验证实验结果时官方建议切换至稳定分支 `starVLA`。
- 各仿真基准（LIBERO、SIMPLE、HUMANO、RoboCasa365）依赖各自的物理仿真环境包与显存资源。

### 开始使用

克隆仓库（需要稳定复现时切换至 `starVLA` 分支），在 Python 3.10+ 环境中执行 `pip install -r requirements.txt` 与 `pip install -e .`，然后参考 `examples/` 下的基准目录调用 `starVLA/training/train_starvla.py` 或评测入口脚本。

### 收录与来源

- 近期活动：[2026-12-26 · Commit 14a6ef9](https://github.com/starVLA/starVLA/commit/14a6ef9b3042b50285867fab07300a51643b9ece)（`fix(lambda0): sync upstream SIMPLE evaluation protocol (#555)`）。
- Star 快照：[GitHub API](https://api.github.com/repos/starVLA/starVLA) 于 `2026-12-30T04:02:29.012194Z` 记录 4059 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) · [pyproject.toml](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/pyproject.toml) · [train_starvla.py](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/starVLA/training/train_starvla.py) · [deployment/__init__.py](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/deployment/__init__.py)

## English

StarVLA is a modular ("Lego-like") Python codebase for developing, fine-tuning, and evaluating Vision-Language-Action (VLA) models for generalist robotic manipulation and humanoid loco-manipulation.

### Features

- Separates models, dataloaders, trainers (`train_starvla.py`, `train_starvlm.py`, `train_starRUA.py`), configurations, and `deployment/` into low-coupling modules for independent prototyping and debugging.
- Includes recipes and model extensions such as `starMoE` (MoE VLM backbones with `QwenOFT`) and OpenLambda / λ₀ humanoid loco-manipulation integration.
- Provides fine-tuning and evaluation integrations for simulation benchmarks including LIBERO, SIMPLE, HUMANO, and RoboCasa365.

### Requirements

- Python `>=3.10` (`pyproject.toml`) and a CUDA-capable GPU environment installed via `requirements.txt` and editable package setup.
- Pretrained checkpoints and robotics datasets are downloaded from Hugging Face (`StarVLA`) and benchmark providers.

### Limitations

- The default `starVLA_dev` branch merges active features and may be temporarily unstable; upstream recommends switching to the `starVLA` branch for verified reproduction.
- Simulation evaluations require installing each target simulator's native dependencies and sufficient GPU memory.

### Getting started

Clone the repository (checking out `starVLA` for stable baselines), install dependencies with `pip install -r requirements.txt` and `pip install -e .`, and launch training or benchmark evaluation from `examples/` and `starVLA/training/train_starvla.py`.

### Review and sources

- Recent activity: [2026-12-26 · Commit 14a6ef9](https://github.com/starVLA/starVLA/commit/14a6ef9b3042b50285867fab07300a51643b9ece) (`fix(lambda0): sync upstream SIMPLE evaluation protocol (#555)`).
- Star snapshot: [GitHub API](https://api.github.com/repos/starVLA/starVLA) recorded 4059 stars at `2026-12-30T04:02:29.012194Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) · [pyproject.toml](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/pyproject.toml) · [train_starvla.py](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/starVLA/training/train_starvla.py) · [deployment/__init__.py](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/deployment/__init__.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:34.835670Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "starvla",
    "name": "StarVLA",
    "repository": "starVLA/starVLA",
    "repo_node_id": "R_kgDOP_XeYg",
    "category": "ai",
    "summary": {
      "zh-CN": "模块化视觉-语言-动作（VLA）具身机器人模型开发与微调框架，集成 MoE/λ0 扩展及 LIBERO、SIMPLE、HUMANO、RoboCasa365 仿真评测。",
      "en": "Modular Python codebase for developing, fine-tuning, and evaluating Vision-Language-Action (VLA) robot policies across LIBERO, SIMPLE, HUMANO, and RoboCasa365 benchmarks."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:34.835670Z",
        "en": "2026-12-30T04:02:34.835670Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为具身智能研究与训练工作流提供低耦合的 VLA 模型、数据加载器、训练入口（train_starvla.py）及多基准仿真评测脚本。",
        "en": "Provides decoupled VLA model backbones, dataloaders, training scripts (train_starvla.py), and multi-benchmark robotic simulation evaluation pipelines."
      },
      "source_url": "https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/starVLA/starVLA/commit/14a6ef9b3042b50285867fab07300a51643b9ece",
        "occurred_at": "2026-12-26T10:17:07Z",
        "reviewed_at": "2026-12-30T04:02:34.835670Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 14a6ef9：同步 λ0 上游 SIMPLE 评测协议（#555）。",
          "en": "Commit 14a6ef9: fix(lambda0): sync upstream SIMPLE evaluation protocol (#555)."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/pyproject.toml"
      },
      {
        "title": "train_starvla.py",
        "url": "https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/starVLA/training/train_starvla.py"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "modular-vla-robot-policy-training",
        "moe-vision-language-action-fine-tuning",
        "humanoid-loco-manipulation-learning",
        "multi-benchmark-robotics-sim-evaluation"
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
      "callable_entrypoint": "import starVLA",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "starVLA/starVLA",
    "repo_node_id": "R_kgDOP_XeYg",
    "stargazers_count": 4059,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:29.012194Z",
    "source_url": "https://api.github.com/repos/starVLA/starVLA"
  }
}
```

</details>
