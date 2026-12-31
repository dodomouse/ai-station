# Fluent Emoji

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/fluentui-emoji](https://github.com/microsoft/fluentui-emoji)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 10351 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:16Z |

## 中文

### 主要功能

按关键词或 Unicode 码位查找微软表情素材，在界面和文档中使用扁平 SVG 或立体 PNG。

智能体可检索各素材目录中的 `metadata.json`，用 `keywords` 和 `unicode` 将文字需求映射到对应的图像文件。

### 环境与限制

需要能渲染 SVG 或 PNG 的应用。上涨图表示例的立体 PNG 为 256 × 256 像素，大幅放大时可改用扁平 SVG。

### 开始使用

在示例元数据中查找 `1f4c8`，从同一素材目录选取[扁平图标](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/Flat/chart_increasing_flat.svg)或[立体图标](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/3D/chart_increasing_3d.png)，将文件嵌入报告。

[示例与用法](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/metadata.json) · [README](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 13 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/microsoft/fluentui-emoji) 在 2026-12-31T02:10:16Z 记录了 10,351 Star，达到 1,000 Star 门槛。[2026-11-12 · Issue](https://github.com/microsoft/fluentui-emoji/issues/199)在近三个日历月内。用户建议调整上涨与下跌图标的线条颜色。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Find Microsoft emoji by keyword or Unicode code point and use flat SVG or 3D PNG artwork in interfaces and documents.

An agent can search the `keywords` and `unicode` fields in each asset’s `metadata.json` to match a text request to image files.

### Requirements and limitations

Use an app that renders SVG or PNG. The 3D chart example is a 256 × 256 PNG. Choose the flat SVG for larger displays.

### Getting started

Look up `1f4c8` in the sample metadata. Embed the [flat icon](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/Flat/chart_increasing_flat.svg) or [3D icon](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/3D/chart_increasing_3d.png) from the same asset directory in a report.

[Usage reference](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/metadata.json) · [README](https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/README.md)

### Review and sources

Listed as [item 13 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/microsoft/fluentui-emoji) reported 10,351 stars at 2026-12-31T02:10:16Z, meeting the 1,000-star threshold. The [issue on 2026-11-12](https://github.com/microsoft/fluentui-emoji/issues/199) falls within the three-month review window. A user proposed changing the line colors of the increasing and decreasing chart emoji. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "fluentui-emoji",
    "name": "Fluent Emoji",
    "repository": "microsoft/fluentui-emoji",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTA4OTY0MjY=",
    "category": "media",
    "summary": {
      "zh-CN": "按关键词或 Unicode 码位查找微软表情素材，在界面和文档中使用扁平 SVG 或立体 PNG。",
      "en": "Find Microsoft emoji by keyword or Unicode code point and use flat SVG or 3D PNG artwork in interfaces and documents."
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
        "zh-CN": "智能体可检索各素材目录中的 `metadata.json`，用 `keywords` 和 `unicode` 将文字需求映射到对应的图像文件。",
        "en": "An agent can search the `keywords` and `unicode` fields in each asset’s `metadata.json` to match a text request to image files."
      },
      "source_url": "https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/metadata.json"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/microsoft/fluentui-emoji/issues/199",
        "occurred_at": "2026-11-12T18:01:04Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "用户建议调整上涨与下跌图标的线条颜色。",
          "en": "A user proposed changing the line colors of the increasing and decreasing chart emoji."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/README.md"
      },
      {
        "title": "assets/Chart increasing/metadata.json",
        "url": "https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/metadata.json"
      },
      {
        "title": "assets/Chart increasing/Flat/chart_increasing_flat.svg",
        "url": "https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/Flat/chart_increasing_flat.svg"
      },
      {
        "title": "assets/Chart increasing/3D/chart_increasing_3d.png",
        "url": "https://github.com/microsoft/fluentui-emoji/blob/1ffb34c752ecf5d402f04cfb4b392c77f57c54bc/assets/Chart%20increasing/3D/chart_increasing_3d.png"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/microsoft/fluentui-emoji"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #13",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "emoji-lookup",
        "icon-assets",
        "svg-icons"
      ],
      "inputs": [
        "text",
        "json-yaml"
      ],
      "outputs": [
        "svg-diagram",
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "assets/Chart increasing/metadata.json",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "microsoft/fluentui-emoji",
    "stargazers_count": 10351,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/microsoft/fluentui-emoji",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTA4OTY0MjY=",
    "last_success_at": "2026-12-31T02:10:16Z"
  }
}
```

</details>
