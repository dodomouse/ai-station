# Hunyuan3D-2.1

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4982 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

从参考图生成三维网格，随后为几何模型生成基于物理的材质贴图。

### 环境要求

示例环境为 Python, PyTorch 2.5.1, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef/README.md)。

### 使用限制

形状模型只输出几何体，纹理阶段还需编译光栅化器与网格绘制组件。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef/README.md#L143)，按示例准备输入和参数。入口为 `Hunyuan3DDiTFlowMatchingPipeline.from_pretrained`。
2. 查看样例场景的坐标方向、比例与遮挡区域，再导入后续工具。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-2.1)于 2026-12-30T14:29:14Z 记录 4982 Star，达到 1,000 Star 的收录门槛。[2026-12-22 的提交](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/commit/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate a mesh from a reference image and apply physically based material maps in a second stage.

### Requirements

The example uses Python, PyTorch 2.5.1, CUDA. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef/README.md) for setup details.

### Limitations

The shape pipeline produces geometry. Texturing also requires building the rasterizer and mesh painter.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef/README.md#L143) to prepare the inputs and arguments for `Hunyuan3DDiTFlowMatchingPipeline.from_pretrained`.
2. Inspect orientation, scale and occlusions in the sample scene before exporting to another tool.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-2.1) snapshot at 2026-12-30T14:29:14Z recorded 4982 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-22](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/commit/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hunyuan3d-2-1",
    "name": "Hunyuan3D-2.1",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/Hunyuan3D-2.1",
    "repo_node_id": "R_kgDOO7KsDw",
    "category": "media",
    "summary": {
      "zh-CN": "从参考图生成三维网格，随后为几何模型生成基于物理的材质贴图。",
      "en": "Generate a mesh from a reference image and apply physically based material maps in a second stage."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从参考图生成三维网格，随后为几何模型生成基于物理的材质贴图。",
        "en": "Generate a mesh from a reference image and apply physically based material maps in a second stage."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef/README.md#L143"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/commit/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef",
        "occurred_at": "2026-12-22T04:03:39Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/cb8965df64dd1b462fd77cbe86d7728e6b2e23ef/README.md#L143"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-2.1"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "image-to-mesh",
        "pbr-texturing"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "Hunyuan3DDiTFlowMatchingPipeline.from_pretrained",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/Hunyuan3D-2.1",
    "stargazers_count": 4982,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/Hunyuan3D-2.1",
    "repo_node_id": "R_kgDOO7KsDw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
