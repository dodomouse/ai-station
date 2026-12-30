# Wall-X

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[X-Square-Robot/wall-x](https://github.com/X-Square-Robot/wall-x)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1385 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:34.835825Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:29.012194Z |

## 中文

Wall-X 提供 WALL 系列视觉语言动作模型（VLA）的训练与推理脚本，可用 LeRobot 数据微调模型，根据相机图像、机器人状态和语言指令预测一段动作，并在 LIBERO 中评估。

### 主要功能

智能体可先用合成观测检查模型能否输出动作序列，再通过 WebSocket 获取原始动作块，与 LeRobot 记录的动作做开环对比。服务端可按客户端需求启用 `--serialize-actions`。

### 环境要求

README 采用 Ubuntu 22.04、Python 3.10、CUDA 12.x、PyTorch 和 FlashAttention。按文档安装依赖及 LeRobot 后，在仓库根目录运行 `MAX_JOBS=8 pip install --no-build-isolation -e .`，使用当前环境的 PyTorch 编译 CUDA 算子。

### 使用限制

示例默认采用 Qwen2.5 和 Flow 分支。Qwen3.5 另需按 `docs/qwen35/ENVIRONMENT.md` 安装 FLA 和 causal-conv1d。合成输入只能检查推理流程，无法衡量真实抓取成功率。

### 开始使用

将占位符换成含配套配置的权重目录，在仓库根目录运行 `python scripts/fake_inference.py --checkpoint-path <path/to/checkpoint>`。脚本生成正面和腕部图像、末端位姿及夹爪状态，默认指令为 `pick up the object`。检查终端打印的动作数组形状、数据类型和最小值、最大值。

### 收录与来源

[2026-12-09 · Commit 2c74289](https://github.com/X-Square-Robot/wall-x/commit/2c742899981afb065d81b6b116ff3bd82b3f8fb5) · 新增 Qwen3.5 单头桌面 Flow 推理支持。 GitHub 在 2026-12-30T04:02:29.012194Z 记录了 1385 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/README.md) · [scripts/fake_inference.py](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/scripts/fake_inference.py) · [pyproject.toml](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/pyproject.toml) · [setup.py](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/setup.py) · [README.zh-CN.md](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/README.zh-CN.md) · [GitHub API](https://api.github.com/repos/X-Square-Robot/wall-x) · [X 发现渠道 / Discovery on X](https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top)

## English

Wall-X provides training and inference scripts for WALL vision-language-action models. Fine-tune on LeRobot data, predict action sequences from camera images, robot state and instructions, and evaluate policies in LIBERO.

### Features

An agent can check action prediction on synthetic observations, then compare raw action chunks from the WebSocket server with recorded LeRobot actions in an open-loop evaluation. Clients needing serialized actions can use a server started with `--serialize-actions`.

### Requirements

The documented setup uses Ubuntu 22.04, Python 3.10, CUDA 12.x, PyTorch and FlashAttention. After installing the documented dependencies and LeRobot, run `MAX_JOBS=8 pip install --no-build-isolation -e .` from the repository root to build CUDA operators against the active PyTorch installation.

### Limitations

The example defaults to Qwen2.5 and Flow. Qwen3.5 also needs the FLA and causal-conv1d wheels described in `docs/qwen35/ENVIRONMENT.md`. Synthetic observations exercise inference without measuring real grasp success.

### Getting started

Substitute the checkpoint directory with its matching configuration in `python scripts/fake_inference.py --checkpoint-path <path/to/checkpoint>` and run it from the repository root. The script synthesizes front and wrist images, end-effector pose and gripper state with the default instruction `pick up the object`. Inspect the printed action shape, data type and minimum and maximum values.

### Review and sources

[2026-12-09 · Commit 2c74289](https://github.com/X-Square-Robot/wall-x/commit/2c742899981afb065d81b6b116ff3bd82b3f8fb5) · Added Qwen3.5 single-head desktop Flow inference. GitHub recorded 1385 stars at 2026-12-30T04:02:29.012194Z, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X link records how the project was found.

[README.md](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/README.md) · [scripts/fake_inference.py](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/scripts/fake_inference.py) · [pyproject.toml](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/pyproject.toml) · [setup.py](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/setup.py) · [README.zh-CN.md](https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/README.zh-CN.md) · [GitHub API](https://api.github.com/repos/X-Square-Robot/wall-x) · [X 发现渠道 / Discovery on X](https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:34.835825Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "wall-x",
    "name": "Wall-X",
    "repository": "X-Square-Robot/wall-x",
    "repo_node_id": "R_kgDOPpkduw",
    "category": "development",
    "summary": {
      "zh-CN": "Wall-X 提供 WALL 系列视觉语言动作模型（VLA）的训练与推理脚本，可用 LeRobot 数据微调模型，根据相机图像、机器人状态和语言指令预测一段动作，并在 LIBERO 中评估。",
      "en": "Wall-X provides training and inference scripts for WALL vision-language-action models. Fine-tune on LeRobot data, predict action sequences from camera images, robot state and instructions, and evaluate policies in LIBERO."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:34.835825Z",
        "en": "2026-12-30T04:02:34.835825Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可先用合成观测检查模型能否输出动作序列，再通过 WebSocket 获取原始动作块，与 LeRobot 记录的动作做开环对比。服务端可按客户端需求启用 `--serialize-actions`。",
        "en": "An agent can check action prediction on synthetic observations, then compare raw action chunks from the WebSocket server with recorded LeRobot actions in an open-loop evaluation. Clients needing serialized actions can use a server started with `--serialize-actions`."
      },
      "source_url": "https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/X-Square-Robot/wall-x/commit/2c742899981afb065d81b6b116ff3bd82b3f8fb5",
        "occurred_at": "2026-12-09T07:47:48Z",
        "reviewed_at": "2026-12-30T04:02:34.835825Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "新增 Qwen3.5 单头桌面 Flow 推理支持。",
          "en": "Added Qwen3.5 single-head desktop Flow inference."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/README.md"
      },
      {
        "title": "scripts/fake_inference.py",
        "url": "https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/scripts/fake_inference.py"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/pyproject.toml"
      },
      {
        "title": "setup.py",
        "url": "https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/setup.py"
      },
      {
        "title": "README.zh-CN.md",
        "url": "https://github.com/X-Square-Robot/wall-x/blob/2c742899981afb065d81b6b116ff3bd82b3f8fb5/README.zh-CN.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/X-Square-Robot/wall-x"
      },
      {
        "title": "X 发现渠道 / Discovery on X",
        "url": "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "vision-language-action-inference",
        "lerobot-fine-tuning",
        "libero-simulation",
        "open-loop-evaluation"
      ],
      "inputs": [
        "image",
        "natural-language-prompt",
        "sensor-telemetry",
        "model-weights",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "model-weights"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python scripts/fake_inference.py --checkpoint-path <path/to/checkpoint>",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "X-Square-Robot/wall-x",
    "repo_node_id": "R_kgDOPpkduw",
    "stargazers_count": 1385,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:29.012194Z",
    "source_url": "https://api.github.com/repos/X-Square-Robot/wall-x"
  }
}
```

</details>
