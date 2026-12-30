# PaddleClas

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PaddlePaddle/PaddleClas](https://github.com/PaddlePaddle/PaddleClas)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5869 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

用花卉数据训练或微调图像分类器，再对单张图片预测类别。

### 环境要求

示例环境为 Python, PaddlePaddle, PaddleClas。安装与配置参见[对应版本的项目说明](https://github.com/PaddlePaddle/PaddleClas/blob/202ac79a99aa368f2c95cb1871bbc11574f685da/README_ch.md)。

### 使用限制

推理时 YAML 中的模型结构要匹配训练权重，并另行指定图片路径。

### 开始使用

1. 打开[上游用法](https://github.com/PaddlePaddle/PaddleClas/blob/202ac79a99aa368f2c95cb1871bbc11574f685da/docs/zh_CN/quick_start/quick_start_classification_new_user.md#L180)，按示例准备输入和参数。入口为 `python tools/infer.py`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/PaddlePaddle/PaddleClas)于 2026-12-30T14:29:13Z 记录 5869 Star，达到 1,000 Star 的收录门槛。[2026-10-09 的提交](https://github.com/PaddlePaddle/PaddleClas/commit/202ac79a99aa368f2c95cb1871bbc11574f685da)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Train or fine-tune a flower classifier and predict a label for a single image.

### Requirements

The example uses Python, PaddlePaddle, PaddleClas. See the [project guide at the reviewed revision](https://github.com/PaddlePaddle/PaddleClas/blob/202ac79a99aa368f2c95cb1871bbc11574f685da/README_ch.md) for setup details.

### Limitations

Use a YAML architecture matching the trained weights and supply a separate image path.

### Getting started

1. Follow the [upstream example](https://github.com/PaddlePaddle/PaddleClas/blob/202ac79a99aa368f2c95cb1871bbc11574f685da/docs/zh_CN/quick_start/quick_start_classification_new_user.md#L180) to prepare the inputs and arguments for `python tools/infer.py`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/PaddlePaddle/PaddleClas) snapshot at 2026-12-30T14:29:13Z recorded 5869 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-09](https://github.com/PaddlePaddle/PaddleClas/commit/202ac79a99aa368f2c95cb1871bbc11574f685da) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "paddleclas",
    "name": "PaddleClas",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "PaddlePaddle/PaddleClas",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTEyMDExNjk=",
    "category": "media",
    "summary": {
      "zh-CN": "用花卉数据训练或微调图像分类器，再对单张图片预测类别。",
      "en": "Train or fine-tune a flower classifier and predict a label for a single image."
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
        "zh-CN": "用花卉数据训练或微调图像分类器，再对单张图片预测类别。",
        "en": "Train or fine-tune a flower classifier and predict a label for a single image."
      },
      "source_url": "https://github.com/PaddlePaddle/PaddleClas/blob/202ac79a99aa368f2c95cb1871bbc11574f685da/docs/zh_CN/quick_start/quick_start_classification_new_user.md#L180"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PaddlePaddle/PaddleClas/commit/202ac79a99aa368f2c95cb1871bbc11574f685da",
        "occurred_at": "2026-10-09T14:05:02Z",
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
        "url": "https://github.com/PaddlePaddle/PaddleClas/blob/202ac79a99aa368f2c95cb1871bbc11574f685da/README_ch.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/PaddlePaddle/PaddleClas/blob/202ac79a99aa368f2c95cb1871bbc11574f685da/docs/zh_CN/quick_start/quick_start_classification_new_user.md#L180"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/PaddlePaddle/PaddleClas"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "image-classification",
        "transfer-learning"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "python tools/infer.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "PaddlePaddle/PaddleClas",
    "stargazers_count": 5869,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/PaddlePaddle/PaddleClas",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTEyMDExNjk=",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
