# Hy-MT2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/Hy-MT2](https://github.com/Tencent-Hunyuan/Hy-MT2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1875 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

按指定目标语言翻译文本，支持本地生成及服务化推理。

### 环境要求

示例环境为 Python, PyTorch, Transformers。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/Hy-MT2/blob/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b/README.md)。

### 使用限制

应按上游翻译模板写明目标语言，并为模型和分词器使用同一权重目录。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/Hy-MT2/blob/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b/README.md#L148)，按示例准备输入和参数。入口为 `model.generate`。
2. 翻译一组带有专有名词的短句，逐一核对目标语言、数字和术语。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/Hy-MT2)于 2026-12-30T14:29:14Z 记录 1875 Star，达到 1,000 Star 的收录门槛。[2026-12-01 的提交](https://github.com/Tencent-Hunyuan/Hy-MT2/commit/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Translate text into a requested target language using local generation or a hosted inference process.

### Requirements

The example uses Python, PyTorch, Transformers. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/Hy-MT2/blob/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b/README.md) for setup details.

### Limitations

Specify the target language in the translation template and load model and tokenizer from the same checkpoint.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/Hy-MT2/blob/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b/README.md#L148) to prepare the inputs and arguments for `model.generate`.
2. Translate short sentences containing proper nouns. Check the target language, numbers and terminology.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/Hy-MT2) snapshot at 2026-12-30T14:29:14Z recorded 1875 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-01](https://github.com/Tencent-Hunyuan/Hy-MT2/commit/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hy-mt2",
    "name": "Hy-MT2",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/Hy-MT2",
    "repo_node_id": "R_kgDOSgpgKw",
    "category": "ai",
    "summary": {
      "zh-CN": "按指定目标语言翻译文本，支持本地生成及服务化推理。",
      "en": "Translate text into a requested target language using local generation or a hosted inference process."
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
        "zh-CN": "按指定目标语言翻译文本，支持本地生成及服务化推理。",
        "en": "Translate text into a requested target language using local generation or a hosted inference process."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/Hy-MT2/blob/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b/README.md#L148"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/Hy-MT2/commit/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b",
        "occurred_at": "2026-12-01T09:39:37Z",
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
        "url": "https://github.com/Tencent-Hunyuan/Hy-MT2/blob/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/Hy-MT2/blob/b3e25e3d3cee691e1ae5e3a52ff2ac9f06d40e0b/README.md#L148"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/Hy-MT2"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "machine-translation",
        "multilingual-inference"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "model.generate",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/Hy-MT2",
    "stargazers_count": 1875,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/Hy-MT2",
    "repo_node_id": "R_kgDOSgpgKw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
