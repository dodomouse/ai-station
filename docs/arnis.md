# Arnis

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[louis-e/arnis](https://github.com/louis-e/arnis)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 18642 |
| 许可证 / License | Apache-2.0 |
| 评估时间 / Evaluated at | 2026-11-16T14:47:41.516Z |

## 中文

把真实地理与高程数据转换成方块游戏世界。

### 用途与功能

- 生成城市或自然地区的可游览世界

读取OpenStreetMap和高程数据生成地形、道路与建筑；支持的输出包括 Minecraft Java/Bedrock、Luanti 和 Hytale。

### 环境与限制

桌面支持Windows、macOS和Linux；目标游戏及版本需核对。生成质量取决于地理数据，大区域需要更多时间和资源。游戏、地图数据和托管MapSmith服务各有条件，不能从代码许可推及全部。

### 开始使用

从正式发行安装，先选择较小地区和目标游戏格式，再导入生成的世界。 参阅[官方 README](https://github.com/louis-e/arnis/blob/main/README.md)。

### 收录与来源

具备地理数据解析与多格式生成实现，并提供可安装发行。 最近维护：[v3.4.0](https://github.com/louis-e/arnis/releases/tag/v3.4.0)（2026-10-31T02:03:04Z）。正式版改进建筑、树木、交通和世界风格生成。

通过逛逛GitHub的第三方文章索引发现。索引记录了下列文章；本次未读取微信原文，不据此声称已阅读全文。

- 2026-09-17：[我近期看到的最有创意的 GitHub 开源项目，太惊艳了。](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537028&idx=1&sn=ff6795bdfefff71abf5a3284eff7fb80)

本次为文档复核，未安装或运行上游项目。Star、许可和维护状态为核对时的快照。


补充核对作者在公开平台发布或授权发布的文章，确认署名、日期与仓库关联：

- 2026-09-19：[我近期看到的最有创意的 GitHub 开源项目，太惊艳了。](https://www.woshipm.com/ai/6466415.html)

## English

Converts geographic and elevation data into block-game worlds.

### Uses and features

- Generate explorable worlds from cities or landscapes

Uses OpenStreetMap and elevation data to generate terrain, roads and buildings, with output paths for Minecraft Java/Bedrock, Luanti and Hytale.

### Requirements and limits

Desktop support covers Windows, macOS and Linux; verify the target game and version. Results depend on geographic data and larger areas need more resources. Games, map data and hosted MapSmith have separate terms beyond the code license.

### Getting started

Install a formal release, choose a small area and target format, then import the generated world. See the [official README](https://github.com/louis-e/arnis/blob/main/README.md).

### Review and provenance

Implements geographic-data processing and multiple world exporters with installable releases. Recent maintenance: [v3.4.0](https://github.com/louis-e/arnis/releases/tag/v3.4.0) (2026-10-31T02:03:04Z). The formal release improves generation of buildings, trees, traffic and world styles.

Discovered through a third-party index of 逛逛GitHub articles. The index records the articles below; the original WeChat pages were not read in this review. The article links and dates are listed in the Chinese section. This was a documentation review; the upstream project was not installed or run. Stars, licensing and activity are dated snapshots.


Public articles published or authorized by the author were also checked for attribution, date and repository links. See the additional links in the Chinese section.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-16T14:47:41.516Z",
  "eligibility": {
    "status": "eligible",
    "reasons": []
  },
  "metadata": {
    "schema_version": 1,
    "id": "arnis",
    "name": "Arnis",
    "repository": "louis-e/arnis",
    "repo_node_id": "R_kgDOH-ObJw",
    "category": "media",
    "tags": [],
    "forms": [
      "desktop",
      "cli"
    ],
    "platforms": [
      "linux",
      "macos",
      "windows"
    ],
    "aliases": {
      "zh-CN": [
        "Arnis"
      ],
      "en": [
        "Arnis"
      ]
    },
    "summary": {
      "zh-CN": "跨平台桌面应用与 CLI 地图生成工具，读取 OpenStreetMap 地理与高程数据生成 Minecraft、Luanti 与 Hytale 方块世界。",
      "en": "Cross-platform desktop app and CLI world generator converting real-world OpenStreetMap vectors and elevation terrain into Minecraft Java/Bedrock, Luanti, and Hytale worlds."
    },
    "use_cases": {
      "zh-CN": [
        "生成城市或自然地区的可游览世界"
      ],
      "en": [
        "Generate explorable worlds from cities or landscapes"
      ]
    },
    "alternatives": [],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-16T14:47:41.516Z",
        "en": "2026-11-16T14:47:41.516Z"
      },
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "Apache-2.0",
      "osi_approved": true,
      "license_sha256": "c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4",
      "source_url": "https://github.com/louis-e/arnis/blob/6082a4d93c1a5a22d1dfa8f2589d0943196833ed/LICENSE",
      "reviewed_at": "2026-11-16T14:47:41.516Z",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "6082a4d93c1a5a22d1dfa8f2589d0943196833ed"
    },
    "activity_evidence": [
      {
        "type": "release",
        "url": "https://github.com/louis-e/arnis/releases/tag/v3.4.0",
        "occurred_at": "2026-10-31T02:03:04Z",
        "reason": {
          "zh-CN": "正式版改进建筑、树木、交通和世界风格生成。",
          "en": "The formal release improves generation of buildings, trees, traffic and world styles."
        },
        "reviewed_at": "2026-11-16T14:47:41.516Z",
        "qualifies": true
      }
    ],
    "sources": [
      {
        "url": "https://github.com/louis-e/arnis/blob/main/README.md",
        "accessed_at": "2026-11-16T14:47:41.516Z",
        "supports": {
          "zh-CN": "用途、功能、环境、限制和入门；文档复核，未安装试用。",
          "en": "Uses, features, requirements, limits and setup; documentation review, not a hands-on test."
        }
      },
      {
        "url": "https://github.com/louis-e/arnis/blob/6082a4d93c1a5a22d1dfa8f2589d0943196833ed/LICENSE",
        "accessed_at": "2026-11-16T14:47:41.516Z",
        "supports": {
          "zh-CN": "许可正文与文件摘要。",
          "en": "License text and file digest."
        }
      },
      {
        "url": "https://www.noking.tech/github-radar/data/library.json",
        "accessed_at": "2026-11-16T14:47:41.516Z",
        "supports": {
          "zh-CN": "第三方索引中的公众号文章归属、时间与项目发现线索；非原文阅读证据。",
          "en": "Third-party account attribution, article dates and discovery leads; not proof of reading the originals."
        }
      },
      {
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537028&idx=1&sn=ff6795bdfefff71abf5a3284eff7fb80",
        "accessed_at": "2026-11-16T14:47:41.516Z",
        "supports": {
          "zh-CN": "索引记录的文章链接：2026-09-17 我近期看到的最有创意的 GitHub 开源项目，太惊艳了。；本次未直接读取。",
          "en": "Article link recorded in the index: 2026-09-17; not directly read in this review."
        }
      },
      {
        "url": "https://www.woshipm.com/ai/6466415.html",
        "accessed_at": "2026-11-16T14:26:02.994488+00:00",
        "published_date": "2026-09-19",
        "author": "逛逛GitHub",
        "supports": {
          "zh-CN": "作者公开发表或授权的文章；已核对署名、日期与仓库链接。",
          "en": "Author-published or authorized public article; attribution, date and repository links checked."
        }
      }
    ],
    "quality_review": {
      "basis": {
        "zh-CN": "具备地理数据解析与多格式生成实现，并提供可安装发行。",
        "en": "Implements geographic-data processing and multiple world exporters with installable releases."
      },
      "low_star": false
    },
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "desktop-app",
        "cli"
      ],
      "capabilities": [
        "openstreetmap-to-voxel-world-generation",
        "elevation-terrain-and-building-synthesis",
        "minecraft-java-bedrock-world-export",
        "luanti-and-hytale-map-export"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux"
      ],
      "callable_entrypoint": null,
      "constraints": []
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOH-ObJw",
    "full_name": "louis-e/arnis",
    "stargazers_count": 18642,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "Apache-2.0",
    "license_sha256": "c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4",
    "last_success_at": "2026-11-16T14:20:00.538Z"
  }
}
```

</details>

