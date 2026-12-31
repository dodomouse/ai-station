# Lenis

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[darkroomengineering/lenis](https://github.com/darkroomengineering/lenis)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 18110 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:10Z |

## 中文

### 主要功能

为网页添加平滑滚动，让视差动画和 WebGL 场景随滚动位置同步变化。

智能体可订阅 `scroll` 事件，在同一帧调用 `ScrollTrigger.update`，使 GSAP 动画跟随页面滚动。

### 环境与限制

需要现代浏览器。如果由 GSAP 的计时器调用 `lenis.raf`，应关闭 `autoRaf`，避免每帧推进两次。

### 开始使用

运行 `npm i lenis`，在客户端入口加入 `import Lenis from 'lenis'` 和 `import 'lenis/dist/lenis.css'`。执行 `const lenis = new Lenis({ autoRaf: true })`，在长页面上滚动检查效果。

[示例与用法](https://github.com/darkroomengineering/lenis/blob/a115fba97712b40b7ec650fbbefb4883101a9341/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 10 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/darkroomengineering/lenis) 在 2026-12-31T05:17:10Z 记录了 18,110 Star，达到 1,000 Star 门槛。[2026-12-29 · 提交](https://github.com/darkroomengineering/lenis/commit/a115fba97712b40b7ec650fbbefb4883101a9341)在近三个日历月内。该提交修复了自定义滚动容器内吸附点的位置测量。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Add smooth scrolling to a website and synchronize parallax effects and WebGL scenes with scroll position.

An agent can subscribe to `scroll` and call `ScrollTrigger.update` in the same frame to keep GSAP animations in sync.

### Requirements and limitations

Use a modern browser. Disable `autoRaf` when driving `lenis.raf` with the GSAP ticker to prevent two updates per frame.

### Getting started

Run `npm i lenis`. Add `import Lenis from 'lenis'` and `import 'lenis/dist/lenis.css'` to the client entry file. Initialize `const lenis = new Lenis({ autoRaf: true })` and scroll through a long page to test the result.

[Usage reference](https://github.com/darkroomengineering/lenis/blob/a115fba97712b40b7ec650fbbefb4883101a9341/README.md)

### Review and sources

Listed as [item 10 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/darkroomengineering/lenis) reported 18,110 stars at 2026-12-31T05:17:10Z, meeting the 1,000-star threshold. The [commit on 2026-12-29](https://github.com/darkroomengineering/lenis/commit/a115fba97712b40b7ec650fbbefb4883101a9341) falls within the three-month review window. The commit fixed snap point measurements inside custom scroll wrappers. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:19:10Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "lenis",
    "name": "Lenis",
    "repository": "darkroomengineering/lenis",
    "repo_node_id": "R_kgDOG4govA",
    "category": "development",
    "summary": {
      "zh-CN": "为网页添加平滑滚动，让视差动画和 WebGL 场景随滚动位置同步变化。",
      "en": "Add smooth scrolling to a website and synchronize parallax effects and WebGL scenes with scroll position."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:19:10Z",
        "en": "2026-12-31T05:19:10Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可订阅 `scroll` 事件，在同一帧调用 `ScrollTrigger.update`，使 GSAP 动画跟随页面滚动。",
        "en": "An agent can subscribe to `scroll` and call `ScrollTrigger.update` in the same frame to keep GSAP animations in sync."
      },
      "source_url": "https://github.com/darkroomengineering/lenis/blob/a115fba97712b40b7ec650fbbefb4883101a9341/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/darkroomengineering/lenis/commit/a115fba97712b40b7ec650fbbefb4883101a9341",
        "occurred_at": "2026-12-29T18:27:04Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交修复了自定义滚动容器内吸附点的位置测量。",
          "en": "The commit fixed snap point measurements inside custom scroll wrappers."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/darkroomengineering/lenis/blob/a115fba97712b40b7ec650fbbefb4883101a9341/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/darkroomengineering/lenis"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #10",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "smooth-scrolling",
        "scroll-animation",
        "parallax"
      ],
      "inputs": [
        "source-code",
        "html-css"
      ],
      "outputs": [
        "source-code",
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "new Lenis({ autoRaf: true })",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "darkroomengineering/lenis",
    "stargazers_count": 18110,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/darkroomengineering/lenis",
    "repo_node_id": "R_kgDOG4govA",
    "last_success_at": "2026-12-31T05:17:10Z"
  }
}
```

</details>
