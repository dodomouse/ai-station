# yalantinglibs

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/yalantinglibs](https://github.com/alibaba/yalantinglibs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2199 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

把 C++ 结构体序列化成字节缓冲区，在工具和服务间交换类型化数据。

### 环境要求

示例环境为 C++20, yaLanTingLibs。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/yalantinglibs/blob/7f0074cc09dfe37335da43211fe137b8e67236b0/README.md)。

### 使用限制

较旧编译器仅能构建部分序列化组件，协程网络模块需要 C++20。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/yalantinglibs/blob/7f0074cc09dfe37335da43211fe137b8e67236b0/README.md#L250)，按示例准备输入和参数。入口为 `struct_pack::serialize`。
2. 用一个已知输入调用接口，核对返回值，再检查空输入或异常返回。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/yalantinglibs)于 2026-12-30T14:29:16Z 记录 2199 Star，达到 1,000 Star 的收录门槛。[2026-12-26 的提交](https://github.com/alibaba/yalantinglibs/commit/7f0074cc09dfe37335da43211fe137b8e67236b0)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Serialize C++ structs into byte buffers for typed data exchange between tools and services.

### Requirements

The example uses C++20, yaLanTingLibs. See the [project guide at the reviewed revision](https://github.com/alibaba/yalantinglibs/blob/7f0074cc09dfe37335da43211fe137b8e67236b0/README.md) for setup details.

### Limitations

Older compilers build only selected serialization components. Coroutine networking needs C++20.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/yalantinglibs/blob/7f0074cc09dfe37335da43211fe137b8e67236b0/README.md#L250) to prepare the inputs and arguments for `struct_pack::serialize`.
2. Call the interface with a known input and check the return value, then test an empty input or error response.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/yalantinglibs) snapshot at 2026-12-30T14:29:16Z recorded 2199 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-26](https://github.com/alibaba/yalantinglibs/commit/7f0074cc09dfe37335da43211fe137b8e67236b0) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "yalantinglibs",
    "name": "yalantinglibs",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/yalantinglibs",
    "repo_node_id": "R_kgDOIR59lA",
    "category": "development",
    "summary": {
      "zh-CN": "把 C++ 结构体序列化成字节缓冲区，在工具和服务间交换类型化数据。",
      "en": "Serialize C++ structs into byte buffers for typed data exchange between tools and services."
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
        "zh-CN": "把 C++ 结构体序列化成字节缓冲区，在工具和服务间交换类型化数据。",
        "en": "Serialize C++ structs into byte buffers for typed data exchange between tools and services."
      },
      "source_url": "https://github.com/alibaba/yalantinglibs/blob/7f0074cc09dfe37335da43211fe137b8e67236b0/README.md#L250"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/yalantinglibs/commit/7f0074cc09dfe37335da43211fe137b8e67236b0",
        "occurred_at": "2026-12-26T09:26:57Z",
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
        "url": "https://github.com/alibaba/yalantinglibs/blob/7f0074cc09dfe37335da43211fe137b8e67236b0/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/yalantinglibs/blob/7f0074cc09dfe37335da43211fe137b8e67236b0/README.md#L250"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/yalantinglibs"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "binary-serialization",
        "typed-deserialization"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "struct_pack::serialize",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/yalantinglibs",
    "stargazers_count": 2199,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/yalantinglibs",
    "repo_node_id": "R_kgDOIR59lA",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
