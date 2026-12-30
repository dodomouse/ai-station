# skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/skills](https://github.com/NVIDIA/skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4669 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

给编程智能体安装 NVIDIA 工具技能，例如指导生成 cuOpt 优化模型代码。

### 环境要求

示例环境为 Node.js, npx, Codex。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/skills/blob/580e775ab5e53d660f2d599fb248f14a2eaee41f/README.md)。

### 使用限制

选择与智能体匹配的安装目标，运行生成代码还需单独配置 cuOpt。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/skills/blob/580e775ab5e53d660f2d599fb248f14a2eaee41f/README.md#L74)，按示例准备输入和参数。入口为 `npx skills add nvidia/skills --skill cuopt-numerical-optimization-api --agent codex`。
2. 将技能加载到测试会话，给出一条范围明确的请求，检查触发情况和产物。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/skills)于 2026-12-30T14:29:20Z 记录 4669 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/skills/commit/580e775ab5e53d660f2d599fb248f14a2eaee41f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Install NVIDIA guidance for coding agents, including a skill for writing cuOpt optimization models.

### Requirements

The example uses Node.js, npx, Codex. See the [project guide at the reviewed revision](https://github.com/NVIDIA/skills/blob/580e775ab5e53d660f2d599fb248f14a2eaee41f/README.md) for setup details.

### Limitations

Select the matching agent target. Running generated code requires a separate cuOpt environment.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/skills/blob/580e775ab5e53d660f2d599fb248f14a2eaee41f/README.md#L74) to prepare the inputs and arguments for `npx skills add nvidia/skills --skill cuopt-numerical-optimization-api --agent codex`.
2. Load the skill in a test session and inspect its activation and output on a narrowly scoped request.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/skills) snapshot at 2026-12-30T14:29:20Z recorded 4669 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/skills/commit/580e775ab5e53d660f2d599fb248f14a2eaee41f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "nvidia-skills",
    "name": "skills",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/skills",
    "repo_node_id": "R_kgDORY-IOQ",
    "category": "ai",
    "summary": {
      "zh-CN": "给编程智能体安装 NVIDIA 工具技能，例如指导生成 cuOpt 优化模型代码。",
      "en": "Install NVIDIA guidance for coding agents, including a skill for writing cuOpt optimization models."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "给编程智能体安装 NVIDIA 工具技能，例如指导生成 cuOpt 优化模型代码。",
        "en": "Install NVIDIA guidance for coding agents, including a skill for writing cuOpt optimization models."
      },
      "source_url": "https://github.com/NVIDIA/skills/blob/580e775ab5e53d660f2d599fb248f14a2eaee41f/README.md#L74"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/skills/commit/580e775ab5e53d660f2d599fb248f14a2eaee41f",
        "occurred_at": "2026-12-29T23:16:24Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA/skills/blob/580e775ab5e53d660f2d599fb248f14a2eaee41f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/skills/blob/580e775ab5e53d660f2d599fb248f14a2eaee41f/README.md#L74"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/skills"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "agent-skill-installation",
        "optimization-guidance"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx skills add nvidia/skills --skill cuopt-numerical-optimization-api --agent codex",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/skills",
    "stargazers_count": 4669,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/skills",
    "repo_node_id": "R_kgDORY-IOQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
