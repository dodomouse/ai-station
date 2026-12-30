# gemini-api-cli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-gemini/gemini-api-cli](https://github.com/google-gemini/gemini-api-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6024 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

从命令行向 Gemini 提交提示，获取文本或图像结果。

### 主要功能

- 可从[上游文档](https://github.com/google-gemini/gemini-api-cli/blob/f1c3b2bef1bf74226010de47ded9566ab2f833ba/README.md)了解命令行。
- **输入与输出**　自然语言指令 → 文本 / 图像

### 环境要求

示例使用 Gemini API CLI。

### 使用限制

模型版本、上下文长度和采样设置会影响输出。记录配置后再比较结果。

### 开始使用

1. 参照 [`gemini-api auth login`](https://github.com/google-gemini/gemini-api-cli/blob/f1c3b2bef1bf74226010de47ded9566ab2f833ba/README.md#L73) 核对所需文件和配置。
2. 登录后提交一个简短的文本请求，核对终端输出格式与配额。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-gemini/gemini-api-cli) 在 2026-12-30T14:29:23Z 记录了 6024 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T20:37:40Z · commit](https://github.com/google-gemini/gemini-api-cli/commit/f1c3b2bef1bf74226010de47ded9566ab2f833ba)。

本次为文档复核，未安装或运行上游项目。

## English

Submit Gemini prompts from the terminal and retrieve text or image outputs.

### Features

- [Upstream reference](https://github.com/google-gemini/gemini-api-cli/blob/f1c3b2bef1bf74226010de47ded9566ab2f833ba/README.md) · CLI
- **Inputs and outputs**　prompts → text / images

### Requirements

The example uses Gemini API CLI.

### Limitations

Model version, context length and sampling settings affect outputs. Record them before comparing runs.

### Getting started

1. Open the upstream instructions at [`gemini-api auth login`](https://github.com/google-gemini/gemini-api-cli/blob/f1c3b2bef1bf74226010de47ded9566ab2f833ba/README.md#L73) and check the settings for that revision.
2. After authentication, submit a short text request and check output format and quota.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-gemini/gemini-api-cli) recorded 6024 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T20:37:40Z](https://github.com/google-gemini/gemini-api-cli/commit/f1c3b2bef1bf74226010de47ded9566ab2f833ba).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gemini-api-cli",
    "name": "gemini-api-cli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-gemini/gemini-api-cli",
    "repo_node_id": "R_kgDOSP-rBQ",
    "category": "ai",
    "summary": {
      "zh-CN": "从命令行向 Gemini 提交提示，获取文本或图像结果。",
      "en": "Submit Gemini prompts from the terminal and retrieve text or image outputs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从命令行向 Gemini 提交提示，获取文本或图像结果。上游示例或接入说明见 gemini-api auth login。",
        "en": "Submit Gemini prompts from the terminal and retrieve text or image outputs. See gemini-api auth login in the upstream reference."
      },
      "source_url": "https://github.com/google-gemini/gemini-api-cli/blob/f1c3b2bef1bf74226010de47ded9566ab2f833ba/README.md#L73"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-gemini/gemini-api-cli/commit/f1c3b2bef1bf74226010de47ded9566ab2f833ba",
        "occurred_at": "2026-12-23T20:37:40Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google-gemini/gemini-api-cli/blob/f1c3b2bef1bf74226010de47ded9566ab2f833ba/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-gemini/gemini-api-cli/blob/f1c3b2bef1bf74226010de47ded9566ab2f833ba/README.md#L73"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-gemini/gemini-api-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "submit-gemini-prompts-terminal-retrieve-text-or-image-outputs",
        "language-model-inference"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": "gemini-api auth login"
    }
  },
  "snapshot": {
    "full_name": "google-gemini/gemini-api-cli",
    "repo_node_id": "R_kgDOSP-rBQ",
    "stargazers_count": 6024,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-gemini/gemini-api-cli"
  }
}
```

</details>
