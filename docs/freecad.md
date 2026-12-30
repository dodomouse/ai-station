# FreeCAD

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 37122 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

FreeCAD 是通用的开源参数化三维 CAD 建模软件，内置完整的 Python 脚本接口；智能体可调用 `import Part` 与 `Part.makeBox` 等 API 生成机械零件、外壳或支架实体，联动参数重算并导出二维工程图。

### 主要功能

用约束草图构建三维零件，修改建模历史中的尺寸后重新计算模型，再从三维模型生成二维图纸。

### 环境要求

Windows、macOS 和 Linux 均提供安装包。示例在 FreeCAD 内置 Python 控制台运行。

### 使用限制

直接创建的长方体没有草图约束。需要后续联动调整尺寸时，应建立参数化特征。

### 开始使用

在控制台执行 `import Part`，再执行 `Part.show(Part.makeBox(60, 40, 3))`。切换到适合窗口的视图，检查板状实体并保存文档。

### 收录与来源

[2026-12-28 · Commit 24a8b59](https://github.com/FreeCAD/FreeCAD/commit/24a8b598b0ec3fc348c7e2e300f39983e85a00d7) · 修正 SVG 导入流程，遇到无效椭圆时继续处理后续图形。 [GitHub API](https://api.github.com/repos/FreeCAD/FreeCAD) 在 2026-12-29T08:40:51Z 记录了 37122 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/FreeCAD/FreeCAD/blob/24a8b598b0ec3fc348c7e2e300f39983e85a00d7/README.md) · [Part Python API](https://github.com/FreeCAD/FreeCAD/blob/24a8b598b0ec3fc348c7e2e300f39983e85a00d7/src/Mod/Part/App/AppPartPy.cpp)

## English

FreeCAD is a general-purpose open-source parametric 3D CAD modeler with full Python scripting; an agent can call `import Part` and `Part.makeBox` to generate mechanical parts, enclosures, or hardware brackets, recompute dimensions, and derive 2D technical drawings.

### Features

Build parts from constrained sketches, recompute after editing dimensions in the model history and derive 2D drawings from the result.

### Requirements

Packages are available for Windows, macOS and Linux. Run the example in FreeCAD’s Python console.

### Limitations

A directly constructed box has no sketch constraints. Use parametric features for linked dimensional changes.

### Getting started

Enter `import Part` followed by `Part.show(Part.makeBox(60, 40, 3))`. Fit the view, inspect the plate and save the document.

### Review and sources

[2026-12-28 · Commit 24a8b59](https://github.com/FreeCAD/FreeCAD/commit/24a8b598b0ec3fc348c7e2e300f39983e85a00d7) · Updated SVG import to continue past ellipses with invalid radii. The [GitHub API](https://api.github.com/repos/FreeCAD/FreeCAD) snapshot at 2026-12-29T08:40:51Z recorded 37122 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/FreeCAD/FreeCAD/blob/24a8b598b0ec3fc348c7e2e300f39983e85a00d7/README.md) · [Part Python API](https://github.com/FreeCAD/FreeCAD/blob/24a8b598b0ec3fc348c7e2e300f39983e85a00d7/src/Mod/Part/App/AppPartPy.cpp)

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
    "id": "freecad",
    "name": "FreeCAD",
    "repository": "FreeCAD/FreeCAD",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NzM2MDgw",
    "category": "development",
    "summary": {
      "zh-CN": "通用开源参数化三维 CAD 建模工具，提供桌面端与 Python 脚本接口（Part API），支持草图约束建模、机械零件与外壳设计及二维工程图生成。",
      "en": "General-purpose open-source parametric 3D CAD modeler with Python scripting (Part API) for constrained sketches, mechanical parts, assemblies, and 2D technical drawings."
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
        "zh-CN": "智能体可用 FreeCAD 的 Python 接口 `Part.makeBox` 创建支架毛坯，快速比较不同尺寸的实体。",
        "en": "An agent can use FreeCAD’s Python function `Part.makeBox` to create bracket blanks and compare alternative dimensions."
      },
      "source_url": "https://github.com/FreeCAD/FreeCAD/blob/24a8b598b0ec3fc348c7e2e300f39983e85a00d7/src/Mod/Part/App/AppPartPy.cpp"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/FreeCAD/FreeCAD/commit/24a8b598b0ec3fc348c7e2e300f39983e85a00d7",
        "occurred_at": "2026-12-28T23:44:16Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修正 SVG 导入流程，遇到无效椭圆时继续处理后续图形。",
          "en": "Updated SVG import to continue past ellipses with invalid radii."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/FreeCAD/FreeCAD/blob/24a8b598b0ec3fc348c7e2e300f39983e85a00d7/README.md"
      },
      {
        "title": "Part Python API",
        "url": "https://github.com/FreeCAD/FreeCAD/blob/24a8b598b0ec3fc348c7e2e300f39983e85a00d7/src/Mod/Part/App/AppPartPy.cpp"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "desktop-app",
        "python-sdk"
      ],
      "capabilities": [
        "parametric-3d-cad-modeling",
        "python-scripted-solid-geometry",
        "constrained-2d-sketching",
        "technical-drawing-generation",
        "svg-geometry-import"
      ],
      "inputs": [
        "source-code",
        "cad-step-pcb",
        "svg-diagram"
      ],
      "outputs": [
        "cad-step-pcb",
        "3d-mesh-scene",
        "svg-diagram"
      ],
      "platforms": [
        "cross-platform",
        "windows",
        "macos",
        "linux"
      ],
      "callable_entrypoint": "Part.show(Part.makeBox(60, 40, 3))",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "FreeCAD/FreeCAD",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NzM2MDgw",
    "stargazers_count": 37122,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:51Z",
    "source_url": "https://api.github.com/repos/FreeCAD/FreeCAD"
  }
}
```

</details>
