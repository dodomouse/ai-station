# Infinigen

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[princeton-vl/infinigen](https://github.com/princeton-vl/infinigen)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 7829 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

通过 `infinigen` 命令组合场景生成器和渲染器，批量制作视觉模型训练样本。保存种子与版本，方便复查某一次布景。

### 主要功能

可以单独生成材质和家具，也能布置房间。Cycles 渲染流程可附加深度和表面法线等标注。

### 环境要求

以下 2.0 预览版示例使用 uv 和 Python 3.11，底层使用 Blender。

### 使用限制

预览版只覆盖部分室内物体和简单布局，接口仍会变化。复现实验时应固定包版本。

### 开始使用

运行 `uv venv --python 3.11` 和 `uv pip install infinigen`。用 `uv run infinigen room_livingroom_rand render_cycles --seed 0` 渲染客厅，将种子改为 1 对比布局。

### 收录与来源

[2026-12-09 · Commit 3a33ea7](https://github.com/princeton-vl/infinigen/commit/3a33ea7191a9cece395eb572ee6136643b3c2a80) · 修正文档和启动检查。 [GitHub API](https://api.github.com/repos/princeton-vl/infinigen) 在 2026-12-29T07:19:33Z 记录了 7829 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/princeton-vl/infinigen/blob/3a33ea7191a9cece395eb572ee6136643b3c2a80/README.md) · [Infinigen 2.0 examples](https://github.com/princeton-vl/infinigen/blob/3a33ea7191a9cece395eb572ee6136643b3c2a80/docs/source/Infinigen2.md)

## English

Chain generators and renderers with the `infinigen` CLI to build training examples for vision models. Record the seed and version to revisit a layout.

### Features

Generate materials, furniture or room layouts. The Cycles workflow can produce matching depth and surface normal passes.

### Requirements

The 2.0 preview example below uses uv and Python 3.11. Generation relies on Blender.

### Limitations

The preview covers a subset of indoor objects and simple layouts. Pin the package version because interfaces can change.

### Getting started

Run `uv venv --python 3.11` and `uv pip install infinigen`. Render a living room with `uv run infinigen room_livingroom_rand render_cycles --seed 0`. Change the seed to 1 to compare layouts.

### Review and sources

[2026-12-09 · Commit 3a33ea7](https://github.com/princeton-vl/infinigen/commit/3a33ea7191a9cece395eb572ee6136643b3c2a80) · Corrected documentation and launcher checks. The [GitHub API](https://api.github.com/repos/princeton-vl/infinigen) snapshot at 2026-12-29T07:19:33Z recorded 7829 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/princeton-vl/infinigen/blob/3a33ea7191a9cece395eb572ee6136643b3c2a80/README.md) · [Infinigen 2.0 examples](https://github.com/princeton-vl/infinigen/blob/3a33ea7191a9cece395eb572ee6136643b3c2a80/docs/source/Infinigen2.md)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T07:23:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "infinigen",
    "name": "Infinigen",
    "repository": "princeton-vl/infinigen",
    "repo_node_id": "R_kgDOJwkQKA",
    "category": "media",
    "summary": {
      "zh-CN": "基于 Blender/Cycles 的程序化三维场景生成器（infinigen CLI），按随机种子生成室内材质布局并渲染 RGB、深度与表面法线样本。",
      "en": "Blender-backed procedural 3D generator and infinigen CLI creating seeded materials, furniture, and indoor rooms with matched RGB, depth, and normal passes for CV."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T07:23:28Z",
        "en": "2026-12-29T07:23:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 `infinigen` 命令组合场景生成器和渲染器，批量制作视觉模型训练样本。保存种子与版本，方便复查某一次布景。",
        "en": "Chain generators and renderers with the `infinigen` CLI to build training examples for vision models. Record the seed and version to revisit a layout."
      },
      "source_url": "https://github.com/princeton-vl/infinigen/blob/3a33ea7191a9cece395eb572ee6136643b3c2a80/docs/source/Infinigen2.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/princeton-vl/infinigen/commit/3a33ea7191a9cece395eb572ee6136643b3c2a80",
        "occurred_at": "2026-12-09T18:07:43Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修正文档和启动检查。",
          "en": "Corrected documentation and launcher checks."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/princeton-vl/infinigen/blob/3a33ea7191a9cece395eb572ee6136643b3c2a80/README.md"
      },
      {
        "title": "Infinigen 2.0 examples",
        "url": "https://github.com/princeton-vl/infinigen/blob/3a33ea7191a9cece395eb572ee6136643b3c2a80/docs/source/Infinigen2.md"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "procedural-3d-indoor-scene-generation",
        "seeded-reproducible-materials-furniture",
        "cycles-rgb-rendering",
        "depth-and-surface-normal-ground-truth"
      ],
      "inputs": [
        "json-yaml",
        "source-code"
      ],
      "outputs": [
        "3d-mesh-scene",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "uv run infinigen room_livingroom_rand render_cycles --seed 0",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "princeton-vl/infinigen",
    "repo_node_id": "R_kgDOJwkQKA",
    "stargazers_count": 7829,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:33Z",
    "source_url": "https://api.github.com/repos/princeton-vl/infinigen"
  }
}
```

</details>
