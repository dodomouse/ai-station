# LeRobot

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[huggingface/lerobot](https://github.com/huggingface/lerobot)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 29776 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

`lerobot-train` 从带视频、状态和动作的示范数据训练策略，保存模型检查点供复现实验或后续评估。

### 主要功能

LeRobotDataset 将图像或视频帧与 Parquet 中的状态和动作对齐。可拆分或合并数据集，用 `lerobot-eval` 评估策略。

### 环境要求

本次复核的源码要求 Python 3.12 及以上。训练需安装 training 扩展依赖，首次读取示例数据需连接 Hugging Face Hub。

### 使用限制

训练所需显存随策略而变。自定义数据需核对相机名称、动作维度和策略输入，仿真评估另需对应的环境依赖。

### 开始使用

在源码目录安装 `pip install -e '.[training]'`，运行 `lerobot-train --policy.type=act --dataset.repo_id=lerobot/aloha_mobile_cabinet --policy.push_to_hub=false`，按日志中的输出路径检查本地模型。

### 收录与来源

[2026-12-28 · Commit d764593](https://github.com/huggingface/lerobot/commit/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e) · 补充读取 Lance 数据时触发 Hub 限流的错误说明。 [GitHub API](https://api.github.com/repos/huggingface/lerobot) 在 2026-12-29T08:41:03Z 记录了 29776 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/README.md) · [Training script](https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/src/lerobot/scripts/lerobot_train.py) · [Dependencies](https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/pyproject.toml)

## English

`lerobot-train` learns a policy from demonstrations containing video, states and actions and saves model checkpoints for repeatable evaluation.

### Features

LeRobotDataset aligns images or video frames with states and actions in Parquet. Split or merge datasets and evaluate policies with `lerobot-eval`.

### Requirements

The reviewed source requires Python 3.12+. Install the training extra and connect to the Hugging Face Hub for the first dataset download.

### Limitations

Memory needs vary by policy. Match camera names and action dimensions to the policy for custom datasets. Simulation evaluation requires its environment packages.

### Getting started

In the source directory, run `pip install -e '.[training]'`, then `lerobot-train --policy.type=act --dataset.repo_id=lerobot/aloha_mobile_cabinet --policy.push_to_hub=false`. Inspect the local checkpoints in the output directory shown in the logs.

### Review and sources

[2026-12-28 · Commit d764593](https://github.com/huggingface/lerobot/commit/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e) · Clarified Hub rate limit errors when reading Lance datasets. The [GitHub API](https://api.github.com/repos/huggingface/lerobot) snapshot at 2026-12-29T08:41:03Z recorded 29776 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/README.md) · [Training script](https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/src/lerobot/scripts/lerobot_train.py) · [Dependencies](https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/pyproject.toml)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T08:44:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "lerobot",
    "name": "LeRobot",
    "repository": "huggingface/lerobot",
    "repo_node_id": "R_kgDOLKB0uA",
    "category": "ai",
    "summary": {
      "zh-CN": "Hugging Face 机器人学习库与 CLI（lerobot-train/eval），对齐视频与 Parquet 示范数据并在仿真中训练评估策略。",
      "en": "Hugging Face PyTorch robotics toolkit and CLI (lerobot-train, lerobot-eval) aligning video and Parquet state/action data in LeRobotDataset to train and test policies."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T08:44:51Z",
        "en": "2026-12-29T08:44:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "`lerobot-train` 从带视频、状态和动作的示范数据训练策略，保存模型检查点供复现实验或后续评估。",
        "en": "`lerobot-train` learns a policy from demonstrations containing video, states and actions and saves model checkpoints for repeatable evaluation."
      },
      "source_url": "https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/src/lerobot/scripts/lerobot_train.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/huggingface/lerobot/commit/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e",
        "occurred_at": "2026-12-28T19:45:18Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "补充读取 Lance 数据时触发 Hub 限流的错误说明。",
          "en": "Clarified Hub rate limit errors when reading Lance datasets."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/README.md"
      },
      {
        "title": "Training script",
        "url": "https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/src/lerobot/scripts/lerobot_train.py"
      },
      {
        "title": "Dependencies",
        "url": "https://github.com/huggingface/lerobot/blob/d7645932e3f6d4f21787c1a3ae95d8bf98ac362e/pyproject.toml"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "robot-demonstration-dataset-alignment",
        "pytorch-visuomotor-policy-training",
        "simulation-policy-evaluation",
        "huggingface-hub-dataset-streaming"
      ],
      "inputs": [
        "video",
        "image",
        "sensor-telemetry",
        "sql-tabular-data"
      ],
      "outputs": [
        "model-weights",
        "sensor-telemetry"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "cuda-gpu"
      ],
      "callable_entrypoint": "lerobot-train --policy.type=act --dataset.repo_id=lerobot/aloha_mobile_cabinet --policy.push_to_hub=false",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "huggingface/lerobot",
    "repo_node_id": "R_kgDOLKB0uA",
    "stargazers_count": 29776,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:41:03Z",
    "source_url": "https://api.github.com/repos/huggingface/lerobot"
  }
}
```

</details>
