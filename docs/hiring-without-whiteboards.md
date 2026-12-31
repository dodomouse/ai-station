# Hiring Without Whiteboards

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[poteto/hiring-without-whiteboards](https://github.com/poteto/hiring-without-whiteboards)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 54967 |
| 评估时间 / Evaluated at | 2026-12-31T05:59:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:58:11Z |

## 中文

### 主要功能

按地点和面试方式查找采用结对编程、带回完成的编程作业等实践考核的公司和团队。

智能体可按贡献指南定义的三个字段解析 Markdown，提取招聘链接、地点和面试流程，整理出带来源的候选名单。

### 环境与限制

可直接读取 README，下面的示例需要 awk。社区记录可能只适用于某个团队，面试流程和在招岗位需另行核实。

### 开始使用

在仓库根目录运行 `awk -F'\174' 'NF==3 && index(tolower($2),"remote") && index(tolower($3),"pair") {print $1}' README.md`，筛出地点含 remote、流程含 pair 的记录，再逐条确认结对编程要求。

[示例与用法](https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/CONTRIBUTING.md) · [README](https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/README.md)

### 收录与来源

发现来源为 [poteto 的公开仓库](https://github.com/poteto?tab=repositories)。[GitHub API](https://api.github.com/repos/poteto/hiring-without-whiteboards) 在 2026-12-31T05:58:11Z 记录了 54,967 Star，达到 1,000 Star 门槛。[2026-12-26 · 提交](https://github.com/poteto/hiring-without-whiteboards/commit/085b4af65775b386a2dc434a1774a98ba03a9949)在近三个日历月内。该提交移除了已被收购且链接失效的 COYO 条目。在该提交的 README 中，744 条记录具有三个字段。上文筛选条件在该快照中匹配 60 条，仍需人工确认。

## English

### Features

Find companies and teams by location and practical interview formats such as pair programming and take-home projects.

Agents can parse the three fields specified in the contribution guide to build a shortlist with hiring links, locations and interview descriptions.

### Requirements and limitations

Read the README directly or use awk for the example below. Community reports may cover a single team. Verify current openings and interview practices with each employer.

### Getting started

From the repository root, run `awk -F'\174' 'NF==3 && index(tolower($2),"remote") && index(tolower($3),"pair") {print $1}' README.md` to list links matching remote locations and mentions of pairing. Check each description to confirm the interview format.

[Usage reference](https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/CONTRIBUTING.md) · [README](https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/README.md)

### Review and sources

Found through [poteto’s public repositories](https://github.com/poteto?tab=repositories). The [GitHub API](https://api.github.com/repos/poteto/hiring-without-whiteboards) reported 54,967 stars at 2026-12-31T05:58:11Z, meeting the 1,000-star threshold. The [commit on 2026-12-26](https://github.com/poteto/hiring-without-whiteboards/commit/085b4af65775b386a2dc434a1774a98ba03a9949) falls within the three-month review window. The commit removed COYO after an acquisition and a failed link check. The README at this commit contains 744 three-field records. The example filter matched 60 rows for manual review.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:59:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hiring-without-whiteboards",
    "name": "Hiring Without Whiteboards",
    "repository": "poteto/hiring-without-whiteboards",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NTAzMTQ0Mg==",
    "category": "data",
    "summary": {
      "zh-CN": "按地点和面试方式查找采用结对编程、带回完成的编程作业等实践考核的公司和团队。",
      "en": "Find companies and teams by location and practical interview formats such as pair programming and take-home projects."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:59:36Z",
        "en": "2026-12-31T05:59:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可按贡献指南定义的三个字段解析 Markdown，提取招聘链接、地点和面试流程，整理出带来源的候选名单。",
        "en": "Agents can parse the three fields specified in the contribution guide to build a shortlist with hiring links, locations and interview descriptions."
      },
      "source_url": "https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/CONTRIBUTING.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/poteto/hiring-without-whiteboards/commit/085b4af65775b386a2dc434a1774a98ba03a9949",
        "occurred_at": "2026-12-26T22:10:18Z",
        "reviewed_at": "2026-12-31T05:59:36Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交移除了已被收购且链接失效的 COYO 条目。",
          "en": "The commit removed COYO after an acquisition and a failed link check."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/README.md"
      },
      {
        "title": "CONTRIBUTING.md",
        "url": "https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/CONTRIBUTING.md"
      },
      {
        "title": "CRITERIA.md",
        "url": "https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/CRITERIA.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/package.json"
      },
      {
        "title": "index.js",
        "url": "https://github.com/poteto/hiring-without-whiteboards/blob/085b4af65775b386a2dc434a1774a98ba03a9949/index.js"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/poteto/hiring-without-whiteboards"
      },
      {
        "title": "发现来源 / Discovery",
        "url": "https://github.com/poteto?tab=repositories"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "interview-process-research",
        "employer-search",
        "job-search"
      ],
      "inputs": [
        "markdown"
      ],
      "outputs": [
        "text",
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "README.md",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "poteto/hiring-without-whiteboards",
    "stargazers_count": 54967,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/poteto/hiring-without-whiteboards",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NTAzMTQ0Mg==",
    "last_success_at": "2026-12-31T05:58:11Z"
  }
}
```

</details>
