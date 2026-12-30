# xquic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/xquic](https://github.com/alibaba/xquic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1945 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

实现 QUIC 与 HTTP/3 客户端和服务端，通过测试脚本验证网络传输。

### 环境要求

示例环境为 CMake, libevent, BoringSSL / BabaSSL。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/xquic/blob/f30e66b460f5a713125eb0d78242e10e83170b02/README.md)。

### 使用限制

先按指南编译依赖和测试目标，再从构建目录执行脚本。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/xquic/blob/f30e66b460f5a713125eb0d78242e10e83170b02/README.md#L159)，按示例准备输入和参数。入口为 `bash ../scripts/xquic_test.sh`。
2. 检查传输测试结果，按平台记录失败的协议用例。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/xquic)于 2026-12-30T14:29:16Z 记录 1945 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/alibaba/xquic/commit/f30e66b460f5a713125eb0d78242e10e83170b02)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Implement QUIC and HTTP/3 clients and servers and exercise network transport with the test runner.

### Requirements

The example uses CMake, libevent, BoringSSL / BabaSSL. See the [project guide at the reviewed revision](https://github.com/alibaba/xquic/blob/f30e66b460f5a713125eb0d78242e10e83170b02/README.md) for setup details.

### Limitations

Build dependencies and test targets before invoking the script from the build directory.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/xquic/blob/f30e66b460f5a713125eb0d78242e10e83170b02/README.md#L159) to prepare the inputs and arguments for `bash ../scripts/xquic_test.sh`.
2. Inspect the transport tests and record platform-specific failures.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/xquic) snapshot at 2026-12-30T14:29:16Z recorded 1945 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/alibaba/xquic/commit/f30e66b460f5a713125eb0d78242e10e83170b02) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "xquic",
    "name": "xquic",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/xquic",
    "repo_node_id": "R_kgDOGVQvXw",
    "category": "development",
    "summary": {
      "zh-CN": "实现 QUIC 与 HTTP/3 客户端和服务端，通过测试脚本验证网络传输。",
      "en": "Implement QUIC and HTTP/3 clients and servers and exercise network transport with the test runner."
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
        "zh-CN": "实现 QUIC 与 HTTP/3 客户端和服务端，通过测试脚本验证网络传输。",
        "en": "Implement QUIC and HTTP/3 clients and servers and exercise network transport with the test runner."
      },
      "source_url": "https://github.com/alibaba/xquic/blob/f30e66b460f5a713125eb0d78242e10e83170b02/README.md#L159"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/xquic/commit/f30e66b460f5a713125eb0d78242e10e83170b02",
        "occurred_at": "2026-12-30T12:38:53Z",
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
        "url": "https://github.com/alibaba/xquic/blob/f30e66b460f5a713125eb0d78242e10e83170b02/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/xquic/blob/f30e66b460f5a713125eb0d78242e10e83170b02/README.md#L159"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/xquic"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk",
        "cli"
      ],
      "capabilities": [
        "quic-transport",
        "http3-testing"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "bash ../scripts/xquic_test.sh",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/xquic",
    "stargazers_count": 1945,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/xquic",
    "repo_node_id": "R_kgDOGVQvXw",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
