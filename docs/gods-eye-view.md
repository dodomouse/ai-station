# God's Eye View

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bilawalsidhu/gods-eye-view](https://github.com/bilawalsidhu/gods-eye-view)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 65241 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-11-16T14:58:29.135174Z |
| 快照时间 / Snapshot recorded at | 2026-11-16T14:19:44.233Z |

## 中文

在交互式三维地球上叠加公开交通、地理与环境数据。

### 主要功能

- 浏览卫星、航班、船舶和其他公开图层。
- 提供街景入口、地图导入及可选语音交互。

### 环境与限制

- 源码需要官方支持的 Node.js 24.x 或 26.x，也可用 Docker。
- MIT 仅覆盖代码，部分数据为非商业许可，外部实时数据还受各供应商条款与账号限制。

### 开始使用

从[官方说明](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md)选择对应平台或集成方式，核对依赖与权限后按入门步骤操作。[发行记录](https://github.com/bilawalsidhu/gods-eye-view/releases)可用于确认版本。

### 收录复核

在交互式三维地球上叠加公开交通、地理与环境数据。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。

有效维护证据：[v0.3.0](https://github.com/bilawalsidhu/gods-eye-view/releases/tag/v0.3.0)，2026-10-28T05:19:57Z。将街景方位角四舍五入后的 360° 归一化为 0°，并增加边界回归测试。 2026-11-17 已读取[实现提交](https://github.com/bilawalsidhu/gods-eye-view/commit/6d6b2e8fe9f9ff4a2279148aa8461476ae5a07fb)的差异；未运行上游测试。

文章来源：[逛逛GitHub署名文章](https://www.woshipm.com/share/6473850.html)，平台日期 2026-10-06。已通过公开正文核对仓库链接与作者归属；微信正文未直接读取。

本次为文档与实现证据复核，未安装或运行上游项目。

## English

An interactive 3D globe combining public transport, geographic and environmental data.

### Features

- Explores satellite, flight, vessel and other public layers.
- Provides street-level imagery entry points, map imports and optional voice interaction.

### Requirements and limits

- Source setup needs a supported Node.js 24.x or 26.x release, or Docker.
- MIT covers code only
- some datasets are noncommercial, and live providers impose their own terms and account requirements.

### Getting started

Choose the platform or integration in the [official documentation](https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md), review its dependencies and permissions, and follow its quickstart. Check [release records](https://github.com/bilawalsidhu/gods-eye-view/releases) for versions.

### Review and provenance

An interactive 3D globe combining public transport, geographic and environmental data. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.

Activity: [v0.3.0](https://github.com/bilawalsidhu/gods-eye-view/releases/tag/v0.3.0), 2026-10-28T05:19:57Z. Normalizes a rounded street-view bearing of 360 degrees to zero, with a boundary regression test. On 2026-11-17, the [implementation diff](https://github.com/bilawalsidhu/gods-eye-view/commit/6d6b2e8fe9f9ff4a2279148aa8461476ae5a07fb) was inspected; upstream tests were not run.

Discovery: [an author-attributed 逛逛GitHub article](https://www.woshipm.com/share/6473850.html), dated 2026-10-06 on the public platform. Repository links and attribution were checked in its public body; the WeChat body was not read directly.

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
    "id": "gods-eye-view",
    "name": "God's Eye View",
    "repository": "bilawalsidhu/gods-eye-view",
    "repo_node_id": "R_kgDOTCSrMw",
    "category": "media",
    "summary": {
      "zh-CN": "支持 Node.js 与 Docker 部署的交互式三维地球 Web 应用，叠加卫星、航班、船舶、地理与环境公开图层，支持地图导入与街景联动。",
      "en": "Self-hosted Node.js and Docker 3D globe web app overlaying satellite, flight, vessel, geographic, and environmental data layers with street-view and map imports."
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
      "zh-CN": "在交互式三维地球上叠加公开交通、地理与环境数据。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。",
      "en": "An interactive 3D globe combining public transport, geographic and environmental data. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.",
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "MIT",
      "osi_approved": true,
      "license_sha256": "65bfc694b67094c80855179812bcac989da6e55840add547fd2e428b3e4175c3",
      "source_url": "https://github.com/bilawalsidhu/gods-eye-view/blob/9e9ce1db22c46de52d14b7ffb48a25dab04ad1b5/LICENSE",
      "reviewed_at": "2026-11-16T14:58:29.135174Z",
      "scope_note": "MIT covers original code and procedural models. Third-party datasets are excluded, including CC BY-NC/NC-SA datasets; live APIs retain provider terms.",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "9e9ce1db22c46de52d14b7ffb48a25dab04ad1b5"
    },
    "activity_evidence": [
      {
        "type": "release",
        "occurred_at": "2026-10-28T05:19:57Z",
        "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
        "url": "https://github.com/bilawalsidhu/gods-eye-view/releases/tag/v0.3.0",
        "qualifies": true,
        "reason": {
          "zh-CN": "将街景方位角四舍五入后的 360° 归一化为 0°，并增加边界回归测试。",
          "en": "Normalizes a rounded street-view bearing of 360 degrees to zero, with a boundary regression test."
        },
        "draft": false,
        "prerelease": false,
        "implementation_evidence": {
          "type": "commit",
          "url": "https://github.com/bilawalsidhu/gods-eye-view/commit/6d6b2e8fe9f9ff4a2279148aa8461476ae5a07fb",
          "sha": "6d6b2e8fe9f9ff4a2279148aa8461476ae5a07fb",
          "occurred_at": "2026-10-27T10:22:27Z",
          "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
          "reviewed_files": [
            "src/ui/streetLevelPresentation.js",
            "src/ui/streetLevelPresentation.test.mjs"
          ],
          "verification_level": "source_review",
          "upstream_tests_run": false
        }
      }
    ],
    "sources": [
      {
        "url": "https://github.com/bilawalsidhu/gods-eye-view",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/bilawalsidhu/gods-eye-view/blob/main/README.md",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/bilawalsidhu/gods-eye-view/blob/9e9ce1db22c46de52d14b7ffb48a25dab04ad1b5/LICENSE",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/bilawalsidhu/gods-eye-view/releases/tag/v0.3.0",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://www.woshipm.com/share/6473850.html",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      }
    ],
    "article_source": {
      "article_id": "2247537550_1",
      "title": "盘点 20 个 9 月份 GitHub 上顶顶顶的开源项目。",
      "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537550&idx=1&sn=29715a80ebde4036ab57651905d6bc3f",
      "published_date": "2026-10-05",
      "account": "逛逛GitHub",
      "content_review_url": "https://www.woshipm.com/share/6473850.html",
      "content_review_kind": "author-attributed public article",
      "wechat_direct_body_read": false
    },
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "web-ui",
        "docker-service"
      ],
      "capabilities": [
        "interactive-3d-globe-visualization",
        "satellite-flight-vessel-overlays",
        "street-level-imagery-navigation",
        "geospatial-map-layer-import"
      ],
      "inputs": [
        "json-yaml",
        "audio"
      ],
      "outputs": [
        "3d-mesh-scene",
        "desktop-screen"
      ],
      "platforms": [
        "browser",
        "docker",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "non-commercial-license",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOTCSrMw",
    "full_name": "bilawalsidhu/gods-eye-view",
    "stargazers_count": 65241,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "NOASSERTION",
    "license_sha256": "65bfc694b67094c80855179812bcac989da6e55840add547fd2e428b3e4175c3",
    "last_success_at": "2026-11-16T14:19:44.233Z"
  }
}
```

</details>
