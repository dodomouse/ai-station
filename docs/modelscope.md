# modelscope

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[modelscope/modelscope](https://github.com/modelscope/modelscope)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 9277 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

通过任务名加载预训练模型，例如分离人像前景并返回带透明度的结果。

### 环境要求

示例环境为 Python, ModelScope, OpenCV。安装与配置参见[对应版本的项目说明](https://github.com/modelscope/modelscope/blob/ca7e23757f07ca2a5161e8bf52f07b259e7c5426/README.md)。

### 使用限制

各产线的推理框架和输入不同，首次加载需要取得对应模型文件。

### 开始使用

1. 打开[上游用法](https://github.com/modelscope/modelscope/blob/ca7e23757f07ca2a5161e8bf52f07b259e7c5426/README.md#L152)，按示例准备输入和参数。入口为 `pipeline('portrait-matting')`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/modelscope/modelscope)于 2026-12-30T14:29:16Z 记录 9277 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/modelscope/modelscope/commit/ca7e23757f07ca2a5161e8bf52f07b259e7c5426)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Load pretrained pipelines by task name, for example to separate portrait foregrounds and return an alpha matte.

### Requirements

The example uses Python, ModelScope, OpenCV. See the [project guide at the reviewed revision](https://github.com/modelscope/modelscope/blob/ca7e23757f07ca2a5161e8bf52f07b259e7c5426/README.md) for setup details.

### Limitations

Pipelines have distinct runtime and input requirements. Obtain the corresponding weights before use.

### Getting started

1. Follow the [upstream example](https://github.com/modelscope/modelscope/blob/ca7e23757f07ca2a5161e8bf52f07b259e7c5426/README.md#L152) to prepare the inputs and arguments for `pipeline('portrait-matting')`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/modelscope/modelscope) snapshot at 2026-12-30T14:29:16Z recorded 9277 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/modelscope/modelscope/commit/ca7e23757f07ca2a5161e8bf52f07b259e7c5426) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "modelscope",
    "name": "modelscope",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "modelscope/modelscope",
    "repo_node_id": "R_kgDOHtk6CA",
    "category": "media",
    "summary": {
      "zh-CN": "通过任务名加载预训练模型，例如分离人像前景并返回带透明度的结果。",
      "en": "Load pretrained pipelines by task name, for example to separate portrait foregrounds and return an alpha matte."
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
        "zh-CN": "通过任务名加载预训练模型，例如分离人像前景并返回带透明度的结果。",
        "en": "Load pretrained pipelines by task name, for example to separate portrait foregrounds and return an alpha matte."
      },
      "source_url": "https://github.com/modelscope/modelscope/blob/ca7e23757f07ca2a5161e8bf52f07b259e7c5426/README.md#L152"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/modelscope/modelscope/commit/ca7e23757f07ca2a5161e8bf52f07b259e7c5426",
        "occurred_at": "2026-12-29T17:34:21Z",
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
        "url": "https://github.com/modelscope/modelscope/blob/ca7e23757f07ca2a5161e8bf52f07b259e7c5426/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/modelscope/modelscope/blob/ca7e23757f07ca2a5161e8bf52f07b259e7c5426/README.md#L152"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/modelscope/modelscope"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "portrait-matting",
        "model-pipelines"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "pipeline('portrait-matting')",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "modelscope/modelscope",
    "stargazers_count": 9277,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/modelscope/modelscope",
    "repo_node_id": "R_kgDOHtk6CA",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
