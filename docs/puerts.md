# puerts

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/puerts](https://github.com/Tencent/puerts)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6287 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在 Unity 内执行脚本，调用引擎对象并把结果写到控制台，便于验证生成的场景逻辑。

### 环境要求

示例环境为 Unity, C#, PuerTS, V8。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/puerts/blob/96b219c93ca95eb2e3d62dc6775d82517030c750/README.md)。

### 使用限制

示例选用 V8 后端，用完脚本环境后需调用 Dispose。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/puerts/blob/96b219c93ca95eb2e3d62dc6775d82517030c750/README.md#L57)，按示例准备输入和参数。入口为 `env.Eval`。
2. 按示例构造向量，在 Unity 控制台核对脚本输出的三个分量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/puerts)于 2026-12-30T14:29:14Z 记录 6287 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/Tencent/puerts/commit/96b219c93ca95eb2e3d62dc6775d82517030c750)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Run scripts in Unity, access engine objects and log results to check generated scene logic.

### Requirements

The example uses Unity, C#, PuerTS, V8. See the [project guide at the reviewed revision](https://github.com/Tencent/puerts/blob/96b219c93ca95eb2e3d62dc6775d82517030c750/README.md) for setup details.

### Limitations

The example selects V8. Dispose of the script environment after evaluation.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/puerts/blob/96b219c93ca95eb2e3d62dc6775d82517030c750/README.md#L57) to prepare the inputs and arguments for `env.Eval`.
2. Construct the example vector and check its three components in the Unity console.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/puerts) snapshot at 2026-12-30T14:29:14Z recorded 6287 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/Tencent/puerts/commit/96b219c93ca95eb2e3d62dc6775d82517030c750) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "puerts",
    "name": "puerts",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/puerts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODc3MDY4OTY=",
    "category": "development",
    "summary": {
      "zh-CN": "在 Unity 内执行脚本，调用引擎对象并把结果写到控制台，便于验证生成的场景逻辑。",
      "en": "Run scripts in Unity, access engine objects and log results to check generated scene logic."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Unity 内执行脚本，调用引擎对象并把结果写到控制台，便于验证生成的场景逻辑。",
        "en": "Run scripts in Unity, access engine objects and log results to check generated scene logic."
      },
      "source_url": "https://github.com/Tencent/puerts/blob/96b219c93ca95eb2e3d62dc6775d82517030c750/README.md#L57"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/puerts/commit/96b219c93ca95eb2e3d62dc6775d82517030c750",
        "occurred_at": "2026-12-29T01:39:15Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/puerts/blob/96b219c93ca95eb2e3d62dc6775d82517030c750/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/puerts/blob/96b219c93ca95eb2e3d62dc6775d82517030c750/README.md#L57"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/puerts"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "unity-scripting",
        "script-runtime"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "env.Eval",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/puerts",
    "stargazers_count": 6287,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/puerts",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODc3MDY4OTY=",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
