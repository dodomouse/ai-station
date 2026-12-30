# Papercraft

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[xikhar/papercraft](https://github.com/xikhar/papercraft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5244 |
| 评估时间 / Evaluated at | 2026-12-25T07:11:55Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:09:04Z |

## 中文

让智能体用 Three.js 或 Canvas 制作立体纸艺场景，模拟纸片沿折痕立起的动画。

智能体可根据草图或文字选择纸片结构，编排折叠顺序、阴影和镜头运动，用同一场景输出静帧或视频。

**环境要求** 需使用支持 Agent Skills 的客户端。模板通过 HTTP 预览，自动截帧需要 Python、Playwright 和 Chrome。

**使用限制** 导出 MP4 还需 FFmpeg 和 ffprobe。示例场景用于演示，制作自己的场景时要替换 `scene.js`。

**开始使用** 运行 `npx skills add xikhar/papercraft`，请智能体制作一座从纸面立起的灯塔。先检查折叠起点和终点，再用 `capture.py` 导出。

**近期活动** [2026-12-20 · d47993e](https://github.com/xikhar/papercraft/commit/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b) 恢复了 Papertrails 参考素材，并更新了折叠示例。

## English

Build pop-up paper scenes with an agent using Three.js or Canvas and animate pieces folding up along creases.

An agent can use a sketch or prompt to choose paper structures, choreograph folds, shadows and camera moves, and render stills or video from one scene.

**Requirements** Use an Agent Skills client and serve the templates over HTTP. Automated capture requires Python, Playwright and Chrome.

**Limitations** MP4 export also needs FFmpeg and ffprobe. Replace the sample `scene.js` with your own scene.

**Getting started** Run `npx skills add xikhar/papercraft` and ask the agent to build a lighthouse that folds up from the page. Check both end poses before exporting with `capture.py`.

**Recent activity** [2026-12-20 · d47993e](https://github.com/xikhar/papercraft/commit/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b) The project restored Papertrails references and updated the fold demonstration.

## Review evidence

2026-12-25 的 GitHub 快照记录了 5,244 Star，达到总量门槛。本次仅核对文档和仓库记录，未安装或运行上游项目。

The GitHub snapshot on 2026-12-25 recorded 5,244 stars, meeting the total-star threshold. This review covered documentation and repository records only. The software was not installed or run.

- [官方说明 / Official README](https://github.com/xikhar/papercraft/blob/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/README.md)
- [仓库数据 / Repository metadata](https://api.github.com/repos/xikhar/papercraft)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:11:55Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "papercraft",
    "name": "Papercraft",
    "repository": "xikhar/papercraft",
    "repo_node_id": "R_kgDOV2HsVw",
    "category": "media",
    "summary": {
      "zh-CN": "面向编程智能体的立体纸艺动画技能与截帧导出脚本，用 Three.js 或 Canvas 模拟纸片沿折痕立起并导出静帧或 MP4 视频。",
      "en": "Agent Skill and Playwright/FFmpeg capture pipeline (xikhar/papercraft) for building and rendering animated 3D pop-up paper-folding scenes in Three.js or Canvas."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:11:55Z",
        "en": "2026-12-25T07:11:55Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可根据草图或文字选择纸片结构，编排折叠顺序、阴影和镜头运动，用同一场景输出静帧或视频。",
        "en": "An agent can use a sketch or prompt to choose paper structures, choreograph folds, shadows and camera moves, and render stills or video from one scene."
      },
      "source_url": "https://github.com/xikhar/papercraft/blob/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/xikhar/papercraft/commit/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b",
        "occurred_at": "2026-12-20T03:04:56Z",
        "reviewed_at": "2026-12-25T07:11:55Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "恢复了 Papertrails 参考素材，并更新了折叠示例。",
          "en": "The project restored Papertrails references and updated the fold demonstration."
        }
      }
    ],
    "sources": [
      {
        "title": "官方说明 / Official README",
        "url": "https://github.com/xikhar/papercraft/blob/d47993ebd53cb26e9ea9ad8af4a145ef8bfe033b/README.md"
      },
      {
        "title": "仓库数据 / Repository metadata",
        "url": "https://api.github.com/repos/xikhar/papercraft"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "threejs-popup-papercraft-animation",
        "crease-folding-choreography",
        "playwright-ffmpeg-video-capture",
        "sketch-to-3d-paper-scene"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "source-code"
      ],
      "outputs": [
        "html-css",
        "image",
        "video"
      ],
      "platforms": [
        "cross-platform",
        "browser",
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "npx skills add xikhar/papercraft",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "xikhar/papercraft",
    "repo_node_id": "R_kgDOV2HsVw",
    "stargazers_count": 5244,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:09:04Z",
    "source_url": "https://api.github.com/repos/xikhar/papercraft"
  }
}
```

</details>
