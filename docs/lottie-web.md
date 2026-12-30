# Lottie Web

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[airbnb/lottie-web](https://github.com/airbnb/lottie-web)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 33391 |
| 评估时间 / Evaluated at | 2026-12-25T07:11:55Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:09:05Z |

## 中文

在浏览器里播放 Lottie JSON 动画，支持按帧定位和分段播放，方便智能体检查视频合成效果。

第三方 motion-stack 技能指导智能体用 Lottie Web 的 SVG 渲染器把动画放入 HyperFrames 合成。播放器负责渲染和定位帧，动画数据由外部提供。

**环境要求** 需要浏览器、DOM 容器和动画 JSON。可以选择 SVG、Canvas 或 HTML 渲染器。

**使用限制** `path` 和 `animationData` 只能选一个。动画引用外部图片时，还要部署对应资源。

**开始使用** 运行 `npm install lottie-web`，导入 `lottie` 并指定页面元素 `container`。用 `const anim = lottie.loadAnimation({container, renderer: 'svg', path: 'data.json'})` 加载，再用 `anim.goToAndStop(12, true)` 检查指定帧。

**近期活动** [2026-12-21 · PR #3227](https://github.com/airbnb/lottie-web/pull/3227) 提议对没有路径的字体跳过加载探测。

## English

Play Lottie JSON in a browser and let agents inspect a video composition frame by frame or by segment.

The third-party motion-stack skill directs agents to use Lottie Web’s SVG renderer in HyperFrames compositions. The player renders and seeks through supplied animation data.

**Requirements** Provide a browser, a DOM container and Lottie JSON. Choose the SVG, Canvas or HTML renderer.

**Limitations** Supply either `path` or `animationData`. Deploy any external images referenced by the animation.

**Getting started** Run `npm install lottie-web`, import `lottie` and set `container` to a DOM element. Load the file with `const anim = lottie.loadAnimation({container, renderer: 'svg', path: 'data.json'})` and inspect a frame with `anim.goToAndStop(12, true)`.

**Recent activity** [2026-12-21 · PR #3227](https://github.com/airbnb/lottie-web/pull/3227) proposes skipping font loading probes for fonts without a path.

## Review evidence

2026-12-25 的 GitHub 快照记录了 33,391 Star，达到总量门槛。本次仅核对文档和仓库记录，未安装或运行上游项目。

The GitHub snapshot on 2026-12-25 recorded 33,391 stars, meeting the total-star threshold. This review covered documentation and repository records only. The software was not installed or run.

上文按 PR 创建时间记录活动，未核实合并状态。

The activity date records when the PR opened. Merge status was not checked.

- [官方说明 / Official README](https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/README.md)
- [仓库数据 / Repository metadata](https://api.github.com/repos/airbnb/lottie-web)
- [第三方智能体技能 / Third-party motion-stack skill](https://github.com/ANVEAI/motion-pack/blob/33f36b3f1a3c69a12352cf2a55e29b446cfeb991/skills/motion-stack/SKILL.md)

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
    "id": "lottie-web",
    "name": "Lottie Web",
    "repository": "airbnb/lottie-web",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTA4NTEzMA==",
    "category": "media",
    "summary": {
      "zh-CN": "在浏览器中以 SVG、Canvas 或 HTML 渲染 Lottie JSON 动画的 JS 库，支持按帧精确定位与分段播放以辅助视频合成检查。",
      "en": "JavaScript browser animation library (lottie-web) rendering Lottie JSON via SVG, Canvas, or HTML with frame-accurate seeking for web and agent video compositions."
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
        "zh-CN": "第三方 motion-stack 技能指导智能体用 Lottie Web 的 SVG 渲染器把动画放入 HyperFrames 合成。播放器负责渲染和定位帧，动画数据由外部提供。",
        "en": "The third-party motion-stack skill directs agents to use Lottie Web’s SVG renderer in HyperFrames compositions. The player renders and seeks through supplied animation data."
      },
      "source_url": "https://github.com/ANVEAI/motion-pack/blob/33f36b3f1a3c69a12352cf2a55e29b446cfeb991/skills/motion-stack/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/airbnb/lottie-web/pull/3227",
        "occurred_at": "2026-12-21T10:41:54Z",
        "reviewed_at": "2026-12-25T07:11:55Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #3227 提议对没有路径的字体跳过加载探测。",
          "en": "PR #3227 proposes skipping font loading probes for fonts without a path."
        }
      }
    ],
    "sources": [
      {
        "title": "官方说明 / Official README",
        "url": "https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/README.md"
      },
      {
        "title": "仓库数据 / Repository metadata",
        "url": "https://api.github.com/repos/airbnb/lottie-web"
      },
      {
        "title": "第三方智能体技能 / Third-party motion-stack skill",
        "url": "https://github.com/ANVEAI/motion-pack/blob/33f36b3f1a3c69a12352cf2a55e29b446cfeb991/skills/motion-stack/SKILL.md"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "lottie-json-playback",
        "svg-canvas-html-rendering",
        "frame-accurate-animation-seeking",
        "browser-motion-compositing"
      ],
      "inputs": [
        "json-yaml",
        "image"
      ],
      "outputs": [
        "svg-diagram",
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "lottie.loadAnimation",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "airbnb/lottie-web",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTA4NTEzMA==",
    "stargazers_count": 33391,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:09:05Z",
    "source_url": "https://api.github.com/repos/airbnb/lottie-web"
  }
}
```

</details>
