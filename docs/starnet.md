# StarNet

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[androoAGI/starnet](https://github.com/androoAGI/starnet)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1854 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-11-16T14:58:29.135174Z |
| 快照时间 / Snapshot recorded at | 2026-11-16T14:20:00.013Z |

## 中文

以像素空间站界面管理多个在本机工作的智能体。

### 主要功能

- 为智能体分配工作区、模型、记忆与能力。
- 用房间与通道表达团队边界和任务交接。

### 环境与限制

- 公开桌面发行支持 Windows 与 macOS，Linux 包仅供内部构建。
- 模型调用会产生真实费用，早期版本仍有平台差异。

### 开始使用

从[官方说明](https://github.com/androoAGI/starnet/blob/feat/harness-backend/README.md)选择对应平台或集成方式，核对依赖与权限后按入门步骤操作。[发行记录](https://github.com/androoAGI/starnet/releases)可用于确认版本。

### 收录复核

以像素空间站界面管理多个在本机工作的智能体。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。

有效维护证据：[v0.15.0](https://github.com/androoAGI/starnet/releases/tag/v0.15.0)，2026-11-07T08:55:50Z。补充压缩聊天记录中的附件引用读取，避免删除会话时遗漏这些上传文件。 2026-11-17 已读取[实现提交](https://github.com/androoAGI/starnet/commit/b53565c2987ee82a773f3ccac4ceb28a0c38b952)的差异；未运行上游测试。

文章来源：[逛逛GitHub署名文章](https://www.woshipm.com/share/6470709.html)，平台日期 2026-09-28。已通过公开正文核对仓库链接与作者归属；微信正文未直接读取。

本次为文档与实现证据复核，未安装或运行上游项目。

## English

A desktop workspace that represents working agents as a pixel-art space station.

### Features

- Assigns workspaces, models, memory and capabilities to agents.
- Uses rooms and hallways to represent team boundaries and task handoffs.

### Requirements and limits

- Public desktop releases support Windows and macOS
- Linux packages are internal build artifacts.
- Model calls incur real costs, and early releases have platform differences.

### Getting started

Choose the platform or integration in the [official documentation](https://github.com/androoAGI/starnet/blob/feat/harness-backend/README.md), review its dependencies and permissions, and follow its quickstart. Check [release records](https://github.com/androoAGI/starnet/releases) for versions.

### Review and provenance

A desktop workspace that represents working agents as a pixel-art space station. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.

Activity: [v0.15.0](https://github.com/androoAGI/starnet/releases/tag/v0.15.0), 2026-11-07T08:55:50Z. Reads attachment references retained in packed chat records so session deletion can account for those uploads. On 2026-11-17, the [implementation diff](https://github.com/androoAGI/starnet/commit/b53565c2987ee82a773f3ccac4ceb28a0c38b952) was inspected; upstream tests were not run.

Discovery: [an author-attributed 逛逛GitHub article](https://www.woshipm.com/share/6470709.html), dated 2026-09-28 on the public platform. Repository links and attribution were checked in its public body; the WeChat body was not read directly.

This review covers documentation and implementation evidence. The upstream project was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-16T14:58:29.135174Z",
  "eligibility": {
    "status": "eligible",
    "reasons": []
  },
  "metadata": {
    "schema_version": 1,
    "id": "starnet",
    "name": "StarNet",
    "repository": "androoAGI/starnet",
    "repo_node_id": "R_kgDOS6yb-Q",
    "category": "ai",
    "summary": {
      "zh-CN": "支持 macOS 与 Windows 的多智能体桌面工作台，以像素空间站房间与通道管理本机智能体的工作区、模型、记忆与任务交接。",
      "en": "macOS and Windows desktop workspace representing local multi-agent teams as a pixel-art space station to organize workspaces, models, memory, and room-based handoffs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-16T14:58:29.135174Z",
        "en": "2026-11-16T14:58:29.135174Z"
      },
      "verification_level": "docs"
    },
    "quality_review": {
      "zh-CN": "以像素空间站界面管理多个在本机工作的智能体。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。",
      "en": "A desktop workspace that represents working agents as a pixel-art space station. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.",
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "MIT",
      "osi_approved": true,
      "license_sha256": "576bf9e6651870a13ef8b0067ccbd85e4781999b6da32c767891997cf65d46b7",
      "source_url": "https://github.com/androoAGI/starnet/blob/e316231d70610aac7b181c4efd1a10b3fc833cdc/LICENSE",
      "reviewed_at": "2026-11-16T14:58:29.135174Z",
      "scope_note": "Root license reviewed. External dependencies and assets retain their individual licenses.",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "e316231d70610aac7b181c4efd1a10b3fc833cdc"
    },
    "activity_evidence": [
      {
        "type": "release",
        "occurred_at": "2026-11-07T08:55:50Z",
        "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
        "url": "https://github.com/androoAGI/starnet/releases/tag/v0.15.0",
        "qualifies": true,
        "reason": {
          "zh-CN": "补充压缩聊天记录中的附件引用读取，避免删除会话时遗漏这些上传文件。",
          "en": "Reads attachment references retained in packed chat records so session deletion can account for those uploads."
        },
        "draft": false,
        "prerelease": false,
        "implementation_evidence": {
          "type": "commit",
          "url": "https://github.com/androoAGI/starnet/commit/b53565c2987ee82a773f3ccac4ceb28a0c38b952",
          "sha": "b53565c2987ee82a773f3ccac4ceb28a0c38b952",
          "occurred_at": "2026-11-07T03:52:24Z",
          "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
          "reviewed_files": [
            "frontend/app/workstreams.js"
          ],
          "verification_level": "source_review",
          "upstream_tests_run": false
        }
      }
    ],
    "sources": [
      {
        "url": "https://github.com/androoAGI/starnet",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/androoAGI/starnet/blob/feat/harness-backend/README.md",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/androoAGI/starnet/blob/e316231d70610aac7b181c4efd1a10b3fc833cdc/LICENSE",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/androoAGI/starnet/releases/tag/v0.15.0",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://www.woshipm.com/share/6470709.html",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      }
    ],
    "article_source": {
      "article_id": "2247537385_1",
      "title": "推荐 8 个最近火火火火的开源项目，登上 GitHub 今日热榜。",
      "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537385&idx=1&sn=6f57abbd0554d6288c4aa1b3566ef704",
      "published_date": "2026-09-27",
      "account": "逛逛GitHub",
      "content_review_url": "https://www.woshipm.com/share/6470709.html",
      "content_review_kind": "author-attributed public article",
      "wechat_direct_body_read": false
    },
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "visual-multi-agent-workspace",
        "agent-memory-and-model-assignment",
        "room-based-task-handoffs",
        "local-agent-team-management"
      ],
      "inputs": [
        "natural-language-prompt",
        "text"
      ],
      "outputs": [
        "text",
        "markdown",
        "source-code"
      ],
      "platforms": [
        "macos",
        "windows"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOS6yb-Q",
    "full_name": "androoAGI/starnet",
    "stargazers_count": 1854,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "license_sha256": "576bf9e6651870a13ef8b0067ccbd85e4781999b6da32c767891997cf65d46b7",
    "last_success_at": "2026-11-16T14:20:00.013Z"
  }
}
```

</details>
