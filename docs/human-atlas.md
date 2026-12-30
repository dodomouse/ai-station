# Human Atlas

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ashemag/human-atlas](https://github.com/ashemag/human-atlas)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 4571 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-11-16T14:58:29.135174Z |
| 快照时间 / Snapshot recorded at | 2026-11-16T14:20:00.536Z |

## 中文

可在浏览器中旋转、拆分、搜索和选择人体结构的三维解剖图谱。

### 主要功能

- 按解剖系统切换显示，并查看部件说明。
- 提供单项隔离、展开排列和移动端布局。

### 环境与限制

- 本机运行需要 Node.js 22.13+，无需模型账号。
- 代码为 MIT，BodyParts3D 数据为 CC BY 4.0，成人男性参考模型不涵盖全部人体差异。

### 开始使用

从[官方说明](https://github.com/ashemag/human-atlas/blob/main/README.md)选择对应平台或集成方式，核对依赖与权限后按入门步骤操作。[发行记录](https://github.com/ashemag/human-atlas/releases)可用于确认版本。

### 收录复核

可在浏览器中旋转、拆分、搜索和选择人体结构的三维解剖图谱。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。

有效维护证据：[7a383d3ee2](https://github.com/ashemag/human-atlas/commit/7a383d3ee2759e3ddf157c704fb8814fd0c50bcb)，2026-09-05T13:14:43Z。改进手机屏幕上的相机取景和结构详情交互。

发现线索：[公开索引](https://www.noking.tech/github-radar/)记录的[微信文章](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247536791&idx=1&sn=9394a23f73183c0c5cd9ecaa9ea3d581)，索引日期 2026-09-10。仅核对公开索引，未直接读取该篇微信全文；功能与限制以上游资料为依据。

本次为文档与实现证据复核，未安装或运行上游项目。

## English

A browser-based 3D anatomy atlas for rotating, separating, searching and selecting structures.

### Features

- Toggles anatomical systems and displays structure details.
- Supports isolation, exploded layouts and mobile controls.

### Requirements and limits

- Local setup needs Node.js 22.13+ and no model account.
- Code is MIT and BodyParts3D data is CC BY 4.0
- the adult male reference does not cover all human variation.

### Getting started

Choose the platform or integration in the [official documentation](https://github.com/ashemag/human-atlas/blob/main/README.md), review its dependencies and permissions, and follow its quickstart. Check [release records](https://github.com/ashemag/human-atlas/releases) for versions.

### Review and provenance

A browser-based 3D anatomy atlas for rotating, separating, searching and selecting structures. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.

Activity: [7a383d3ee2](https://github.com/ashemag/human-atlas/commit/7a383d3ee2759e3ddf157c704fb8814fd0c50bcb), 2026-09-05T13:14:43Z. Improves camera framing and structure inspection on phone screens.

Discovery: [an indexed WeChat article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247536791&idx=1&sn=9394a23f73183c0c5cd9ecaa9ea3d581). This is a secondary discovery record; the WeChat article body was not read. Features and limits come from upstream documentation.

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
    "id": "human-atlas",
    "name": "Human Atlas",
    "repository": "ashemag/human-atlas",
    "repo_node_id": "R_kgDOUOzYpA",
    "category": "knowledge",
    "summary": {
      "zh-CN": "基于 BodyParts3D 数据的浏览器交互式三维人体解剖图谱（支持 Node.js 本地运行），可按解剖系统检索、旋转、单项隔离与展开查看人体结构。",
      "en": "Interactive browser 3D human anatomy atlas built on BodyParts3D meshes for searching, toggling, rotating, isolating, and exploding anatomical systems and structures."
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
      "zh-CN": "可在浏览器中旋转、拆分、搜索和选择人体结构的三维解剖图谱。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。",
      "en": "A browser-based 3D anatomy atlas for rotating, separating, searching and selecting structures. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.",
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "MIT",
      "osi_approved": true,
      "license_sha256": "db7a953239922e6e6460885afcbd47834fcb89f069b0b8c30f338cd76b322ded",
      "source_url": "https://github.com/ashemag/human-atlas/blob/1c38bf35c254a891200d3cedecfd57abebe83d8d/LICENSE",
      "reviewed_at": "2026-11-16T14:58:29.135174Z",
      "scope_note": "MIT covers original application code. BodyParts3D geometry is CC BY 4.0 and requires its attribution.",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "1c38bf35c254a891200d3cedecfd57abebe83d8d"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-09-05T13:14:43Z",
        "reviewed_at": "2026-11-16T14:58:29.135174Z",
        "url": "https://github.com/ashemag/human-atlas/commit/7a383d3ee2759e3ddf157c704fb8814fd0c50bcb",
        "qualifies": true,
        "reason": {
          "zh-CN": "改进手机屏幕上的相机取景和结构详情交互。",
          "en": "Improves camera framing and structure inspection on phone screens."
        },
        "reviewed_files": [
          "app/globals.css",
          "app/page.tsx",
          "app/scene.tsx"
        ]
      }
    ],
    "sources": [
      {
        "url": "https://github.com/ashemag/human-atlas",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/ashemag/human-atlas/blob/main/README.md",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/ashemag/human-atlas/blob/1c38bf35c254a891200d3cedecfd57abebe83d8d/LICENSE",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/ashemag/human-atlas/commit/7a383d3ee2759e3ddf157c704fb8814fd0c50bcb",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247536791&idx=1&sn=9394a23f73183c0c5cd9ecaa9ea3d581",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      }
    ],
    "article_source": {
      "article_id": "2247536791_1",
      "title": "GitHub 又一个 3D 人体可视化项目，AI 能力提升催生新场景。",
      "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247536791&idx=1&sn=9394a23f73183c0c5cd9ecaa9ea3d581",
      "published_date": "2026-09-10",
      "account": "逛逛GitHub",
      "content_review_url": null,
      "content_review_kind": "secondary article index only",
      "wechat_direct_body_read": false
    },
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "interactive-3d-anatomy-inspection",
        "anatomical-system-layer-toggling",
        "structure-isolation-and-exploded-view",
        "anatomical-part-search"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "3d-mesh-scene",
        "desktop-screen"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOUOzYpA",
    "full_name": "ashemag/human-atlas",
    "stargazers_count": 4571,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "license_sha256": "db7a953239922e6e6460885afcbd47834fcb89f069b0b8c30f338cd76b322ded",
    "last_success_at": "2026-11-16T14:20:00.536Z"
  }
}
```

</details>
