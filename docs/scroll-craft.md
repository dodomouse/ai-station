# scroll-craft

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6828 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:14Z |

## 中文

### 主要功能

用现有照片和视频制作随滚动播放的网页，并检查移动端和减少动态效果模式。

智能体按技能说明处理视频、编排滚动节点并在浏览器中检查渲染后的 HTML。

### 环境与限制

需要 Node.js 18+、完整的 FFmpeg、Chrome 和 playwright-core。上游仅在 Windows 实测。自备素材无需生成服务密钥。

### 开始使用

把整个 `plugins/nateherk-design/skills/scroll-craft` 复制到项目的 `.agents/skills/`。在技能目录运行 `node scripts/doctor.mjs`，再让 Codex 用一段本地视频做滚动首屏。

[示例与用法](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/SKILL.md) · [README](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 5 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/nateherkai/scroll-craft) 在 2026-12-31T02:10:14Z 记录了 6,828 Star，达到 1,000 Star 门槛。[2026-09-30 · 提交](https://github.com/nateherkai/scroll-craft/commit/75d81f74e83692add18cd7a8a8e078b8a887a579)在近三个日历月内。0.3.1 调整了本地服务和 Windows 支持。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Build scroll-driven pages from photos and video and check mobile and reduced-motion layouts.

The skill guides an agent through video preparation, scroll timing and visual inspection of the rendered HTML.

### Requirements and limitations

Use Node.js 18+, full FFmpeg, Chrome and playwright-core. Upstream reports tests only on Windows. Supplied assets need no generation key.

### Getting started

Copy the entire `plugins/nateherk-design/skills/scroll-craft` folder into `.agents/skills/`. Run `node scripts/doctor.mjs` inside the skill and ask Codex to build a scrolling hero from a local clip.

[Usage reference](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/SKILL.md) · [README](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/README.md)

### Review and sources

Listed as [item 5 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/nateherkai/scroll-craft) reported 6,828 stars at 2026-12-31T02:10:14Z, meeting the 1,000-star threshold. The [commit on 2026-09-30](https://github.com/nateherkai/scroll-craft/commit/75d81f74e83692add18cd7a8a8e078b8a887a579) falls within the three-month review window. Version 0.3.1 updated the local server and Windows support. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "scroll-craft",
    "name": "scroll-craft",
    "repository": "nateherkai/scroll-craft",
    "repo_node_id": "R_kgDOUAt_Bw",
    "category": "development",
    "summary": {
      "zh-CN": "用现有照片和视频制作随滚动播放的网页，并检查移动端和减少动态效果模式。",
      "en": "Build scroll-driven pages from photos and video and check mobile and reduced-motion layouts."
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
        "zh-CN": "智能体按技能说明处理视频、编排滚动节点并在浏览器中检查渲染后的 HTML。",
        "en": "The skill guides an agent through video preparation, scroll timing and visual inspection of the rendered HTML."
      },
      "source_url": "https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/nateherkai/scroll-craft/commit/75d81f74e83692add18cd7a8a8e078b8a887a579",
        "occurred_at": "2026-09-30T13:31:41Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "0.3.1 调整了本地服务和 Windows 支持。",
          "en": "Version 0.3.1 updated the local server and Windows support."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/README.md"
      },
      {
        "title": "plugins/nateherk-design/skills/scroll-craft/SKILL.md",
        "url": "https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/SKILL.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/nateherkai/scroll-craft"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #5",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "scroll-animation",
        "landing-page-generation",
        "responsive-layout"
      ],
      "inputs": [
        "natural-language-prompt",
        "video",
        "image"
      ],
      "outputs": [
        "html-css",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "node plugins/nateherk-design/skills/scroll-craft/scripts/doctor.mjs",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "nateherkai/scroll-craft",
    "stargazers_count": 6828,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/nateherkai/scroll-craft",
    "repo_node_id": "R_kgDOUAt_Bw",
    "last_success_at": "2026-12-31T02:10:14Z"
  }
}
```

</details>
