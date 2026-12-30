# osv-scanner

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/osv-scanner](https://github.com/google/osv-scanner)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 11911 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

核对项目依赖与已公开的安全公告，列出需要升级的组件。

### 主要功能

- 可从[上游文档](https://github.com/google/osv-scanner/blob/7d97fe7fec8ba838f71c995101ddfbe621e332cb/README.md)了解命令行。
- **输入与输出**　JSON/YAML → 文本

### 环境要求

示例使用 OSV-Scanner + dependency manifests。

### 使用限制

结果受语言版本、测试配置和覆盖范围限制，未覆盖的路径仍需单独验证。

### 开始使用

1. 参照 [`go.mod`](https://github.com/google/osv-scanner/blob/7d97fe7fec8ba838f71c995101ddfbe621e332cb/README.md#L60) 核对所需文件和配置。
2. 从一个已知行为的最小样例开始，把检查结果与预期对照。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/osv-scanner) 在 2026-12-30T14:29:23Z 记录了 11911 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T00:37:35Z · commit](https://github.com/google/osv-scanner/commit/7d97fe7fec8ba838f71c995101ddfbe621e332cb)。

本次为文档复核，未安装或运行上游项目。

## English

Check project dependencies against published advisories and list components for updates.

### Features

- [Upstream reference](https://github.com/google/osv-scanner/blob/7d97fe7fec8ba838f71c995101ddfbe621e332cb/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → text

### Requirements

The example uses OSV-Scanner + dependency manifests.

### Limitations

Language versions, test settings and coverage affect results. Check untested paths separately.

### Getting started

1. Open the upstream instructions at [`go.mod`](https://github.com/google/osv-scanner/blob/7d97fe7fec8ba838f71c995101ddfbe621e332cb/README.md#L60) and check the settings for that revision.
2. Compare results for one small case with its known behavior.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/osv-scanner) recorded 11911 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T00:37:35Z](https://github.com/google/osv-scanner/commit/7d97fe7fec8ba838f71c995101ddfbe621e332cb).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "osv-scanner",
    "name": "osv-scanner",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/osv-scanner",
    "repo_node_id": "R_kgDOIbbQxA",
    "category": "development",
    "summary": {
      "zh-CN": "核对项目依赖与已公开的安全公告，列出需要升级的组件。",
      "en": "Check project dependencies against published advisories and list components for updates."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "核对项目依赖与已公开的安全公告，列出需要升级的组件。上游示例或接入说明见 go.mod。",
        "en": "Check project dependencies against published advisories and list components for updates. See go.mod in the upstream reference."
      },
      "source_url": "https://github.com/google/osv-scanner/blob/7d97fe7fec8ba838f71c995101ddfbe621e332cb/README.md#L60"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/osv-scanner/commit/7d97fe7fec8ba838f71c995101ddfbe621e332cb",
        "occurred_at": "2026-12-30T00:37:35Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/osv-scanner/blob/7d97fe7fec8ba838f71c995101ddfbe621e332cb/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/osv-scanner/blob/7d97fe7fec8ba838f71c995101ddfbe621e332cb/README.md#L60"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/osv-scanner"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "check-project-dependencies-against-published-advisories-list-components-upd",
        "automated-testing"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/osv-scanner",
    "repo_node_id": "R_kgDOIbbQxA",
    "stargazers_count": 11911,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/osv-scanner"
  }
}
```

</details>
