# PaddleX

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PaddlePaddle/PaddleX](https://github.com/PaddlePaddle/PaddleX)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6325 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

按名称加载视觉处理产线，对图片执行识别并导出结构化预测。

### 环境要求

示例环境为 Python, PaddlePaddle, paddlex[base]。安装与配置参见[对应版本的项目说明](https://github.com/PaddlePaddle/PaddleX/blob/248b542ebdb583723705dcadda71f904a8ba64c2/README.md)。

### 使用限制

先用 create_pipeline 替换示例中的产线占位符，按所选任务安装额外依赖。

### 开始使用

1. 打开[上游用法](https://github.com/PaddlePaddle/PaddleX/blob/248b542ebdb583723705dcadda71f904a8ba64c2/README.md#L703)，按示例准备输入和参数。入口为 `pipeline.predict`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/PaddlePaddle/PaddleX)于 2026-12-30T14:29:13Z 记录 6325 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/PaddlePaddle/PaddleX/commit/248b542ebdb583723705dcadda71f904a8ba64c2)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Load a named vision pipeline, run image recognition and export structured predictions.

### Requirements

The example uses Python, PaddlePaddle, paddlex[base]. See the [project guide at the reviewed revision](https://github.com/PaddlePaddle/PaddleX/blob/248b542ebdb583723705dcadda71f904a8ba64c2/README.md) for setup details.

### Limitations

Pass a real pipeline name to create_pipeline and install the extras for that task.

### Getting started

1. Follow the [upstream example](https://github.com/PaddlePaddle/PaddleX/blob/248b542ebdb583723705dcadda71f904a8ba64c2/README.md#L703) to prepare the inputs and arguments for `pipeline.predict`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/PaddlePaddle/PaddleX) snapshot at 2026-12-30T14:29:13Z recorded 6325 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/PaddlePaddle/PaddleX/commit/248b542ebdb583723705dcadda71f904a8ba64c2) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "paddlex",
    "name": "PaddleX",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "PaddlePaddle/PaddleX",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY1MDkwNzM=",
    "category": "media",
    "summary": {
      "zh-CN": "按名称加载视觉处理产线，对图片执行识别并导出结构化预测。",
      "en": "Load a named vision pipeline, run image recognition and export structured predictions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按名称加载视觉处理产线，对图片执行识别并导出结构化预测。",
        "en": "Load a named vision pipeline, run image recognition and export structured predictions."
      },
      "source_url": "https://github.com/PaddlePaddle/PaddleX/blob/248b542ebdb583723705dcadda71f904a8ba64c2/README.md#L703"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PaddlePaddle/PaddleX/commit/248b542ebdb583723705dcadda71f904a8ba64c2",
        "occurred_at": "2026-12-29T12:56:38Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/PaddlePaddle/PaddleX/blob/248b542ebdb583723705dcadda71f904a8ba64c2/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/PaddlePaddle/PaddleX/blob/248b542ebdb583723705dcadda71f904a8ba64c2/README.md#L703"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/PaddlePaddle/PaddleX"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "vision-pipelines",
        "batch-prediction"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "pipeline.predict",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "PaddlePaddle/PaddleX",
    "stargazers_count": 6325,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/PaddlePaddle/PaddleX",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDY1MDkwNzM=",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
