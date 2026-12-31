# Google Fonts

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/fonts](https://github.com/google/fonts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 20999 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:09Z |

## 中文

### 主要功能

按字体家族、字重和样式查找 TTF 文件，为网页选配并自行托管字体。

智能体可读取各字体目录的 `METADATA.pb`，按 `weight` 和 `style` 找到文件名，再为网页生成对应的 `@font-face` 规则。

### 环境与限制

浏览器需支持 TTF。全库 ZIP 超过 1 GB，单个项目可只下载所需字重。各字体家族的使用条款见对应目录。

### 开始使用

在 [Lato 元数据](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/METADATA.pb)中查找常规字重 400。把 [Lato-Regular.ttf](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/Lato-Regular.ttf) 放到样式表同一目录，加入 `@font-face { font-family: Lato; src: url("./Lato-Regular.ttf"); font-weight: 400; }`，再将正文设为 `font-family: Lato, sans-serif`。

[示例与用法](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/METADATA.pb) · [README](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 6 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/google/fonts) 在 2026-12-31T05:17:09Z 记录了 20,999 Star，达到 1,000 Star 门槛。[2026-12-26 · 提交](https://github.com/google/fonts/commit/d50d12f162efc7bde4ce60f64b03949c56c9f317)在近三个日历月内。该提交将 solmatas.com 链接更新为 solmatas.xyz。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Find TTF files by family, weight and style and self-host the selected fonts for a website.

An agent can read each family’s `METADATA.pb`, match `weight` and `style` to a filename and generate the corresponding CSS `@font-face` rule.

### Requirements and limitations

Use a browser with TTF support. The full ZIP exceeds 1 GB, so download just the weights you need. Each family directory includes its own terms.

### Getting started

Find normal weight 400 in the [Lato metadata](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/METADATA.pb). Save [Lato-Regular.ttf](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/Lato-Regular.ttf) beside the stylesheet, add `@font-face { font-family: Lato; src: url("./Lato-Regular.ttf"); font-weight: 400; }` and set the body to `font-family: Lato, sans-serif`.

[Usage reference](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/METADATA.pb) · [README](https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/README.md)

### Review and sources

Listed as [item 6 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/google/fonts) reported 20,999 stars at 2026-12-31T05:17:09Z, meeting the 1,000-star threshold. The [commit on 2026-12-26](https://github.com/google/fonts/commit/d50d12f162efc7bde4ce60f64b03949c56c9f317) falls within the three-month review window. This merge updated links from solmatas.com to solmatas.xyz. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "google-fonts",
    "name": "Google Fonts",
    "repository": "google/fonts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDY3NTUzMw==",
    "category": "development",
    "summary": {
      "zh-CN": "按字体家族、字重和样式查找 TTF 文件，为网页选配并自行托管字体。",
      "en": "Find TTF files by family, weight and style and self-host the selected fonts for a website."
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
        "zh-CN": "智能体可读取各字体目录的 `METADATA.pb`，按 `weight` 和 `style` 找到文件名，再为网页生成对应的 `@font-face` 规则。",
        "en": "An agent can read each family’s `METADATA.pb`, match `weight` and `style` to a filename and generate the corresponding CSS `@font-face` rule."
      },
      "source_url": "https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/METADATA.pb"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/fonts/commit/d50d12f162efc7bde4ce60f64b03949c56c9f317",
        "occurred_at": "2026-12-26T03:01:53Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交将 solmatas.com 链接更新为 solmatas.xyz。",
          "en": "This merge updated links from solmatas.com to solmatas.xyz."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/README.md"
      },
      {
        "title": "ofl/lato/METADATA.pb",
        "url": "https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/METADATA.pb"
      },
      {
        "title": "ofl/lato/Lato-Regular.ttf",
        "url": "https://github.com/google/fonts/blob/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lato/Lato-Regular.ttf"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/google/fonts"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #6",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "font-selection",
        "typography",
        "font-metadata"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "html-css",
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "ofl/lato/METADATA.pb",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "google/fonts",
    "stargazers_count": 20999,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/google/fonts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDY3NTUzMw==",
    "last_success_at": "2026-12-31T05:17:09Z"
  }
}
```

</details>
