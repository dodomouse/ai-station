# compileflow

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/compileflow](https://github.com/alibaba/compileflow)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 1995 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

从命令行运行带依赖的流程，修改输入并对比报价规则的执行结果。

### 环境要求

示例环境为 Java 17, Maven Wrapper。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/compileflow/blob/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1/README.md)。

### 使用限制

在仓库根目录执行，Java 与 Maven Wrapper 应使用相同的受支持 JDK。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/compileflow/blob/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1/README.md#L76)，按示例准备输入和参数。入口为 `./cf demo`。
2. 修改 customerTier，再比较两次运行的报价、分支和执行记录。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/compileflow)于 2026-12-30T14:29:16Z 记录 1995 Star，达到 1,000 Star 的收录门槛。[2026-12-27 的提交](https://github.com/alibaba/compileflow/commit/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Run dependent workflows from the CLI and compare pricing rule outcomes as inputs change.

### Requirements

The example uses Java 17, Maven Wrapper. See the [project guide at the reviewed revision](https://github.com/alibaba/compileflow/blob/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1/README.md) for setup details.

### Limitations

Run from the repository root and align Java and the Maven wrapper on a supported JDK.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/compileflow/blob/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1/README.md#L76) to prepare the inputs and arguments for `./cf demo`.
2. Change customerTier and compare the resulting quotes, branches and execution records.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/compileflow) snapshot at 2026-12-30T14:29:16Z recorded 1995 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-27](https://github.com/alibaba/compileflow/commit/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "compileflow",
    "name": "compileflow",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/compileflow",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzk1NDM1ODM=",
    "category": "automation",
    "summary": {
      "zh-CN": "从命令行运行带依赖的流程，修改输入并对比报价规则的执行结果。",
      "en": "Run dependent workflows from the CLI and compare pricing rule outcomes as inputs change."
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
        "zh-CN": "从命令行运行带依赖的流程，修改输入并对比报价规则的执行结果。",
        "en": "Run dependent workflows from the CLI and compare pricing rule outcomes as inputs change."
      },
      "source_url": "https://github.com/alibaba/compileflow/blob/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1/README.md#L76"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/compileflow/commit/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1",
        "occurred_at": "2026-12-27T05:22:48Z",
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
        "url": "https://github.com/alibaba/compileflow/blob/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/compileflow/blob/1c9ef45c4243a4a1b46a2c630621e1b3d5a244c1/README.md#L76"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/compileflow"
      }
    ],
    "ai_profile": {
      "subdomain": "workflow-scheduling-iot",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "workflow-execution",
        "contract-comparison"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos"
      ],
      "callable_entrypoint": "./cf demo",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/compileflow",
    "stargazers_count": 1995,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/compileflow",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzk1NDM1ODM=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
