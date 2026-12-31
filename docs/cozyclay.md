# CozyClay

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[HaD0Yun/CozyClay](https://github.com/HaD0Yun/CozyClay)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1845 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:18Z |

## 中文

### 主要功能

在浏览器中搭建 Three.js 场景，摆放角色、规划镜头并导出 MP4 参考视频。

智能体可通过 MCP 或命令行调整物体和镜头。编辑器单独保存手动调整，方便后续修改场景代码。

### 环境与限制

需要 Node.js 22.19+ 和 Chromium 浏览器。场景代码会在浏览器内执行，只打开可信文件。

### 开始使用

在项目目录运行 `npx cozyclay@4`，打开 `scene/content.js` 或内置示例。调整相机路径，预览后导出时间线。

[示例与用法](https://github.com/HaD0Yun/CozyClay/blob/5c3e53aad36bde748fc885bb42b2d33cabc4d626/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 16 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/HaD0Yun/CozyClay) 在 2026-12-31T02:10:18Z 记录了 1,845 Star，达到 1,000 Star 门槛。[2026-12-30 · 提交](https://github.com/HaD0Yun/CozyClay/commit/5c3e53aad36bde748fc885bb42b2d33cabc4d626)在近三个日历月内。合并了 4.0.1 版本的发布分支。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Stage Three.js scenes in a browser, pose characters, plan camera moves and export MP4 reference videos.

Agents can move objects and set shots over MCP or the CLI. The editor stores manual adjustments separately so they survive code changes.

### Requirements and limitations

Use Node.js 22.19+ and a Chromium browser. Open only trusted scenes because their code runs in the browser.

### Getting started

Run `npx cozyclay@4` in the project directory to open `scene/content.js` or the bundled example. Adjust the camera path, preview the shots and export the timeline.

[Usage reference](https://github.com/HaD0Yun/CozyClay/blob/5c3e53aad36bde748fc885bb42b2d33cabc4d626/README.md)

### Review and sources

Listed as [item 16 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/HaD0Yun/CozyClay) reported 1,845 stars at 2026-12-31T02:10:18Z, meeting the 1,000-star threshold. The [commit on 2026-12-30](https://github.com/HaD0Yun/CozyClay/commit/5c3e53aad36bde748fc885bb42b2d33cabc4d626) falls within the three-month review window. This merge incorporated the 4.0.1 release branch. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "cozyclay",
    "name": "CozyClay",
    "repository": "HaD0Yun/CozyClay",
    "repo_node_id": "R_kgDOTmctAg",
    "category": "media",
    "summary": {
      "zh-CN": "在浏览器中搭建 Three.js 场景，摆放角色、规划镜头并导出 MP4 参考视频。",
      "en": "Stage Three.js scenes in a browser, pose characters, plan camera moves and export MP4 reference videos."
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
        "zh-CN": "智能体可通过 MCP 或命令行调整物体和镜头。编辑器单独保存手动调整，方便后续修改场景代码。",
        "en": "Agents can move objects and set shots over MCP or the CLI. The editor stores manual adjustments separately so they survive code changes."
      },
      "source_url": "https://github.com/HaD0Yun/CozyClay/blob/5c3e53aad36bde748fc885bb42b2d33cabc4d626/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/HaD0Yun/CozyClay/commit/5c3e53aad36bde748fc885bb42b2d33cabc4d626",
        "occurred_at": "2026-12-30T12:21:31Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并了 4.0.1 版本的发布分支。",
          "en": "This merge incorporated the 4.0.1 release branch."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/HaD0Yun/CozyClay/blob/5c3e53aad36bde748fc885bb42b2d33cabc4d626/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/HaD0Yun/CozyClay"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #16",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "web-ui",
        "mcp-server"
      ],
      "capabilities": [
        "threejs-scene-editing",
        "camera-animation",
        "video-export"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code"
      ],
      "outputs": [
        "3d-mesh-scene",
        "source-code",
        "video"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx cozyclay@4",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "HaD0Yun/CozyClay",
    "stargazers_count": 1845,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/HaD0Yun/CozyClay",
    "repo_node_id": "R_kgDOTmctAg",
    "last_success_at": "2026-12-31T02:10:18Z"
  }
}
```

</details>
