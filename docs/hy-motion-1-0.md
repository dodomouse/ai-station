# HY-Motion 1.0

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/HY-Motion-1.0](https://github.com/Tencent-Hunyuan/HY-Motion-1.0)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2931 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:34.835736Z |

## 中文

HY-Motion 1.0 是腾讯混元开源的十亿参数级文本转三维人体动作生成模型系列，基于 Diffusion Transformer（DiT）与流匹配（Flow Matching）架构，可根据自然语言提示生成可直接接入三维动画管线的骨骼角色动作序列。

### 主要功能

- 提供标准版 `HY-Motion-1.0`（1.0B 参数）与轻量版 `HY-Motion-1.0-Lite`（0.46B 参数）两款预训练文生动作模型，采用大规模预训练、高质量微调与强化学习三阶段训练提升指令遵循度与动作自然度。
- 提供命令行本地推理入口 `local_infer.py`、Gradio 交互式界面 `gradio_app.py` 与 `hymotion/` Python 模块，依赖中包含 `fbxsdkpy` 以对接三维骨骼动画输出。
- 仓库内置 `ssae/` 目录，提供基于视觉语言模型的结构化语义对齐评测（SSAE）提示词与评测代码。

### 环境要求

- 需要配备大显存 CUDA GPU 的 Python 环境，并按 `requirements.txt` 安装 `torch==2.5.1`、`torchdiffeq`、`diffusers`、`transformers`、`bitsandbytes` 与 `fbxsdkpy==2020.1.post2`。
- 上游 Model Zoo 标注 `HY-Motion-1.0`（1.0B）最低显存需求约 26 GB，`HY-Motion-1.0-Lite`（0.46B）约 24 GB（可通过 `--num_seeds=1` 等设置降低显存占用）。

### 使用限制

- 显存门槛较高（24–26 GB 级别），普通小显存消费级显卡难以按默认多采样配置直接运行全量模型。
- 仓库许可证记录为自定义 `License.txt`（GitHub 识别为 `NOASSERTION`），商业集成前需核对上游模型与代码许可条款。

### 开始使用

克隆仓库后按 `requirements.txt` 安装依赖，从 Hugging Face（`tencent/HY-Motion-1.0`）下载 `HY-Motion-1.0` 或 `HY-Motion-1.0-Lite` 权重至 `ckpts/`，随后运行 `python3 local_infer.py --model_path ckpts/tencent/HY-Motion-1.0`（显存受限时加 `--num_seeds=1`）或启动 `python3 gradio_app.py` 生成三维角色动作。

### 收录与来源

- 近期活动：[2026-11-13 · Commit c71ea6c](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/commit/c71ea6c694d8f221c742ff435d9447fa88f91707)（`Fix formatting in README_zh_cn.md for clarity`）。
- Star 快照：[GitHub API](https://api.github.com/repos/Tencent-Hunyuan/HY-Motion-1.0) 于 `2026-12-30T04:02:29.012194Z` 记录 2931 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/README.md) · [README_zh_cn.md](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/README_zh_cn.md) · [requirements.txt](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/requirements.txt) · [local_infer.py](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/local_infer.py) · [gradio_app.py](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/gradio_app.py)

## English

HY-Motion 1.0 is Tencent Hunyuan's billion-parameter text-to-3D human motion generation model family built on Diffusion Transformer (DiT) and Flow Matching, producing skeleton-based 3D character animations directly from natural-language prompts.

### Features

- Releases `HY-Motion-1.0` (1.0B parameters) and `HY-Motion-1.0-Lite` (0.46B parameters), trained with large-scale motion pre-training, curated fine-tuning, and RLHF/reward-model reinforcement learning.
- Provides `local_infer.py` for CLI inference, `gradio_app.py` for interactive web demos, and `hymotion/` modules with `fbxsdkpy` integration for 3D animation workflows.
- Includes `ssae/` prompts and evaluation scripts for VLM-based Structured Semantic Alignment Evaluation (SSAE).

### Requirements

- A high-VRAM CUDA GPU and Python environment configured with `requirements.txt` (`torch==2.5.1`, `torchdiffeq`, `diffusers`, `transformers`, `bitsandbytes`, `fbxsdkpy==2020.1.post2`).
- Upstream lists minimum VRAM requirements of 26 GB for `HY-Motion-1.0` and 24 GB for `HY-Motion-1.0-Lite` (passing `--num_seeds=1` helps reduce peak VRAM usage).

### Limitations

- High GPU memory requirements (24–26 GB) limit direct local execution on lower-VRAM consumer cards.
- Distributed under a custom `License.txt` (`NOASSERTION` SPDX); review upstream terms before commercial deployment.

### Getting started

Clone the repository, install `requirements.txt`, download `HY-Motion-1.0` or `HY-Motion-1.0-Lite` checkpoints from Hugging Face (`tencent/HY-Motion-1.0`), and run `python3 local_infer.py --model_path ckpts/tencent/HY-Motion-1.0` (adding `--num_seeds=1` for lower VRAM) or `python3 gradio_app.py`.

### Review and sources

- Recent activity: [2026-11-13 · Commit c71ea6c](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/commit/c71ea6c694d8f221c742ff435d9447fa88f91707) (`Fix formatting in README_zh_cn.md for clarity`).
- Star snapshot: [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/HY-Motion-1.0) recorded 2931 stars at `2026-12-30T04:02:29.012194Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/README.md) · [README_zh_cn.md](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/README_zh_cn.md) · [requirements.txt](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/requirements.txt) · [local_infer.py](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/local_infer.py) · [gradio_app.py](https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/gradio_app.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:34.835736Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hy-motion-1-0",
    "name": "HY-Motion 1.0",
    "repository": "Tencent-Hunyuan/HY-Motion-1.0",
    "repo_node_id": "R_kgDOQwisYw",
    "category": "media",
    "summary": {
      "zh-CN": "腾讯混元十亿参数级 DiT 流匹配文本转 3D 人体骨骼动作生成模型（1.0B/0.46B），提供 local_infer.py、Gradio 界面与 FBX 动画管线支持。",
      "en": "Tencent Hunyuan billion-scale DiT and Flow Matching text-to-3D human motion generation models (1.0B and 0.46B) with local CLI inference, Gradio UI, and FBX skeletal animation support."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:34.835736Z",
        "en": "2026-12-30T04:02:34.835736Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 local_infer.py 与 gradio_app.py 推理入口，将自然语言动作指令合成为三维骨骼角色动画序列并支持语义对齐评测。",
        "en": "Exposes local_infer.py and gradio_app.py to synthesize skeleton-based 3D character animations directly from natural-language motion prompts."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/HY-Motion-1.0/commit/c71ea6c694d8f221c742ff435d9447fa88f91707",
        "occurred_at": "2026-11-13T08:51:07Z",
        "reviewed_at": "2026-12-30T04:02:34.835736Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 c71ea6c：整理并修正 README_zh_cn.md 排版格式。",
          "en": "Commit c71ea6c: Fix formatting in README_zh_cn.md for clarity."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/README.md"
      },
      {
        "title": "requirements.txt",
        "url": "https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/requirements.txt"
      },
      {
        "title": "local_infer.py",
        "url": "https://github.com/Tencent-Hunyuan/HY-Motion-1.0/blob/c71ea6c694d8f221c742ff435d9447fa88f91707/local_infer.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "python-sdk",
        "web-ui"
      ],
      "capabilities": [
        "text-to-3d-human-motion-generation",
        "flow-matching-dit-character-animation",
        "fbx-skeleton-animation-export",
        "semantic-motion-alignment-evaluation"
      ],
      "inputs": [
        "natural-language-prompt",
        "model-weights"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python3 local_infer.py --model_path ckpts/tencent/HY-Motion-1.0",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/HY-Motion-1.0",
    "repo_node_id": "R_kgDOQwisYw",
    "stargazers_count": 2931,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:29.012194Z",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/HY-Motion-1.0"
  }
}
```

</details>
