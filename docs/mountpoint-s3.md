# mountpoint-s3

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/mountpoint-s3](https://github.com/awslabs/mountpoint-s3)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 5827 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

把 S3 存储桶挂载到本地路径，按文件读取训练数据。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/mountpoint-s3/blob/14f1e4568448c0bc8fc485e60c0e455e5519aa0b/README.md)了解命令行。
- **输入与输出**　网页 → 二进制文件

### 环境要求

示例使用 Linux + S3 + Mountpoint。

### 使用限制

文件系统语义与 POSIX 有差异，不能依赖目录重命名或符号链接。

### 开始使用

1. 参照 [`mount-s3 amzn-s3-demo-bucket /path/to/mount`](https://github.com/awslabs/mountpoint-s3/blob/14f1e4568448c0bc8fc485e60c0e455e5519aa0b/README.md#L58) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/mountpoint-s3) 在 2026-12-30T14:29:18Z 记录了 5827 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:40:11Z · commit](https://github.com/awslabs/mountpoint-s3/commit/14f1e4568448c0bc8fc485e60c0e455e5519aa0b)。

本次为文档复核，未安装或运行上游项目。

## English

Mount S3 buckets at local paths and read training data through file operations.

### Features

- [Upstream reference](https://github.com/awslabs/mountpoint-s3/blob/14f1e4568448c0bc8fc485e60c0e455e5519aa0b/README.md) · CLI
- **Inputs and outputs**　pages → binaries

### Requirements

The example uses Linux + S3 + Mountpoint.

### Limitations

File semantics differ from POSIX. Avoid relying on directory renames or symbolic links.

### Getting started

1. Open the upstream instructions at [`mount-s3 amzn-s3-demo-bucket /path/to/mount`](https://github.com/awslabs/mountpoint-s3/blob/14f1e4568448c0bc8fc485e60c0e455e5519aa0b/README.md#L58) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/mountpoint-s3) recorded 5827 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:40:11Z](https://github.com/awslabs/mountpoint-s3/commit/14f1e4568448c0bc8fc485e60c0e455e5519aa0b).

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
    "id": "mountpoint-s3",
    "name": "mountpoint-s3",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/mountpoint-s3",
    "repo_node_id": "R_kgDOH3Safw",
    "category": "operations",
    "summary": {
      "zh-CN": "把 S3 存储桶挂载到本地路径，按文件读取训练数据。",
      "en": "Mount S3 buckets at local paths and read training data through file operations."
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
        "zh-CN": "把 S3 存储桶挂载到本地路径，按文件读取训练数据。上游示例或接入说明见 mount-s3 amzn-s3-demo-bucket /path/to/mount。",
        "en": "Mount S3 buckets at local paths and read training data through file operations. See mount-s3 amzn-s3-demo-bucket /path/to/mount in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/mountpoint-s3/blob/14f1e4568448c0bc8fc485e60c0e455e5519aa0b/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/mountpoint-s3/commit/14f1e4568448c0bc8fc485e60c0e455e5519aa0b",
        "occurred_at": "2026-12-30T13:40:11Z",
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
        "url": "https://github.com/awslabs/mountpoint-s3/blob/14f1e4568448c0bc8fc485e60c0e455e5519aa0b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/mountpoint-s3/blob/14f1e4568448c0bc8fc485e60c0e455e5519aa0b/README.md#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/mountpoint-s3"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "mount-s3-buckets-at-local-paths-read-training-data-through-file-operations",
        "environment-automation"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": "mount-s3 amzn-s3-demo-bucket /path/to/mount"
    }
  },
  "snapshot": {
    "full_name": "awslabs/mountpoint-s3",
    "repo_node_id": "R_kgDOH3Safw",
    "stargazers_count": 5827,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/mountpoint-s3"
  }
}
```

</details>
