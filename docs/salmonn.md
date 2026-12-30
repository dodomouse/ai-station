# SALMONN

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bytedance/SALMONN](https://github.com/bytedance/SALMONN)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1598 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

让多模态语言模型根据录音回答问题，并批量处理音频与提示词。

### 环境要求

示例环境为 Python 3.10, PyTorch, SALMONN 2。安装与配置参见[对应版本的项目说明](https://github.com/bytedance/SALMONN/blob/0d9ac440928002d153c1aa35ee2029aea53626b9/README.md)。

### 使用限制

代码位于 salmonn2 分支，多音频输入需按提示词中的占位顺序提供。

### 开始使用

1. 打开[上游用法](https://github.com/bytedance/SALMONN/blob/d96495623580e14bfc1a5204e2852bc1e8007d53/README.md#L137)，按示例准备输入和参数。入口为 `python scripts/infer.py`。
2. 从短录音开始，将输出与实际语音内容和时间位置对照。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/bytedance/SALMONN)于 2026-12-30T14:29:12Z 记录 1598 Star，达到 1,000 Star 的收录门槛。[2026-10-16 的提交](https://github.com/bytedance/SALMONN/commit/0d9ac440928002d153c1aa35ee2029aea53626b9)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Answer questions about recordings with a multimodal language model and process audio prompts in batches.

### Requirements

The example uses Python 3.10, PyTorch, SALMONN 2. See the [project guide at the reviewed revision](https://github.com/bytedance/SALMONN/blob/0d9ac440928002d153c1aa35ee2029aea53626b9/README.md) for setup details.

### Limitations

Use the salmonn2 branch and supply audio inputs in the order of their prompt placeholders.

### Getting started

1. Follow the [upstream example](https://github.com/bytedance/SALMONN/blob/d96495623580e14bfc1a5204e2852bc1e8007d53/README.md#L137) to prepare the inputs and arguments for `python scripts/infer.py`.
2. Start with a short recording and compare the output with the speech and timing in the clip.

### Review and sources

The [GitHub API](https://api.github.com/repos/bytedance/SALMONN) snapshot at 2026-12-30T14:29:12Z recorded 1598 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-16](https://github.com/bytedance/SALMONN/commit/0d9ac440928002d153c1aa35ee2029aea53626b9) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "salmonn",
    "name": "SALMONN",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "bytedance/SALMONN",
    "repo_node_id": "R_kgDOKF6MXw",
    "category": "media",
    "summary": {
      "zh-CN": "让多模态语言模型根据录音回答问题，并批量处理音频与提示词。",
      "en": "Answer questions about recordings with a multimodal language model and process audio prompts in batches."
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
        "zh-CN": "让多模态语言模型根据录音回答问题，并批量处理音频与提示词。",
        "en": "Answer questions about recordings with a multimodal language model and process audio prompts in batches."
      },
      "source_url": "https://github.com/bytedance/SALMONN/blob/d96495623580e14bfc1a5204e2852bc1e8007d53/README.md#L137"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/bytedance/SALMONN/commit/0d9ac440928002d153c1aa35ee2029aea53626b9",
        "occurred_at": "2026-10-16T03:03:07Z",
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
        "url": "https://github.com/bytedance/SALMONN/blob/0d9ac440928002d153c1aa35ee2029aea53626b9/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/bytedance/SALMONN/blob/d96495623580e14bfc1a5204e2852bc1e8007d53/README.md#L137"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/bytedance/SALMONN"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "audio-question-answering",
        "batch-audio-inference"
      ],
      "inputs": [
        "audio",
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python scripts/infer.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "bytedance/SALMONN",
    "stargazers_count": 1598,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/bytedance/SALMONN",
    "repo_node_id": "R_kgDOKF6MXw",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
