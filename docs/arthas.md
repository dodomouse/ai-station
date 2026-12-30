# arthas

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/arthas](https://github.com/alibaba/arthas)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 37668 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

连接运行中的 Java 服务，查看线程和内存指标，定位推理网关的性能瓶颈。

### 环境要求

示例环境为 JDK 8+, Arthas 4.x。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/arthas/blob/583fb45726236bc3b2a5ce914c175e81650e78fd/README.md)。

### 使用限制

需要访问目标 JVM 的权限，启动后必须选对进程。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/arthas/blob/583fb45726236bc3b2a5ce914c175e81650e78fd/README.md#L55)，按示例准备输入和参数。入口为 `java -jar arthas-boot.jar`。
2. 在测试 JVM 中查看 dashboard，核对线程状态、堆内存与垃圾回收统计。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/arthas)于 2026-12-30T14:29:16Z 记录 37668 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/alibaba/arthas/commit/583fb45726236bc3b2a5ce914c175e81650e78fd)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Attach to a running JVM to inspect threads and memory and diagnose Java inference gateway performance.

### Requirements

The example uses JDK 8+, Arthas 4.x. See the [project guide at the reviewed revision](https://github.com/alibaba/arthas/blob/583fb45726236bc3b2a5ce914c175e81650e78fd/README.md) for setup details.

### Limitations

Access to the target JVM is required. Select the intended process at startup.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/arthas/blob/583fb45726236bc3b2a5ce914c175e81650e78fd/README.md#L55) to prepare the inputs and arguments for `java -jar arthas-boot.jar`.
2. Open the dashboard on a test JVM and inspect threads, heap usage and garbage collection.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/arthas) snapshot at 2026-12-30T14:29:16Z recorded 37668 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/alibaba/arthas/commit/583fb45726236bc3b2a5ce914c175e81650e78fd) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "arthas",
    "name": "arthas",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/arthas",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDY2MzM1ODk=",
    "category": "operations",
    "summary": {
      "zh-CN": "连接运行中的 Java 服务，查看线程和内存指标，定位推理网关的性能瓶颈。",
      "en": "Attach to a running JVM to inspect threads and memory and diagnose Java inference gateway performance."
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
        "zh-CN": "连接运行中的 Java 服务，查看线程和内存指标，定位推理网关的性能瓶颈。",
        "en": "Attach to a running JVM to inspect threads and memory and diagnose Java inference gateway performance."
      },
      "source_url": "https://github.com/alibaba/arthas/blob/583fb45726236bc3b2a5ce914c175e81650e78fd/README.md#L55"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/arthas/commit/583fb45726236bc3b2a5ce914c175e81650e78fd",
        "occurred_at": "2026-12-28T00:45:53Z",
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
        "url": "https://github.com/alibaba/arthas/blob/583fb45726236bc3b2a5ce914c175e81650e78fd/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/arthas/blob/583fb45726236bc3b2a5ce914c175e81650e78fd/README.md#L55"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/arthas"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "jvm-diagnostics",
        "runtime-profiling"
      ],
      "inputs": [
        "system-metrics"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "java -jar arthas-boot.jar",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/arthas",
    "stargazers_count": 37668,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/arthas",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDY2MzM1ODk=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
