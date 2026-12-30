# spring-ai-alibaba

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/spring-ai-alibaba](https://github.com/alibaba/spring-ai-alibaba)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 11301 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

把多个智能体编排成带状态的决策图，用离线退款样例检查路由与审批结果。

### 环境要求

示例环境为 Java, Maven, Spring AI Alibaba。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/spring-ai-alibaba/blob/f4af096b5ec250a3d4b54b14db7fb101276be9e7/README.md)。

### 使用限制

先安装本地 starter 与 BOM，示例用确定性模型模拟审批，不执行付款。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/spring-ai-alibaba/blob/f4af096b5ec250a3d4b54b14db7fb101276be9e7/examples/graphengineering/README.md#L9)，按示例准备输入和参数。入口为 `AgentScopeRefundGraphExample`。
2. 核对 order-42 的返回值是否为 eligible=true。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/spring-ai-alibaba)于 2026-12-30T14:29:16Z 记录 11301 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/alibaba/spring-ai-alibaba/commit/f4af096b5ec250a3d4b54b14db7fb101276be9e7)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compose agents into a stateful decision graph and check routing in an offline refund review.

### Requirements

The example uses Java, Maven, Spring AI Alibaba. See the [project guide at the reviewed revision](https://github.com/alibaba/spring-ai-alibaba/blob/f4af096b5ec250a3d4b54b14db7fb101276be9e7/README.md) for setup details.

### Limitations

Install the local starter and BOM first. Deterministic models simulate approval without moving funds.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/spring-ai-alibaba/blob/f4af096b5ec250a3d4b54b14db7fb101276be9e7/examples/graphengineering/README.md#L9) to prepare the inputs and arguments for `AgentScopeRefundGraphExample`.
2. Check that the decision for order-42 has eligible=true.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/spring-ai-alibaba) snapshot at 2026-12-30T14:29:16Z recorded 11301 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/alibaba/spring-ai-alibaba/commit/f4af096b5ec250a3d4b54b14db7fb101276be9e7) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "spring-ai-alibaba",
    "name": "spring-ai-alibaba",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/spring-ai-alibaba",
    "repo_node_id": "R_kgDOMuwn5A",
    "category": "ai",
    "summary": {
      "zh-CN": "把多个智能体编排成带状态的决策图，用离线退款样例检查路由与审批结果。",
      "en": "Compose agents into a stateful decision graph and check routing in an offline refund review."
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
        "zh-CN": "把多个智能体编排成带状态的决策图，用离线退款样例检查路由与审批结果。",
        "en": "Compose agents into a stateful decision graph and check routing in an offline refund review."
      },
      "source_url": "https://github.com/alibaba/spring-ai-alibaba/blob/f4af096b5ec250a3d4b54b14db7fb101276be9e7/examples/graphengineering/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/spring-ai-alibaba/commit/f4af096b5ec250a3d4b54b14db7fb101276be9e7",
        "occurred_at": "2026-12-30T02:39:12Z",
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
        "url": "https://github.com/alibaba/spring-ai-alibaba/blob/f4af096b5ec250a3d4b54b14db7fb101276be9e7/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/spring-ai-alibaba/blob/f4af096b5ec250a3d4b54b14db7fb101276be9e7/examples/graphengineering/README.md#L9"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/spring-ai-alibaba"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "graph-workflows",
        "agent-orchestration"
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
      "callable_entrypoint": "AgentScopeRefundGraphExample",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/spring-ai-alibaba",
    "stargazers_count": 11301,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/spring-ai-alibaba",
    "repo_node_id": "R_kgDOMuwn5A",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
