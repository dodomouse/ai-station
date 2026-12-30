# Unlimited-OCR

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[baidu/Unlimited-OCR](https://github.com/baidu/Unlimited-OCR)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 33936 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

识别扫描页中的文字，用多页窗口处理长文档并输出连续文本。

### 环境要求

示例环境为 Python 3.10, PyTorch 2.13.0, Transformers 4.52.1, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/baidu/Unlimited-OCR/blob/d6708ae7d6c490f7b15a266bc44955a0f3435f2e/README.md)。

### 使用限制

Transformers 示例以页面图片为输入，处理 PDF 时要先把页面渲染成图像。

### 开始使用

1. 打开[上游用法](https://github.com/baidu/Unlimited-OCR/blob/d6708ae7d6c490f7b15a266bc44955a0f3435f2e/README.md#L95)，按示例准备输入和参数。入口为 `model.infer`。
2. 先选一页包含标题、正文和表格的样本，对照原稿检查顺序与结构。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/baidu/Unlimited-OCR)于 2026-12-30T14:29:13Z 记录 33936 Star，达到 1,000 Star 的收录门槛。[2026-12-24 的提交](https://github.com/baidu/Unlimited-OCR/commit/d6708ae7d6c490f7b15a266bc44955a0f3435f2e)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Transcribe scanned pages and process long documents in page windows to produce continuous text.

### Requirements

The example uses Python 3.10, PyTorch 2.13.0, Transformers 4.52.1, CUDA. See the [project guide at the reviewed revision](https://github.com/baidu/Unlimited-OCR/blob/d6708ae7d6c490f7b15a266bc44955a0f3435f2e/README.md) for setup details.

### Limitations

The Transformers example consumes page images. Render PDF pages before passing them to the model.

### Getting started

1. Follow the [upstream example](https://github.com/baidu/Unlimited-OCR/blob/d6708ae7d6c490f7b15a266bc44955a0f3435f2e/README.md#L95) to prepare the inputs and arguments for `model.infer`.
2. Try a page with headings, body text and a table. Compare the resulting order and structure with the original.

### Review and sources

The [GitHub API](https://api.github.com/repos/baidu/Unlimited-OCR) snapshot at 2026-12-30T14:29:13Z recorded 33936 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-24](https://github.com/baidu/Unlimited-OCR/commit/d6708ae7d6c490f7b15a266bc44955a0f3435f2e) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "unlimited-ocr",
    "name": "Unlimited-OCR",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "baidu/Unlimited-OCR",
    "repo_node_id": "R_kgDOS-KLqg",
    "category": "productivity",
    "summary": {
      "zh-CN": "识别扫描页中的文字，用多页窗口处理长文档并输出连续文本。",
      "en": "Transcribe scanned pages and process long documents in page windows to produce continuous text."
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
        "zh-CN": "识别扫描页中的文字，用多页窗口处理长文档并输出连续文本。",
        "en": "Transcribe scanned pages and process long documents in page windows to produce continuous text."
      },
      "source_url": "https://github.com/baidu/Unlimited-OCR/blob/d6708ae7d6c490f7b15a266bc44955a0f3435f2e/README.md#L95"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/baidu/Unlimited-OCR/commit/d6708ae7d6c490f7b15a266bc44955a0f3435f2e",
        "occurred_at": "2026-12-24T06:53:43Z",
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
        "url": "https://github.com/baidu/Unlimited-OCR/blob/d6708ae7d6c490f7b15a266bc44955a0f3435f2e/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/baidu/Unlimited-OCR/blob/d6708ae7d6c490f7b15a266bc44955a0f3435f2e/README.md#L95"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/baidu/Unlimited-OCR"
      }
    ],
    "ai_profile": {
      "subdomain": "documents-office-publishing",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "document-ocr",
        "multi-page-transcription"
      ],
      "inputs": [
        "image",
        "pdf-document"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "model.infer",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "baidu/Unlimited-OCR",
    "stargazers_count": 33936,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/baidu/Unlimited-OCR",
    "repo_node_id": "R_kgDOS-KLqg",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
