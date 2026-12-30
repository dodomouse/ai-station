# trt-samples-for-hackathon-cn

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/trt-samples-for-hackathon-cn](https://github.com/NVIDIA/trt-samples-for-hackathon-cn)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1679 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用等价的 Python 和 C++ 示例学习构建 TensorRT 网络、分配缓冲区与执行推理。

### 环境要求

示例环境为 Python 3, TensorRT 10 / 11, NumPy, cuda.bindings。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/trt-samples-for-hackathon-cn/blob/4ab69af5ef4468b0202e649ad92c6a020e5ecba4/README.md)。

### 使用限制

在 cookbook/01-SimpleDemo 中使用带连字符的真实文件名，目录说明中的下划线写法与此版本不符。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/trt-samples-for-hackathon-cn/blob/4ab69af5ef4468b0202e649ad92c6a020e5ecba4/cookbook/01-SimpleDemo/main-numpy.py#L31)，按示例准备输入和参数。入口为 `python3 main-numpy.py`。
2. 完成一个独立示例，对照文档核对中间结果并记录环境差异。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/trt-samples-for-hackathon-cn)于 2026-12-30T14:29:20Z 记录 1679 Star，达到 1,000 Star 的收录门槛。[2026-11-06 的提交](https://github.com/NVIDIA/trt-samples-for-hackathon-cn/commit/4ab69af5ef4468b0202e649ad92c6a020e5ecba4)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Learn to build TensorRT networks, manage buffers and run inference with equivalent Python and C++ examples.

### Requirements

The example uses Python 3, TensorRT 10 / 11, NumPy, cuda.bindings. See the [project guide at the reviewed revision](https://github.com/NVIDIA/trt-samples-for-hackathon-cn/blob/4ab69af5ef4468b0202e649ad92c6a020e5ecba4/README.md) for setup details.

### Limitations

Use the hyphenated filename in cookbook/01-SimpleDemo. The guide spells it with an underscore in this revision.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/trt-samples-for-hackathon-cn/blob/4ab69af5ef4468b0202e649ad92c6a020e5ecba4/cookbook/01-SimpleDemo/main-numpy.py#L31) to prepare the inputs and arguments for `python3 main-numpy.py`.
2. Complete one standalone example and compare intermediate results with the guide, recording any environment differences.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/trt-samples-for-hackathon-cn) snapshot at 2026-12-30T14:29:20Z recorded 1679 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-06](https://github.com/NVIDIA/trt-samples-for-hackathon-cn/commit/4ab69af5ef4468b0202e649ad92c6a020e5ecba4) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "trt-samples-for-hackathon-cn",
    "name": "trt-samples-for-hackathon-cn",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/trt-samples-for-hackathon-cn",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDkzMDMzMTA=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "用等价的 Python 和 C++ 示例学习构建 TensorRT 网络、分配缓冲区与执行推理。",
      "en": "Learn to build TensorRT networks, manage buffers and run inference with equivalent Python and C++ examples."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用等价的 Python 和 C++ 示例学习构建 TensorRT 网络、分配缓冲区与执行推理。",
        "en": "Learn to build TensorRT networks, manage buffers and run inference with equivalent Python and C++ examples."
      },
      "source_url": "https://github.com/NVIDIA/trt-samples-for-hackathon-cn/blob/4ab69af5ef4468b0202e649ad92c6a020e5ecba4/cookbook/01-SimpleDemo/main-numpy.py#L31"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/trt-samples-for-hackathon-cn/commit/4ab69af5ef4468b0202e649ad92c6a020e5ecba4",
        "occurred_at": "2026-11-06T07:26:01Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVIDIA/trt-samples-for-hackathon-cn/blob/4ab69af5ef4468b0202e649ad92c6a020e5ecba4/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/trt-samples-for-hackathon-cn/blob/4ab69af5ef4468b0202e649ad92c6a020e5ecba4/cookbook/01-SimpleDemo/main-numpy.py#L31"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/trt-samples-for-hackathon-cn"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "tensorrt-tutorials",
        "inference-buffer-management"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python3 main-numpy.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/trt-samples-for-hackathon-cn",
    "stargazers_count": 1679,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/trt-samples-for-hackathon-cn",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNDkzMDMzMTA=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
