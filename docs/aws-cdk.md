# aws-cdk

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-cdk](https://github.com/aws/aws-cdk)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 13030 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

用 TypeScript 声明云资源，合成 CloudFormation 模板并比较变更。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-cdk/blob/521f62b5e469e07b25a88750994fd40bae7295cc/README.md)了解命令行、JS/TS接口。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Node.js ≥ 22 + TypeScript + AWS CDK。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`cdk init sample-app --language=typescript`](https://github.com/aws/aws-cdk/blob/521f62b5e469e07b25a88750994fd40bae7295cc/README.md#L90) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-cdk) 在 2026-12-30T14:29:18Z 记录了 13030 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:04:52Z · commit](https://github.com/aws/aws-cdk/commit/521f62b5e469e07b25a88750994fd40bae7295cc)。

本次为文档复核，未安装或运行上游项目。

## English

Define cloud resources in TypeScript and synthesize CloudFormation templates for review.

### Features

- [Upstream reference](https://github.com/aws/aws-cdk/blob/521f62b5e469e07b25a88750994fd40bae7295cc/README.md) · CLI, JS/TS SDK
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Node.js ≥ 22 + TypeScript + AWS CDK.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`cdk init sample-app --language=typescript`](https://github.com/aws/aws-cdk/blob/521f62b5e469e07b25a88750994fd40bae7295cc/README.md#L90) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-cdk) recorded 13030 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:04:52Z](https://github.com/aws/aws-cdk/commit/521f62b5e469e07b25a88750994fd40bae7295cc).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "aws-cdk",
    "name": "aws-cdk",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-cdk",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDU4MDg3Njc=",
    "category": "operations",
    "summary": {
      "zh-CN": "用 TypeScript 声明云资源，合成 CloudFormation 模板并比较变更。",
      "en": "Define cloud resources in TypeScript and synthesize CloudFormation templates for review."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 TypeScript 声明云资源，合成 CloudFormation 模板并比较变更。上游示例或接入说明见 cdk init sample-app --language=typescript。",
        "en": "Define cloud resources in TypeScript and synthesize CloudFormation templates for review. See cdk init sample-app --language=typescript in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-cdk/blob/521f62b5e469e07b25a88750994fd40bae7295cc/README.md#L90"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-cdk/commit/521f62b5e469e07b25a88750994fd40bae7295cc",
        "occurred_at": "2026-12-30T14:04:52Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/aws/aws-cdk/blob/521f62b5e469e07b25a88750994fd40bae7295cc/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-cdk/blob/521f62b5e469e07b25a88750994fd40bae7295cc/README.md#L90"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-cdk"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "define-cloud-resources-typescript-synthesize-cloudformation-templates-revie",
        "environment-automation"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "cdk init sample-app --language=typescript"
    }
  },
  "snapshot": {
    "full_name": "aws/aws-cdk",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDU4MDg3Njc=",
    "stargazers_count": 13030,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-cdk"
  }
}
```

</details>
