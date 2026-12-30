# WeMM-Embedding

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/WeMM-Embedding](https://github.com/Tencent/WeMM-Embedding)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2004 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

将文字、图片、视频和音频映射到共享向量空间，以余弦相似度检索相关内容。

### 环境要求

示例环境为 Python, PyTorch, Transformers。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/WeMM-Embedding/blob/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12/README.md)。

### 使用限制

查询与索引必须使用一致的向量维数，示例指定 256 维。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/WeMM-Embedding/blob/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12/README.md#L159)，按示例准备输入和参数。入口为 `model.encode`。
2. 分别编码两组图文，比较匹配对与不匹配对的余弦相似度。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/WeMM-Embedding)于 2026-12-30T14:29:14Z 记录 2004 Star，达到 1,000 Star 的收录门槛。[2026-12-25 的提交](https://github.com/Tencent/WeMM-Embedding/commit/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Embed text, images, video and audio in a shared space for cosine similarity retrieval.

### Requirements

The example uses Python, PyTorch, Transformers. See the [project guide at the reviewed revision](https://github.com/Tencent/WeMM-Embedding/blob/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12/README.md) for setup details.

### Limitations

Keep query and index dimensions aligned. The example requests 256 dimensions.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/WeMM-Embedding/blob/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12/README.md#L159) to prepare the inputs and arguments for `model.encode`.
2. Encode two image–text pairs and compare cosine similarity for matched and mismatched pairs.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/WeMM-Embedding) snapshot at 2026-12-30T14:29:14Z recorded 2004 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-25](https://github.com/Tencent/WeMM-Embedding/commit/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "wemm-embedding",
    "name": "WeMM-Embedding",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/WeMM-Embedding",
    "repo_node_id": "R_kgDOUDRRgQ",
    "category": "data",
    "summary": {
      "zh-CN": "将文字、图片、视频和音频映射到共享向量空间，以余弦相似度检索相关内容。",
      "en": "Embed text, images, video and audio in a shared space for cosine similarity retrieval."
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
        "zh-CN": "将文字、图片、视频和音频映射到共享向量空间，以余弦相似度检索相关内容。",
        "en": "Embed text, images, video and audio in a shared space for cosine similarity retrieval."
      },
      "source_url": "https://github.com/Tencent/WeMM-Embedding/blob/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12/README.md#L159"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/WeMM-Embedding/commit/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12",
        "occurred_at": "2026-12-25T04:37:03Z",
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
        "url": "https://github.com/Tencent/WeMM-Embedding/blob/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/WeMM-Embedding/blob/c7653cf65fa0243748d5e0b9ab18eabcf64a0f12/README.md#L159"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/WeMM-Embedding"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "multimodal-embeddings",
        "cross-modal-retrieval"
      ],
      "inputs": [
        "image",
        "text",
        "video",
        "audio"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "model.encode",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/WeMM-Embedding",
    "stargazers_count": 2004,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/WeMM-Embedding",
    "repo_node_id": "R_kgDOUDRRgQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
