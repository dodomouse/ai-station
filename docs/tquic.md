# tquic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/tquic](https://github.com/Tencent/tquic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1458 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

为网络工具配置 QUIC 连接，使用多路径传输和 HTTP/3 交换数据。

### 环境要求

示例环境为 Rust, TQUIC。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/tquic/blob/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d/README.md)。

### 使用限制

配置对象只完成初始化，建立客户端连接还需设置 TLS 与应用协议。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/tquic/blob/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d/src/lib.rs#L371)，按示例准备输入和参数。入口为 `tquic::Config::new()`。
2. 用一个已知输入调用接口，核对返回值，再检查空输入或异常返回。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/tquic)于 2026-12-30T14:29:14Z 记录 1458 Star，达到 1,000 Star 的收录门槛。[2026-10-08 的提交](https://github.com/Tencent/tquic/commit/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Configure QUIC connections for network tools and exchange data using multipath transport and HTTP/3.

### Requirements

The example uses Rust, TQUIC. See the [project guide at the reviewed revision](https://github.com/Tencent/tquic/blob/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d/README.md) for setup details.

### Limitations

Configuration alone does not open a connection. Set up TLS and application protocols for the client.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/tquic/blob/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d/src/lib.rs#L371) to prepare the inputs and arguments for `tquic::Config::new()`.
2. Call the interface with a known input and check the return value, then test an empty input or error response.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/tquic) snapshot at 2026-12-30T14:29:14Z recorded 1458 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-08](https://github.com/Tencent/tquic/commit/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "tquic",
    "name": "tquic",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/tquic",
    "repo_node_id": "R_kgDOKlOCuQ",
    "category": "development",
    "summary": {
      "zh-CN": "为网络工具配置 QUIC 连接，使用多路径传输和 HTTP/3 交换数据。",
      "en": "Configure QUIC connections for network tools and exchange data using multipath transport and HTTP/3."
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
        "zh-CN": "为网络工具配置 QUIC 连接，使用多路径传输和 HTTP/3 交换数据。",
        "en": "Configure QUIC connections for network tools and exchange data using multipath transport and HTTP/3."
      },
      "source_url": "https://github.com/Tencent/tquic/blob/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d/src/lib.rs#L371"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/tquic/commit/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d",
        "occurred_at": "2026-10-08T02:14:32Z",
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
        "url": "https://github.com/Tencent/tquic/blob/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/tquic/blob/938e90adb460b5ff08b2bc6d11a3e1ba52c27a8d/src/lib.rs#L371"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/tquic"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "quic-transport",
        "http3-transport"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "tquic::Config::new()",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/tquic",
    "stargazers_count": 1458,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/tquic",
    "repo_node_id": "R_kgDOKlOCuQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
