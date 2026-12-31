# App Store Screenshots

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ParthJadhav/app-store-screenshots](https://github.com/ParthJadhav/app-store-screenshots)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 8457 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:19Z |

## 中文

### 主要功能

将应用截图排版为 App Store 和 Google Play 宣传图，按设备、尺寸和语言批量导出 PNG。

智能体可根据目标平台和文案生成 Next.js 编辑器项目，用户可在画布上调整设备边框、标题和截图位置。

### 环境与限制

需要 Node.js 20.9+ 和 npm、pnpm、Yarn 或 Bun。需提供来自真机或模拟器的应用截图。

### 开始使用

运行 `npx skills add ParthJadhav/app-store-screenshots`，向智能体提供截图和目标语言。打开生成的编辑器，核对每种语言的文字换行，点击 **Export bundle** 下载压缩包。

[示例与用法](https://github.com/ParthJadhav/app-store-screenshots/blob/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5/skills/app-store-screenshots/SKILL.md) · [README](https://github.com/ParthJadhav/app-store-screenshots/blob/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 19 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/ParthJadhav/app-store-screenshots) 在 2026-12-31T02:10:19Z 记录了 8,457 Star，达到 1,000 Star 门槛。[2026-12-29 · 提交](https://github.com/ParthJadhav/app-store-screenshots/commit/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5)在近三个日历月内。修复了图层删除后仍处于选中状态的问题。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Design App Store and Google Play graphics from app screenshots and export PNGs by device, size and language.

Agents scaffold a Next.js editor for the target platforms and copy. Users can adjust device frames, headlines and screenshot placement on the canvas.

### Requirements and limitations

Use Node.js 20.9+ with npm, pnpm, Yarn or Bun. Supply app screenshots from a device, simulator or emulator.

### Getting started

Run `npx skills add ParthJadhav/app-store-screenshots` and give the agent screenshots and target languages. Review line breaks for each language in the generated editor and choose **Export bundle** to download the ZIP.

[Usage reference](https://github.com/ParthJadhav/app-store-screenshots/blob/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5/skills/app-store-screenshots/SKILL.md) · [README](https://github.com/ParthJadhav/app-store-screenshots/blob/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5/README.md)

### Review and sources

Listed as [item 19 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/ParthJadhav/app-store-screenshots) reported 8,457 stars at 2026-12-31T02:10:19Z, meeting the 1,000-star threshold. The [commit on 2026-12-29](https://github.com/ParthJadhav/app-store-screenshots/commit/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5) falls within the three-month review window. This change cleared the selection when the selected layer no longer existed. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "app-store-screenshots",
    "name": "App Store Screenshots",
    "repository": "ParthJadhav/app-store-screenshots",
    "repo_node_id": "R_kgDORg1tPA",
    "category": "media",
    "summary": {
      "zh-CN": "将应用截图排版为 App Store 和 Google Play 宣传图，按设备、尺寸和语言批量导出 PNG。",
      "en": "Design App Store and Google Play graphics from app screenshots and export PNGs by device, size and language."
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
        "zh-CN": "智能体可根据目标平台和文案生成 Next.js 编辑器项目，用户可在画布上调整设备边框、标题和截图位置。",
        "en": "Agents scaffold a Next.js editor for the target platforms and copy. Users can adjust device frames, headlines and screenshot placement on the canvas."
      },
      "source_url": "https://github.com/ParthJadhav/app-store-screenshots/blob/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5/skills/app-store-screenshots/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ParthJadhav/app-store-screenshots/commit/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5",
        "occurred_at": "2026-12-29T19:59:50Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复了图层删除后仍处于选中状态的问题。",
          "en": "This change cleared the selection when the selected layer no longer existed."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/ParthJadhav/app-store-screenshots/blob/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5/README.md"
      },
      {
        "title": "skills/app-store-screenshots/SKILL.md",
        "url": "https://github.com/ParthJadhav/app-store-screenshots/blob/ed6801a4d6c09f287e4d9a9bd6260d699082d2d5/skills/app-store-screenshots/SKILL.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/ParthJadhav/app-store-screenshots"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #19",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "agent-skill",
        "web-ui"
      ],
      "capabilities": [
        "store-screenshot-generation",
        "device-mockups",
        "screenshot-localization"
      ],
      "inputs": [
        "image",
        "text",
        "natural-language-prompt"
      ],
      "outputs": [
        "image",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx skills add ParthJadhav/app-store-screenshots",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "ParthJadhav/app-store-screenshots",
    "stargazers_count": 8457,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/ParthJadhav/app-store-screenshots",
    "repo_node_id": "R_kgDORg1tPA",
    "last_success_at": "2026-12-31T02:10:19Z"
  }
}
```

</details>
