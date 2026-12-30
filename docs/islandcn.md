# islandcn

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[polishedsh/islandcn](https://github.com/polishedsh/islandcn)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development tools |
| 状态 / Status | 已收录 / Included |
| Star | 760 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-11-16T14:30:19.931551Z |
| 快照时间 / Snapshot fetched at | 2026-11-16T14:27:10.010Z |

## 中文

React 灵动岛组件，把上传进度、计时和播放状态集中显示在一个可展开的面板中。

仓库已从 `opencoredev/islandcn` 迁至 [polishedsh/islandcn](https://github.com/polishedsh/islandcn)。2026-12-30 核对[仓库信息](https://api.github.com/repos/polishedsh/islandcn)时，稳定 ID 未变，项目有 926 星。上表沿用 2026-11-16 的评估与 760 星快照，本次只更新使用说明和入口，保留历史收录资格。

### 接入 React 应用

1. 在项目目录运行 `npx shadcn@latest add https://islandcn.dev/r/island-core.json`，通过 shadcn 添加组件源码。
2. 在应用根部用 `<IslandProvider>` 包住 `<Island placement="viewport" />` 和应用内容。在子组件中调用 `const island = useIsland()`。
3. 以上传为例，调用 `island.start(...)`，传入活动 ID、标签及紧凑和展开两种视图。用返回的句柄调用 `update(...)` 刷新进度，完成后调用 `end()`。文件传输和进度数据由应用提供。详见[固定版本示例](https://github.com/polishedsh/islandcn/blob/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51/README.md)。

可在 `/playground` 预览预设、调整动画并复制代码。编码智能体还可通过[可选的 islandcn-skill](https://github.com/polishedsh/islandcn/blob/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51/docs/content/%28more%29/agent-skill.mdx)安装组件，把活动绑定到应用状态。

### 环境与限制

- 组件在浏览器中运行，支持多项活动、长按展开和减少动态效果。它是独立的 React 实现，与 Apple 无隶属关系，Dynamic Island 是 Apple 的商标。
- 本地开发站点用 `pnpm install` 和 `pnpm dev` 启动。仓库未附参考录屏，`/lab` 可回放内置动画，`/compare` 无法对照录屏，依赖录屏的测试会跳过。

### 来源与历史记录

词条来自逛逛GitHub 于 2026-11-16 发表的[《8 个开源工具速览》](https://www.woshipm.com/ai/6494405.html)，已核对署名正文。历史复核检查了 [2026-11-13 的实现提交](https://github.com/polishedsh/islandcn/commit/dfa6ad7a39750c822c7807fcd892e9394aa57318)及固定版本源码，确认包含活动存储、动画引擎、预设和组件。[2026-12-19 的提交](https://github.com/polishedsh/islandcn/commit/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51)修复了活动切换后残留的长按状态。本次核对文档与仓库信息，未安装或运行上游项目。

## English

A React component that shows upload progress, timers and playback status in one expandable Dynamic Island-style panel.

The repository moved from `opencoredev/islandcn` to [polishedsh/islandcn](https://github.com/polishedsh/islandcn). On 2026-12-30, the [GitHub API](https://api.github.com/repos/polishedsh/islandcn) showed the same repository ID and 926 stars. The table retains the original 2026-11-16 evaluation and 760-star snapshot. This update covers usage and links only. Admission remains historical.

### React integration

1. Run `npx shadcn@latest add https://islandcn.dev/r/island-core.json` in the project directory to add the component source through shadcn.
2. Wrap `<Island placement="viewport" />` and your app in `<IslandProvider>` near the root. Call `const island = useIsland()` in a child component.
3. For an upload, pass an ID, label, compact view and expanded view to `island.start(...)`. Call `update(...)` on the returned handle as progress changes and `end()` on completion. Your app handles the transfer and supplies progress values. See the [pinned example](https://github.com/polishedsh/islandcn/blob/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51/README.md).

Use `/playground` to preview presets, adjust motion and copy code. The optional [islandcn-skill](https://github.com/polishedsh/islandcn/blob/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51/docs/content/%28more%29/agent-skill.mdx) guides coding agents through installation and connects the display to application state.

### Requirements and limitations

- The browser component supports stacked activities, long presses and reduced motion. This independent React implementation has no affiliation with Apple, which owns the Dynamic Island trademark.
- Start the development site with `pnpm install` and `pnpm dev`. The repository omits the reference recordings. The built-in sequences still run in `/lab`, but `/compare` has no footage to display and the test that needs it is skipped.

### Sources and history

The original review verified the byline and text of [逛逛GitHub’s 2026-11-16 article](https://www.woshipm.com/ai/6494405.html). Inspection of the [2026-11-13 commit](https://github.com/polishedsh/islandcn/commit/dfa6ad7a39750c822c7807fcd892e9394aa57318) and pinned source confirmed the activity store, animation engine, presets and components. The [2026-12-19 commit](https://github.com/polishedsh/islandcn/commit/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51) cleared stale long presses when activities change. This update checked documentation and repository records without installing or running the project.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-16T14:30:19.931551Z",
  "eligibility": {
    "status": "eligible",
    "reasons": []
  },
  "metadata": {
    "schema_version": 1,
    "id": "islandcn",
    "name": "islandcn",
    "repository": "opencoredev/islandcn",
    "repo_node_id": "R_kgDOVtD-og",
    "category": "development",
    "summary": {
      "zh-CN": "React 灵动岛组件，把上传进度、计时和播放状态集中显示在一个可展开的面板中。",
      "en": "A React component that shows upload progress, timers and playback status in one expandable Dynamic Island-style panel."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-16T14:30:19.931551Z",
        "en": "2026-11-16T14:30:19.931551Z"
      },
      "verification_level": "docs"
    },
    "quality_review": {
      "basis": "虽不足 1000 Star，但活动状态和动画已有完整实现，并有安装入口、预设和可读 API 文档。",
      "rationale": "虽不足 1000 Star，但活动状态和动画已有完整实现，并有安装入口、预设和可读 API 文档。",
      "stars_are_advisory": true,
      "reviewed_at": "2026-11-16T14:30:19.931551Z"
    },
    "license_review": {
      "spdx": "MIT",
      "osi_approved": true,
      "license_sha256": "0fdb775e00e6fdde23984b4f1184cd13c34135caac1e714ad489141c239704bc",
      "source_url": "https://github.com/opencoredev/islandcn/blob/0011a41ea4882f3818caf35c98f3ee46b80c4a2c/LICENSE",
      "reviewed_at": "2026-11-16T14:30:19.931551Z",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "0011a41ea4882f3818caf35c98f3ee46b80c4a2c"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-11-13T11:50:49Z",
        "reviewed_at": "2026-11-16T14:30:19.931551Z",
        "url": "https://github.com/opencoredev/islandcn/commit/dfa6ad7a39750c822c7807fcd892e9394aa57318",
        "qualifies": true,
        "reason": {
          "zh-CN": "2026-11-13 首次公开活动状态存储、动画引擎、预设和组件实现。已核对提交文件及固定版本源码。",
          "en": "The 2026-11-13 implementation adds the activity store, animation engine, presets and components; commit files and pinned source were reviewed."
        },
        "reviewed_files": [
          "lib/island/README.md",
          "lib/island/choreography.ts",
          "lib/island/clock.ts",
          "lib/island/config.ts",
          "lib/island/context.ts",
          "lib/island/devtools.ts",
          "lib/island/frame.ts",
          "lib/island/geometry.ts",
          "lib/island/index.ts",
          "lib/island/island-root.tsx",
          "lib/island/layer.tsx",
          "lib/island/metrics.ts"
        ]
      }
    ],
    "sources": [
      {
        "url": "https://github.com/opencoredev/islandcn",
        "accessed_at": "2026-11-16T14:27:10.010Z",
        "supports": "Repository identity, Stars and public state."
      },
      {
        "url": "https://github.com/opencoredev/islandcn/blob/main/README.md",
        "accessed_at": "2026-11-16T14:30:19.931551Z",
        "supports": "Capabilities, requirements and limits."
      },
      {
        "url": "https://www.woshipm.com/ai/6494405.html",
        "published_date": "2026-11-16",
        "accessed_at": "2026-11-16T14:30:19.931551Z",
        "supports": "Author-published article body and account attribution."
      },
      {
        "url": "https://api.github.com/repos/polishedsh/islandcn",
        "accessed_at": "2026-12-30T02:51:20.807224Z",
        "supports": "Current repository name and unchanged node ID. Public, unarchived and enabled with 926 stars at this check."
      },
      {
        "url": "https://github.com/polishedsh/islandcn/blob/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51/README.md",
        "accessed_at": "2026-12-30T02:51:22.015812Z",
        "supports": "Installation, React API, playground and missing reference recordings."
      },
      {
        "url": "https://github.com/polishedsh/islandcn/commit/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51",
        "accessed_at": "2026-12-30T02:51:22.015812Z",
        "supports": "The main branch tip on 2026-12-30 fixed stale long presses when activities change."
      },
      {
        "url": "https://github.com/polishedsh/islandcn/blob/3803b0d8a7bceb065d0e3f3d4fbabe8e4eaada51/docs/content/%28more%29/agent-skill.mdx",
        "accessed_at": "2026-12-30T02:51:42.200847Z",
        "supports": "Optional coding agent instructions and registry item."
      }
    ],
    "discovery": {
      "account": "逛逛GitHub",
      "article_url": "https://www.woshipm.com/ai/6494405.html",
      "published_date": "2026-11-16",
      "body_verification": "author_published_article"
    },
    "current_repository": "polishedsh/islandcn",
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "agent-skill",
        "web-ui"
      ],
      "capabilities": [
        "react-activity-display",
        "stacked-activity-management",
        "motion-preset-preview",
        "component-installation-guidance"
      ],
      "inputs": [
        "source-code",
        "text"
      ],
      "outputs": [
        "browser-dom",
        "source-code"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [
        "requires-browser-runtime"
      ],
      "callable_entrypoint": "npx shadcn@latest add https://islandcn.dev/r/island-core.json"
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOVtD-og",
    "full_name": "opencoredev/islandcn",
    "stargazers_count": 760,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "license_sha256": "0fdb775e00e6fdde23984b4f1184cd13c34135caac1e714ad489141c239704bc",
    "last_success_at": "2026-11-16T14:27:10.010Z"
  }
}
```

</details>
