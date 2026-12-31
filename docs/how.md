# How

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[poteto/how](https://github.com/poteto/how)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1498 |
| 评估时间 / Evaluated at | 2026-12-31T05:59:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:56:11Z |

## 中文

### 主要功能

在 Cursor 中沿调用链解释陌生代码，列出关键文件、数据流和容易误解的实现细节。

简单问题由一个智能体直接追踪。跨模块问题会拆成二到四个角度并行查证，再汇总为架构说明。还可要求多个模型独立评审设计。

### 环境与限制

需要能读取目标项目的 Cursor 环境。技能为探索和评审角色指定了模型，使用前检查可用模型及子智能体权限。仅需理解调用链时可使用默认解释模式。

### 开始使用

在 Cursor 中加载包含 [plugin.json](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/.cursor-plugin/plugin.json) 的插件目录。打开目标代码库，输入 `/how 用户点击保存后，数据经过哪些函数写入数据库？` 对照输出中的文件路径检查入口、写入点和失败处理。

[示例与用法](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/skills/how/SKILL.md) · [README](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/README.md)

### 收录与来源

发现来源为[@libhhv 的帖子](https://x.com/libhhv/status/2137916304212574469)。[GitHub API](https://api.github.com/repos/poteto/how) 在 2026-12-31T05:56:11Z 记录了 1,498 Star，达到 1,000 Star 门槛。[2026-12-27 · Issue](https://github.com/poteto/how/issues/4)在近三个日历月内。Issue #4 提议允许通过提示词指定子智能体的模型。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Trace calls in an unfamiliar codebase with Cursor and explain the key files, data flow and implementation pitfalls.

One agent traces a narrow question. For a cross-module flow, two to four agents investigate distinct aspects and combine their findings into an architecture walkthrough. An optional second pass critiques the design.

### Requirements and limitations

Use Cursor with access to the target project. The skill names specific models for exploration and critique. Check model availability and subagent permissions. The default explanation mode is sufficient for tracing calls.

### Getting started

Load the plugin directory containing [plugin.json](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/.cursor-plugin/plugin.json) in Cursor. Open the project and ask `/how Which functions write data to the database when I click Save?` Check the referenced files for the entry point, write operation and failure path.

[Usage reference](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/skills/how/SKILL.md) · [README](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/README.md)

### Review and sources

Found through [@libhhv’s post](https://x.com/libhhv/status/2137916304212574469). The [GitHub API](https://api.github.com/repos/poteto/how) reported 1,498 stars at 2026-12-31T05:56:11Z, meeting the 1,000-star threshold. The [issue on 2026-12-27](https://github.com/poteto/how/issues/4) falls within the three-month review window. Issue #4 requested model selection for subagents through the prompt. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:59:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "how",
    "name": "How",
    "repository": "poteto/how",
    "repo_node_id": "R_kgDOSCugwg",
    "category": "development",
    "summary": {
      "zh-CN": "在 Cursor 中沿调用链解释陌生代码，列出关键文件、数据流和容易误解的实现细节。",
      "en": "Trace calls in an unfamiliar codebase with Cursor and explain the key files, data flow and implementation pitfalls."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:59:36Z",
        "en": "2026-12-31T05:59:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "简单问题由一个智能体直接追踪。跨模块问题会拆成二到四个角度并行查证，再汇总为架构说明。还可要求多个模型独立评审设计。",
        "en": "One agent traces a narrow question. For a cross-module flow, two to four agents investigate distinct aspects and combine their findings into an architecture walkthrough. An optional second pass critiques the design."
      },
      "source_url": "https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/skills/how/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/poteto/how/issues/4",
        "occurred_at": "2026-12-27T16:19:08Z",
        "reviewed_at": "2026-12-31T05:59:36Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #4 提议允许通过提示词指定子智能体的模型。",
          "en": "Issue #4 requested model selection for subagents through the prompt."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/README.md"
      },
      {
        "title": "skills/how/SKILL.md",
        "url": "https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/skills/how/SKILL.md"
      },
      {
        "title": ".cursor-plugin/plugin.json",
        "url": "https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/.cursor-plugin/plugin.json"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/poteto/how"
      },
      {
        "title": "发现来源 / Discovery",
        "url": "https://x.com/libhhv/status/2137916304212574469"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "ide-plugin"
      ],
      "capabilities": [
        "codebase-exploration",
        "architecture-explanation",
        "architecture-review"
      ],
      "inputs": [
        "source-code",
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "/how",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "poteto/how",
    "stargazers_count": 1498,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/poteto/how",
    "repo_node_id": "R_kgDOSCugwg",
    "last_success_at": "2026-12-31T05:56:11Z"
  }
}
```

</details>
