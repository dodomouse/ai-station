# pipcook

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/pipcook](https://github.com/alibaba/pipcook)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2591 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

按 JSON 流程配置训练 MobileNet 图像分类器，并从导出目录执行预测。

### 环境要求

示例环境为 Node.js, npm, @pipcook/cli。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/pipcook/blob/dcac2cfdee76fa999befefbcee29f325247ef0a2/README.md)。

### 使用限制

示例依赖外部流程文件和训练数据，旧版依赖需核对本机兼容性。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/pipcook/blob/dcac2cfdee76fa999befefbcee29f325247ef0a2/README.md#L102)，按示例准备输入和参数。入口为 `pipcook train`。
2. 用训练得到的目录运行 pipcook predict，对照测试图片检查标签。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/pipcook)于 2026-12-30T14:29:16Z 记录 2591 Star，达到 1,000 Star 的收录门槛。[2026-12-26 的PR](https://github.com/alibaba/pipcook/pull/979)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Train a MobileNet image classifier from a JSON pipeline and predict from the exported directory.

### Requirements

The example uses Node.js, npm, @pipcook/cli. See the [project guide at the reviewed revision](https://github.com/alibaba/pipcook/blob/dcac2cfdee76fa999befefbcee29f325247ef0a2/README.md) for setup details.

### Limitations

The example fetches an external pipeline and training data. Check local compatibility with its older dependencies.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/pipcook/blob/dcac2cfdee76fa999befefbcee29f325247ef0a2/README.md#L102) to prepare the inputs and arguments for `pipcook train`.
2. Run pipcook predict on the training output and check the label for a test image.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/pipcook) snapshot at 2026-12-30T14:29:16Z recorded 2591 Stars, meeting the 1,000-Star threshold. The [PR dated 2026-12-26](https://github.com/alibaba/pipcook/pull/979) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "pipcook",
    "name": "pipcook",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/pipcook",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjYwMDA3OTQ=",
    "category": "ai",
    "summary": {
      "zh-CN": "按 JSON 流程配置训练 MobileNet 图像分类器，并从导出目录执行预测。",
      "en": "Train a MobileNet image classifier from a JSON pipeline and predict from the exported directory."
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
        "zh-CN": "按 JSON 流程配置训练 MobileNet 图像分类器，并从导出目录执行预测。",
        "en": "Train a MobileNet image classifier from a JSON pipeline and predict from the exported directory."
      },
      "source_url": "https://github.com/alibaba/pipcook/blob/dcac2cfdee76fa999befefbcee29f325247ef0a2/README.md#L102"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/alibaba/pipcook/pull/979",
        "occurred_at": "2026-12-26T18:40:39Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的PR。",
          "en": "This PR falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/alibaba/pipcook/blob/dcac2cfdee76fa999befefbcee29f325247ef0a2/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/pipcook/blob/dcac2cfdee76fa999befefbcee29f325247ef0a2/README.md#L102"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/pipcook"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "image-classifier-training",
        "web-ml-pipelines"
      ],
      "inputs": [
        "image",
        "json-yaml"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "pipcook train",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/pipcook",
    "stargazers_count": 2591,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/pipcook",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjYwMDA3OTQ=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
