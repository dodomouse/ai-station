# UniRig

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3056 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:34.835782Z |

## 中文

UniRig 是清华大学与 Tripo 联合开源的统一三维模型自动绑骨与蒙皮框架（SIGGRAPH 2025），利用自回归骨骼树生成与骨骼-顶点交叉注意力机制，为人物、动物及通用三维网格资产自动预测拓扑合法的骨骼层级与逐顶点蒙皮权重。

### 主要功能

- **自动骨骼层级预测**：通过 Skeleton Tree Tokenization 将骨骼树编码为序列，由自回归 Transformer 预测拓扑有效的三维骨骼结构。
- **自动蒙皮权重预测**：基于 Bone-Point Cross Attention 结合预测骨骼与输入三维网格几何，自动计算逐顶点蒙皮权重，可直接配合关键帧动画驱动角色与物体。
- 仓库提供 `run.py`、`launch/`、`configs/`、`blender/` 与 `examples/` 目录，支持结合 Blender Python（`bpy==4.2`）与 Hugging Face 预训练权重（`VAST-AI/UniRig`）执行三维资产自动绑定。

### 环境要求

- 需要支持 CUDA 与 `flash_attn` 的 GPU 环境、PyTorch Lightning，以及与 `bpy==4.2` 兼容的 Python 版本，按 `requirements.txt` 安装 `transformers==4.51.3`、`trimesh`、`open3d` 等依赖。
- 推理前需从 Hugging Face 下载 `VAST-AI/UniRig` 预训练模型权重。

### 使用限制

- 根据本次复核的上游 README，骨骼层级生成与蒙皮权重预测已开放，而用于物理次级运动的骨骼刚度等属性预测仍标记为“Coming Soon”。
- 依赖 `flash_attn` 与 `bpy==4.2`，在无 NVIDIA GPU 或 Python 版本与 `bpy` 轮子不匹配的环境中无法直接运行。

### 开始使用

克隆仓库并在匹配的 CUDA + Python 环境中执行 `pip install -r requirements.txt`，下载 `VAST-AI/UniRig` 权重后，运行上游推理脚本（如 `bash launch/inference/generate_skeleton.sh --input examples/giraffe.glb --output results/giraffe_skeleton.fbx`）或通过带 `--task` 配置的 `run.py` 对 `examples/` 中的三维网格运行骨骼与蒙皮预测。

### 收录与来源

- 近期活动：[2026-11-14 · Issue #31](https://github.com/VAST-AI-Research/UniRig/issues/31) 在评估窗口内有更新记录。
- Star 快照：[GitHub API](https://api.github.com/repos/VAST-AI-Research/UniRig) 于 `2026-12-30T04:02:29.012194Z` 记录 3056 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/README.md) · [requirements.txt](https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/requirements.txt) · [run.py](https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/run.py)

## English

UniRig is the official SIGGRAPH 2025 framework by Tsinghua University and Tripo for unified automatic 3D asset rigging, predicting topologically valid skeleton hierarchies and per-vertex skinning weights across humanoids, animals, and arbitrary 3D meshes.

### Features

- **Autoregressive skeleton generation**: Uses Skeleton Tree Tokenization and a GPT-style transformer to predict valid 3D bone hierarchies across diverse object categories.
- **Per-vertex skinning prediction**: Applies Bone-Point Cross Attention over the predicted skeleton and input mesh geometry to assign skinning weights ready for keyframe animation.
- Ships with `run.py`, `launch/`, `configs/`, `blender/`, and `examples/` integrating `bpy==4.2`, `trimesh`, `open3d`, and Hugging Face checkpoints (`VAST-AI/UniRig`).

### Requirements

- A CUDA GPU environment supporting `flash_attn`, PyTorch Lightning, and a Python version compatible with `bpy==4.2`, installed via `requirements.txt`.
- Pretrained model weights downloaded from Hugging Face (`VAST-AI/UniRig`).

### Limitations

- In the reviewed README, automated skeleton and skinning prediction are released, whereas physics bone-attribute prediction (e.g., stiffness for secondary motion) is still marked "Coming Soon".
- Hard dependencies on `flash_attn` and `bpy==4.2` restrict out-of-the-box execution to supported CUDA GPU and Python versions.

### Getting started

Clone the repository, install dependencies from `requirements.txt` in a compatible CUDA Python environment, download the `VAST-AI/UniRig` checkpoints, and run skeleton and skinning inference via `bash launch/inference/generate_skeleton.sh --input examples/giraffe.glb --output results/giraffe_skeleton.fbx` (or `run.py` with the corresponding `--task` configuration under `configs/` and `launch/`).

### Review and sources

- Recent activity: [2026-11-14 · Issue #31](https://github.com/VAST-AI-Research/UniRig/issues/31) recorded activity within the three-month review window.
- Star snapshot: [GitHub API](https://api.github.com/repos/VAST-AI-Research/UniRig) recorded 3056 stars at `2026-12-30T04:02:29.012194Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/README.md) · [requirements.txt](https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/requirements.txt) · [run.py](https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/run.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:34.835782Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unirig",
    "name": "UniRig",
    "repository": "VAST-AI-Research/UniRig",
    "repo_node_id": "R_kgDOOWCkyg",
    "category": "media",
    "summary": {
      "zh-CN": "统一三维网格自动绑骨与蒙皮框架（SIGGRAPH 2025），通过自回归骨骼树生成与骨骼-顶点交叉注意力为人物、动物及通用 3D 资产预测骨骼与蒙皮权重。",
      "en": "Unified autoregressive 3D model rigging framework (SIGGRAPH 2025) that automatically predicts skeleton hierarchies and per-vertex skinning weights for human, animal, and general 3D meshes."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:34.835782Z",
        "en": "2026-12-30T04:02:34.835782Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "可将静态生成的三维网格资产自动完成骨骼树构建与顶点蒙皮权重绑定，衔接文生 3D/图生 3D 到角色动画管线。",
        "en": "Automates skeleton prediction and skinning weight assignment for static 3D meshes, bridging generative 3D asset creation and character animation pipelines."
      },
      "source_url": "https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/VAST-AI-Research/UniRig/issues/31",
        "occurred_at": "2026-11-14T21:12:44Z",
        "reviewed_at": "2026-12-30T04:02:34.835782Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #31 在近三个月评估窗口内（2026-11-14）有更新活动记录；仅用于证明仓库活跃度，不代表问题已修复。",
          "en": "Issue #31 recorded activity within the three-month review window on 2026-11-14; establishes repository activity only, not a resolved issue."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/README.md"
      },
      {
        "title": "requirements.txt",
        "url": "https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/requirements.txt"
      },
      {
        "title": "run.py",
        "url": "https://github.com/VAST-AI-Research/UniRig/blob/6793c6640ff01c8fb389f3993434124bb43d2933/run.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "automatic-3d-mesh-skeleton-rigging",
        "autoregressive-skeleton-tree-generation",
        "per-vertex-skinning-weight-prediction",
        "blender-bpy-rigging-pipeline"
      ],
      "inputs": [
        "3d-mesh-scene",
        "model-weights"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "bash launch/inference/generate_skeleton.sh --input examples/giraffe.glb --output results/giraffe_skeleton.fbx",
      "constraints": [
        "requires-gpu",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "VAST-AI-Research/UniRig",
    "repo_node_id": "R_kgDOOWCkyg",
    "stargazers_count": 3056,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:29.012194Z",
    "source_url": "https://api.github.com/repos/VAST-AI-Research/UniRig"
  }
}
```

</details>
