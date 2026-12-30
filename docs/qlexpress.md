# QLExpress

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/QLExpress](https://github.com/alibaba/QLExpress)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5663 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

用 Java 对流程中的表达式求值，把上下文变量和自定义函数转换为规则判断结果。

### 环境要求

示例环境为 JDK 8+, QLExpress 4。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/QLExpress/blob/5007e46d2ad6f34eb37152d028315175ddf41127/README.adoc)。

### 使用限制

表达式引用的变量要由调用方提供，自定义函数需先注册。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/QLExpress/blob/5007e46d2ad6f34eb37152d028315175ddf41127/README.adoc#L135)，按示例准备输入和参数。入口为 `express4Runner.execute`。
2. 给 a、b 和 c 填入已知值，用手算结果核对运算优先级。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/QLExpress)于 2026-12-30T14:29:16Z 记录 5663 Star，达到 1,000 Star 的收录门槛。[2026-11-07 的提交](https://github.com/alibaba/QLExpress/commit/5007e46d2ad6f34eb37152d028315175ddf41127)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Evaluate workflow expressions in Java using context variables and custom functions to compute rule outcomes.

### Requirements

The example uses JDK 8+, QLExpress 4. See the [project guide at the reviewed revision](https://github.com/alibaba/QLExpress/blob/5007e46d2ad6f34eb37152d028315175ddf41127/README.adoc) for setup details.

### Limitations

Supply variables in the evaluation context and register custom functions before use.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/QLExpress/blob/5007e46d2ad6f34eb37152d028315175ddf41127/README.adoc#L135) to prepare the inputs and arguments for `express4Runner.execute`.
2. Assign known values to a, b and c and compare the operator precedence with a hand calculation.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/QLExpress) snapshot at 2026-12-30T14:29:16Z recorded 5663 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-07](https://github.com/alibaba/QLExpress/commit/5007e46d2ad6f34eb37152d028315175ddf41127) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "qlexpress",
    "name": "QLExpress",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/QLExpress",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NTA0ODc3OQ==",
    "category": "development",
    "summary": {
      "zh-CN": "用 Java 对流程中的表达式求值，把上下文变量和自定义函数转换为规则判断结果。",
      "en": "Evaluate workflow expressions in Java using context variables and custom functions to compute rule outcomes."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 Java 对流程中的表达式求值，把上下文变量和自定义函数转换为规则判断结果。",
        "en": "Evaluate workflow expressions in Java using context variables and custom functions to compute rule outcomes."
      },
      "source_url": "https://github.com/alibaba/QLExpress/blob/5007e46d2ad6f34eb37152d028315175ddf41127/README.adoc#L135"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/QLExpress/commit/5007e46d2ad6f34eb37152d028315175ddf41127",
        "occurred_at": "2026-11-07T11:20:57Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/alibaba/QLExpress/blob/5007e46d2ad6f34eb37152d028315175ddf41127/README.adoc"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/QLExpress/blob/5007e46d2ad6f34eb37152d028315175ddf41127/README.adoc#L135"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/QLExpress"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "expression-evaluation",
        "custom-functions"
      ],
      "inputs": [
        "text",
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "express4Runner.execute",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/QLExpress",
    "stargazers_count": 5663,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/QLExpress",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NTA0ODc3OQ==",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
