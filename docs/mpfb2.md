# MPFB

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[makehumancommunity/mpfb2](https://github.com/makehumancommunity/mpfb2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1030 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

智能体可在 Blender 中调用 `bpy.ops.mpfb.create_human()`，为分镜预演生成角色模型，用来检查人物与布景的比例。

### 主要功能

可配置体型、肌肉量和模型比例，生成后还可在建模面板调整外形。

### 环境要求

MPFB 2.x 需要 Blender 4.2 或更高版本，并需启用插件。

### 使用限制

Create human 生成基础网格。要让角色表演，还需单独处理骨骼绑定和动作。

### 开始使用

按上游快速入门指南安装插件，设置角色比例并点击 Create human。检查生成的网格与场景尺寸是否匹配，调整后保存为 `.blend` 文件。

### 收录与来源

[2026-12-20 · Commit 30c159e](https://github.com/makehumancommunity/mpfb2/commit/30c159e4632ce72a6c0c6ec9650987cf432608cc) · 合并 PR #494，修复恢复默认材质时的问题。 [GitHub API](https://api.github.com/repos/makehumancommunity/mpfb2) 在 2026-12-29T07:19:37Z 记录了 1030 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/README.md) · [Create human operator](https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/src/mpfb/ui/new_human/newhuman/operators/createhuman.py)

## English

An agent can call `bpy.ops.mpfb.create_human()` in Blender to generate a character mesh and check its scale against the set during shot planning.

### Features

Set body shape, muscularity and scale, then refine the result in the modeling panel.

### Requirements

MPFB 2.x requires Blender 4.2 or later with the add-on enabled.

### Limitations

Create human produces a base mesh. Animating the character requires separate rigging and motion work.

### Getting started

Install the add-on using the upstream quick start, set the character scale and click Create human. Check the mesh against the scene dimensions, refine it and save the `.blend` file.

### Review and sources

[2026-12-20 · Commit 30c159e](https://github.com/makehumancommunity/mpfb2/commit/30c159e4632ce72a6c0c6ec9650987cf432608cc) · Merged PR #494 to fix default material restoration. The [GitHub API](https://api.github.com/repos/makehumancommunity/mpfb2) snapshot at 2026-12-29T07:19:37Z recorded 1030 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/README.md) · [Create human operator](https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/src/mpfb/ui/new_human/newhuman/operators/createhuman.py)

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
    "id": "mpfb2",
    "name": "MPFB",
    "repository": "makehumancommunity/mpfb2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzY1ODYzNzY=",
    "category": "media",
    "summary": {
      "zh-CN": "面向 Blender 4.2+ 的角色建模插件与 Python 算子，可按体型、肌肉量与场景比例生成可编辑的人体基础三维网格模型。",
      "en": "Blender 4.2+ add-on and Python operator (bpy.ops.mpfb.create_human) generating editable parametric 3D human base meshes with adjustable proportions and scene scale."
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
        "zh-CN": "智能体可在 Blender 中调用 `bpy.ops.mpfb.create_human()`，为分镜预演生成角色模型，用来检查人物与布景的比例。",
        "en": "An agent can call `bpy.ops.mpfb.create_human()` in Blender to generate a character mesh and check its scale against the set during shot planning."
      },
      "source_url": "https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/src/mpfb/ui/new_human/newhuman/operators/createhuman.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/makehumancommunity/mpfb2/commit/30c159e4632ce72a6c0c6ec9650987cf432608cc",
        "occurred_at": "2026-12-20T16:41:15Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并 PR #494，修复恢复默认材质时的问题。",
          "en": "Merged PR #494 to fix default material restoration."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/README.md"
      },
      {
        "title": "Create human operator",
        "url": "https://github.com/makehumancommunity/mpfb2/blob/30c159e4632ce72a6c0c6ec9650987cf432608cc/src/mpfb/ui/new_human/newhuman/operators/createhuman.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "blender-addon",
        "python-sdk"
      ],
      "capabilities": [
        "parametric-3d-human-mesh-generation",
        "body-proportion-scale-adjustment",
        "blender-character-blocking"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "bpy.ops.mpfb.create_human()",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "makehumancommunity/mpfb2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzY1ODYzNzY=",
    "stargazers_count": 1030,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:37Z",
    "source_url": "https://api.github.com/repos/makehumancommunity/mpfb2"
  }
}
```

</details>
