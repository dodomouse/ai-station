# Lighthouse

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 31472 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:11Z |

## 中文

### 主要功能

在 Chrome 中审计网页性能、无障碍、最佳实践和搜索引擎优化，导出 HTML 或 JSON 报告。

智能体可读取 JSON 中的审计结果，定位未通过的检查项，修改页面后用相同配置复测。

### 环境与限制

命令行工具需要 Node.js 22.19+ 和 Chrome。机器负载和网络条件会影响性能数据，比较改动前后结果时应重复测量。

### 开始使用

在本机 3000 端口启动待测网站，运行 `npx lighthouse http://127.0.0.1:3000/ --output=json --output-path=./report.json`，打开 `report.json` 查看各项得分和诊断。

[示例与用法](https://github.com/GoogleChrome/lighthouse/blob/bae573ffaf7a096377d67e3d21f8cdaaf165a51d/readme.md)

### 收录与来源

来自 [@Diko6677 的帖子第 13 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/GoogleChrome/lighthouse) 在 2026-12-31T05:17:11Z 记录了 31,472 Star，达到 1,000 Star 门槛。[2026-12-30 · 提交](https://github.com/GoogleChrome/lighthouse/commit/bae573ffaf7a096377d67e3d21f8cdaaf165a51d)在近三个日历月内。该提交修复了 Windows 上 Mocha 测试文件筛选条件的匹配问题。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Audit web pages in Chrome for performance, accessibility, best practices and SEO and export HTML or JSON reports.

An agent can read failed audits from the JSON report, edit the page and rerun the same checks with identical settings.

### Requirements and limitations

The CLI requires Node.js 22.19+ and Chrome. System load and network conditions affect performance metrics, so repeat measurements before and after changes.

### Getting started

Start the site on local port 3000, run `npx lighthouse http://127.0.0.1:3000/ --output=json --output-path=./report.json` and inspect the scores and diagnostics in `report.json`.

[Usage reference](https://github.com/GoogleChrome/lighthouse/blob/bae573ffaf7a096377d67e3d21f8cdaaf165a51d/readme.md)

### Review and sources

Listed as [item 13 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/GoogleChrome/lighthouse) reported 31,472 stars at 2026-12-31T05:17:11Z, meeting the 1,000-star threshold. The [commit on 2026-12-30](https://github.com/GoogleChrome/lighthouse/commit/bae573ffaf7a096377d67e3d21f8cdaaf165a51d) falls within the three-month review window. This commit fixed Mocha test file filter matching on Windows. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "lighthouse",
    "name": "Lighthouse",
    "repository": "GoogleChrome/lighthouse",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MzM3MDk4OA==",
    "category": "development",
    "summary": {
      "zh-CN": "在 Chrome 中审计网页性能、无障碍、最佳实践和搜索引擎优化，导出 HTML 或 JSON 报告。",
      "en": "Audit web pages in Chrome for performance, accessibility, best practices and SEO and export HTML or JSON reports."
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
        "zh-CN": "智能体可读取 JSON 中的审计结果，定位未通过的检查项，修改页面后用相同配置复测。",
        "en": "An agent can read failed audits from the JSON report, edit the page and rerun the same checks with identical settings."
      },
      "source_url": "https://github.com/GoogleChrome/lighthouse/blob/bae573ffaf7a096377d67e3d21f8cdaaf165a51d/readme.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/GoogleChrome/lighthouse/commit/bae573ffaf7a096377d67e3d21f8cdaaf165a51d",
        "occurred_at": "2026-12-30T05:55:06Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交修复了 Windows 上 Mocha 测试文件筛选条件的匹配问题。",
          "en": "This commit fixed Mocha test file filter matching on Windows."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/GoogleChrome/lighthouse/blob/bae573ffaf7a096377d67e3d21f8cdaaf165a51d/readme.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/GoogleChrome/lighthouse/blob/bae573ffaf7a096377d67e3d21f8cdaaf165a51d/package.json"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/GoogleChrome/lighthouse"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #13",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "web-performance",
        "accessibility-audit",
        "seo-audit"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "json-yaml",
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx lighthouse http://127.0.0.1:3000/ --output=json --output-path=./report.json",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "GoogleChrome/lighthouse",
    "stargazers_count": 31472,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/GoogleChrome/lighthouse",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MzM3MDk4OA==",
    "last_success_at": "2026-12-31T05:17:11Z"
  }
}
```

</details>
