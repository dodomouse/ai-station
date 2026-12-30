# RustTraining

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/RustTraining](https://github.com/microsoft/RustTraining)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 15218 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

从源码构建 Rust 培训教材，练习所有权和类型系统。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/RustTraining/blob/26145f05b476acac57f3f1be69c730f7f0cd5fda/README.md)了解技术资料。
- **输入与输出**　Markdown → 源代码

### 环境要求

示例使用 Rust + Cargo + mdBook。

### 使用限制

各课的示例环境相互独立，先检查所选练习的依赖和服务凭据。

### 开始使用

1. 参照 [`cargo xtask build`](https://github.com/microsoft/RustTraining/blob/26145f05b476acac57f3f1be69c730f7f0cd5fda/README.md#L94) 核对所需文件和配置。
2. 选一课，完成练习并对照参考实现。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/RustTraining) 在 2026-12-30T14:29:26Z 记录了 15218 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-24T22:36:24Z · commit](https://github.com/microsoft/RustTraining/commit/26145f05b476acac57f3f1be69c730f7f0cd5fda)。

本次为文档复核，未安装或运行上游项目。

## English

Build the Rust training books and practice ownership and type-system concepts.

### Features

- [Upstream reference](https://github.com/microsoft/RustTraining/blob/26145f05b476acac57f3f1be69c730f7f0cd5fda/README.md) · documentation
- **Inputs and outputs**　Markdown → code

### Requirements

The example uses Rust + Cargo + mdBook.

### Limitations

Check dependencies and service credentials for the chosen exercise. Lessons can use different environments.

### Getting started

1. Open the upstream instructions at [`cargo xtask build`](https://github.com/microsoft/RustTraining/blob/26145f05b476acac57f3f1be69c730f7f0cd5fda/README.md#L94) and check the settings for that revision.
2. Complete one exercise and compare your solution with its reference.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/RustTraining) recorded 15218 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-24T22:36:24Z](https://github.com/microsoft/RustTraining/commit/26145f05b476acac57f3f1be69c730f7f0cd5fda).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rusttraining",
    "name": "RustTraining",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/RustTraining",
    "repo_node_id": "R_kgDORlyF6g",
    "category": "knowledge",
    "summary": {
      "zh-CN": "从源码构建 Rust 培训教材，练习所有权和类型系统。",
      "en": "Build the Rust training books and practice ownership and type-system concepts."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从源码构建 Rust 培训教材，练习所有权和类型系统。上游示例或接入说明见 cargo xtask build。",
        "en": "Build the Rust training books and practice ownership and type-system concepts. See cargo xtask build in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/RustTraining/blob/26145f05b476acac57f3f1be69c730f7f0cd5fda/README.md#L94"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/RustTraining/commit/26145f05b476acac57f3f1be69c730f7f0cd5fda",
        "occurred_at": "2026-10-24T22:36:24Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/RustTraining/blob/26145f05b476acac57f3f1be69c730f7f0cd5fda/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/RustTraining/blob/26145f05b476acac57f3f1be69c730f7f0cd5fda/README.md#L94"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/RustTraining"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "build-rust-training-books-practice-ownership-type-system-concepts",
        "guided-programming-exercises"
      ],
      "inputs": [
        "markdown"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/RustTraining",
    "repo_node_id": "R_kgDORlyF6g",
    "stargazers_count": 15218,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/RustTraining"
  }
}
```

</details>
