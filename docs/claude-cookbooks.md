# Claude Cookbooks

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 57013 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:21.618088Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:15.189531Z |

## 中文

Claude Cookbooks 用 Python 和 Jupyter 笔记本演示 Claude API 的工具调用、分类、检索增强生成（RAG）、摘要和图表解读，提供从输入样本到模型回答的代码示例。

开发者可以参考计算器笔记本，让 Claude 把自然语言算术题转换为工具参数，再把本地计算结果交给模型组织成回答。

### 主要功能

示例定义 `expression` 字段和计算函数。收到 `tool_use` 后，Python 代码执行计算，再用同一个调用 ID 回传 `tool_result`，最后提取回答文本。

### 环境要求

仓库清单要求 Python 3.11 或 3.12，列出 Jupyter、ipykernel 和 anthropic 等依赖。运行计算器示例需要 Claude API 密钥和网络连接。

### 使用限制

示例中的 `eval` 仅用于演示，处理不可信输入时应改用受限的数学表达式解析器。`chat_with_claude` 依赖前面的单元格定义，仓库没有为全部教程提供统一的可调用入口。

### 开始使用

在 Jupyter 中打开 `tool_use/calculator_tool.ipynb`，按顺序运行客户端、工具定义和对话单元格。使用示例 `chat_with_claude("Calculate (12851 - 593) * 301 + 76")`，检查工具输入、计算结果与最终回答，算术参考值为 3,689,734。

### 收录与来源

[2026-12-15 · Commit 6456e20](https://github.com/anthropics/claude-cookbooks/commit/6456e20168a6041444f863c702f8b742497b27a1) · 更新了 PR 审查笔记本，并将 claude-agent-sdk 的最低版本设为 0.2.192。

[GitHub API](https://api.github.com/repos/anthropics/claude-cookbooks) 在 2026-12-30T04:00:15.189531Z 记录了 57013 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。

[README](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/README.md) · [tool_use/calculator_tool.ipynb](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/tool_use/calculator_tool.ipynb) · [pyproject.toml](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/pyproject.toml)

## English

Claude Cookbooks uses Python notebooks to show how Claude calls tools, classifies text, answers questions with retrieval-augmented generation (RAG), summarizes documents and interprets charts.

The calculator notebook shows how Claude turns an arithmetic question into tool arguments and uses the result of a local calculation to compose an answer.

### Features

The recipe defines an `expression` field and a calculator function. On `tool_use`, Python evaluates the expression, sends a `tool_result` with the matching call ID and extracts the final reply.

### Requirements

The project manifest requires Python 3.11 or 3.12 and lists Jupyter, ipykernel and anthropic. The calculator example needs a Claude API key and network access.

### Limitations

The example uses `eval` for demonstration only. Use a restricted arithmetic parser for untrusted input. `chat_with_claude` depends on earlier notebook cells, and the collection has no single callable entry point for all recipes.

### Getting started

Open `tool_use/calculator_tool.ipynb` in Jupyter and run the client, tool definition and conversation cells in order. Try `chat_with_claude("Calculate (12851 - 593) * 301 + 76")`. Compare the tool input, result and final reply against the arithmetic reference value of 3,689,734.

### Review and sources

[2026-12-15 · Commit 6456e20](https://github.com/anthropics/claude-cookbooks/commit/6456e20168a6041444f863c702f8b742497b27a1) · Updated the PR review notebooks and raised the minimum claude-agent-sdk version to 0.2.192.

The [GitHub API](https://api.github.com/repos/anthropics/claude-cookbooks) snapshot at 2026-12-30T04:00:15.189531Z recorded 57013 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/README.md) · [tool_use/calculator_tool.ipynb](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/tool_use/calculator_tool.ipynb) · [pyproject.toml](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/pyproject.toml)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:21.618088Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "claude-cookbooks",
    "name": "Claude Cookbooks",
    "repository": "anthropics/claude-cookbooks",
    "repo_node_id": "R_kgDOKHhOfA",
    "category": "knowledge",
    "summary": {
      "zh-CN": "Claude Cookbooks 用 Python 和 Jupyter 笔记本演示 Claude API 的工具调用、分类、检索增强生成（RAG）、摘要和图表解读，提供从输入样本到模型回答的代码示例。",
      "en": "Claude Cookbooks uses Python notebooks to show how Claude calls tools, classifies text, answers questions with retrieval-augmented generation (RAG), summarizes documents and interprets charts."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:21.618088Z",
        "en": "2026-12-30T04:00:21.618088Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "开发者可以参考计算器笔记本，让 Claude 把自然语言算术题转换为工具参数，再把本地计算结果交给模型组织成回答。",
        "en": "The calculator notebook shows how Claude turns an arithmetic question into tool arguments and uses the result of a local calculation to compose an answer."
      },
      "source_url": "https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/tool_use/calculator_tool.ipynb"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-15T18:39:55Z",
        "url": "https://github.com/anthropics/claude-cookbooks/commit/6456e20168a6041444f863c702f8b742497b27a1",
        "detail": "docs: update PR review notebooks and require claude-agent-sdk 0.2.192…",
        "reviewed_at": "2026-12-30T04:00:21.618088Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新了 PR 审查笔记本，并将 claude-agent-sdk 的最低版本设为 0.2.192。",
          "en": "Updated the PR review notebooks and raised the minimum claude-agent-sdk version to 0.2.192."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/README.md"
      },
      {
        "title": "tool_use/calculator_tool.ipynb",
        "url": "https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/tool_use/calculator_tool.ipynb"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/pyproject.toml"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/anthropics/claude-cookbooks"
      },
      {
        "title": "X 发现来源 / X discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top"
      },
      {
        "title": "X 发现来源 / X discovery 2",
        "url": "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%E5%BC%80%E6%BA%90%20OR%20%22open%20source%22%20OR%20%22open-source%22%29%20%28AI%20OR%20agent%20OR%20claude%20OR%20codex%20OR%20mcp%20OR%20skill%29%20min_faves%3A20&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book",
        "python-sdk"
      ],
      "capabilities": [
        "claude-tool-use",
        "text-classification",
        "retrieval-augmented-generation",
        "text-summarization",
        "chart-interpretation"
      ],
      "inputs": [
        "text",
        "natural-language-prompt",
        "image",
        "source-code"
      ],
      "outputs": [
        "text",
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "anthropics/claude-cookbooks",
    "repo_node_id": "R_kgDOKHhOfA",
    "stargazers_count": 57013,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:15.189531Z",
    "source_url": "https://api.github.com/repos/anthropics/claude-cookbooks"
  }
}
```

</details>
