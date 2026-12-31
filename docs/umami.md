# Umami

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[umami-software/umami](https://github.com/umami-software/umami)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 41149 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:12Z |

## 中文

### 主要功能

统计网站访问来源、页面浏览和自定义事件，分析用户从访问到转化的路径。

智能体可为注册按钮添加点击事件，核对统计面板中的点击量，再将其与注册成功事件分开比较。

### 环境与限制

源码部署需要 PostgreSQL 12.14+。README 列出 Node.js 20.19+，建议使用 Node.js 22 LTS，并匹配仓库指定的 pnpm 12.3.4。首次构建会在目标数据库建表。

### 开始使用

运行 `pnpm install`，在 `.env` 配置专用数据库的 `DATABASE_URL` 和随机 `APP_SECRET`。执行 `pnpm run build`、`pnpm run start`，打开 `http://localhost:3000`。首次登录后修改初始密码，添加测试站点并嵌入跟踪脚本。给按钮加上 [`data-umami-event="signup_click"`](https://umami.is/docs/track-events)，点击后检查面板。

[示例与用法](https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/src/tracker/index.ts) · [README](https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 15 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/umami-software/umami) 在 2026-12-31T05:17:12Z 记录了 41,149 Star，达到 1,000 Star 门槛。[2026-12-03 · 提交](https://github.com/umami-software/umami/commit/71b7be542490e6b7b342e4cf6873af592fbc1833)在近三个日历月内。该合并提交提高了部分依赖的最低版本，并升级了 tar。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Measure traffic sources, page views and custom events to analyze the path from a visit to a conversion.

An agent can instrument a sign-up button, verify clicks in the dashboard and compare them with completed registrations.

### Requirements and limitations

Source installs need PostgreSQL 12.14+. The README lists Node.js 20.19+ and recommends Node.js 22 LTS. Match the repository’s pnpm 12.3.4 version. The first build creates tables in the configured database.

### Getting started

Run `pnpm install`. Set `DATABASE_URL` for a dedicated database and a random `APP_SECRET` in `.env`. Run `pnpm run build`, then `pnpm run start` and open `http://localhost:3000`. Change the initial password, add a test site and embed its tracker. Add [`data-umami-event="signup_click"`](https://umami.is/docs/track-events) to a button, click it and check the dashboard.

[Usage reference](https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/src/tracker/index.ts) · [README](https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/README.md)

### Review and sources

Listed as [item 15 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/umami-software/umami) reported 41,149 stars at 2026-12-31T05:17:12Z, meeting the 1,000-star threshold. The [commit on 2026-12-03](https://github.com/umami-software/umami/commit/71b7be542490e6b7b342e4cf6873af592fbc1833) falls within the three-month review window. The merge raised dependency minimums and upgraded tar. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "umami",
    "name": "Umami",
    "repository": "umami-software/umami",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODAzNjM5NTI=",
    "category": "data",
    "summary": {
      "zh-CN": "统计网站访问来源、页面浏览和自定义事件，分析用户从访问到转化的路径。",
      "en": "Measure traffic sources, page views and custom events to analyze the path from a visit to a conversion."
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
        "zh-CN": "智能体可为注册按钮添加点击事件，核对统计面板中的点击量，再将其与注册成功事件分开比较。",
        "en": "An agent can instrument a sign-up button, verify clicks in the dashboard and compare them with completed registrations."
      },
      "source_url": "https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/src/tracker/index.ts"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/umami-software/umami/commit/71b7be542490e6b7b342e4cf6873af592fbc1833",
        "occurred_at": "2026-12-03T01:22:02Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该合并提交提高了部分依赖的最低版本，并升级了 tar。",
          "en": "The merge raised dependency minimums and upgraded tar."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/README.md"
      },
      {
        "title": "src/tracker/index.ts",
        "url": "https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/src/tracker/index.ts"
      },
      {
        "title": "package.json",
        "url": "https://github.com/umami-software/umami/blob/71b7be542490e6b7b342e4cf6873af592fbc1833/package.json"
      },
      {
        "title": "track-events",
        "url": "https://umami.is/docs/track-events"
      },
      {
        "title": "tracker-configuration",
        "url": "https://umami.is/docs/tracker-configuration"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/umami-software/umami"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #15",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "web-ui",
        "js-ts-sdk",
        "http-api"
      ],
      "capabilities": [
        "web-analytics",
        "event-tracking",
        "conversion-analysis"
      ],
      "inputs": [
        "url-webpage",
        "json-yaml"
      ],
      "outputs": [
        "json-yaml",
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "umami.track('signup_click')",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "umami-software/umami",
    "stargazers_count": 41149,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/umami-software/umami",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODAzNjM5NTI=",
    "last_success_at": "2026-12-31T05:17:12Z"
  }
}
```

</details>
