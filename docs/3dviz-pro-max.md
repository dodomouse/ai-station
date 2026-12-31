# 3dviz-pro-max

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1958 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:18Z |

## 中文

### 主要功能

用 Three.js 模板制作交互式三维演示，通过浏览器截图检查模型、光照和视角。

智能体可检索场景方案，复用相机和灯光配置，再检查实际渲染的画面。

### 环境与限制

示例使用 pnpm。自动截图需另装 Python 版 Playwright 和 Chromium。基础示例无需 Blender，部分高级烘焙流程需要它。

### 开始使用

将 `skills/3dviz-pro-max` 放入智能体的技能目录。在仓库 `examples` 目录依次运行 `pnpm install` 和 `pnpm dev`，访问 `http://localhost:4180/heart/` 检查示例。

[示例与用法](https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/skills/3dviz-pro-max/SKILL.md) · [README](https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 17 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/viettranx/3dviz-pro-max) 在 2026-12-31T02:10:18Z 记录了 1,958 Star，达到 1,000 Star 门槛。[2026-12-14 · Issue](https://github.com/viettranx/3dviz-pro-max/issues/6)在近三个日历月内。Issue #6 提议增加可选的 Sculta 建模支持。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Build interactive 3D demonstrations from Three.js templates and inspect models, lighting and camera angles in browser captures.

Agents can search scene recipes, reuse camera and lighting setups and inspect rendered frames.

### Requirements and limitations

Examples use pnpm. Automated capture requires Python Playwright and Chromium. Basic examples work without Blender, which some advanced baking workflows require.

### Getting started

Install `skills/3dviz-pro-max` in the agent’s skills directory. Run `pnpm install` and `pnpm dev` inside `examples`, then inspect `http://localhost:4180/heart/`.

[Usage reference](https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/skills/3dviz-pro-max/SKILL.md) · [README](https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/README.md)

### Review and sources

Listed as [item 17 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/viettranx/3dviz-pro-max) reported 1,958 stars at 2026-12-31T02:10:18Z, meeting the 1,000-star threshold. The [issue on 2026-12-14](https://github.com/viettranx/3dviz-pro-max/issues/6) falls within the three-month review window. Issue #6 proposed Sculta as an optional modeling backend. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T02:14:48Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "3dviz-pro-max",
    "name": "3dviz-pro-max",
    "repository": "viettranx/3dviz-pro-max",
    "repo_node_id": "R_kgDOUUPVHA",
    "category": "media",
    "summary": {
      "zh-CN": "用 Three.js 模板制作交互式三维演示，通过浏览器截图检查模型、光照和视角。",
      "en": "Build interactive 3D demonstrations from Three.js templates and inspect models, lighting and camera angles in browser captures."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T02:14:48Z",
        "en": "2026-12-31T02:14:48Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可检索场景方案，复用相机和灯光配置，再检查实际渲染的画面。",
        "en": "Agents can search scene recipes, reuse camera and lighting setups and inspect rendered frames."
      },
      "source_url": "https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/skills/3dviz-pro-max/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/viettranx/3dviz-pro-max/issues/6",
        "occurred_at": "2026-12-14T09:51:59Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #6 提议增加可选的 Sculta 建模支持。",
          "en": "Issue #6 proposed Sculta as an optional modeling backend."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/README.md"
      },
      {
        "title": "skills/3dviz-pro-max/SKILL.md",
        "url": "https://github.com/viettranx/3dviz-pro-max/blob/d077e0e68915c25be8e71d74684d3144fd1c2aca/skills/3dviz-pro-max/SKILL.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/viettranx/3dviz-pro-max"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #17",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "threejs-visualization",
        "interactive-3d",
        "scene-inspection"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code",
        "3d-mesh-scene",
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "skills/3dviz-pro-max/SKILL.md",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "viettranx/3dviz-pro-max",
    "stargazers_count": 1958,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/viettranx/3dviz-pro-max",
    "repo_node_id": "R_kgDOUUPVHA",
    "last_success_at": "2026-12-31T02:10:18Z"
  }
}
```

</details>
