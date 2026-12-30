# nacos

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/nacos](https://github.com/alibaba/nacos)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 33622 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

通过注册中心列出、下载并合并团队共享的智能体技能。

### 环境要求

示例环境为 Nacos, nacos-cli。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/nacos/blob/f394d23aedf54ba0e66ab4f45adeb28ba240e622/README.md)。

### 使用限制

先配置目标 Nacos 实例与访问权限，查询范围取决于当前配置。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/nacos/blob/f394d23aedf54ba0e66ab4f45adeb28ba240e622/skills/nacos-skill-registry/SKILL.md#L31)，按示例准备输入和参数。入口为 `nacos-cli skill-list`。
2. 先列出技能，再选一个已知名称检查版本、安装目录与实际内容。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/nacos)于 2026-12-30T14:29:16Z 记录 33622 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/alibaba/nacos/commit/f394d23aedf54ba0e66ab4f45adeb28ba240e622)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

List, download and merge shared agent skills through a team registry.

### Requirements

The example uses Nacos, nacos-cli. See the [project guide at the reviewed revision](https://github.com/alibaba/nacos/blob/f394d23aedf54ba0e66ab4f45adeb28ba240e622/README.md) for setup details.

### Limitations

Configure an authorized Nacos instance first. The active profile determines the search scope.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/nacos/blob/f394d23aedf54ba0e66ab4f45adeb28ba240e622/skills/nacos-skill-registry/SKILL.md#L31) to prepare the inputs and arguments for `nacos-cli skill-list`.
2. List the skills and inspect the version, installation path and contents of a known skill.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/nacos) snapshot at 2026-12-30T14:29:16Z recorded 33622 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/alibaba/nacos/commit/f394d23aedf54ba0e66ab4f45adeb28ba240e622) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "nacos",
    "name": "nacos",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/nacos",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzc0NTE0MDM=",
    "category": "ai",
    "summary": {
      "zh-CN": "通过注册中心列出、下载并合并团队共享的智能体技能。",
      "en": "List, download and merge shared agent skills through a team registry."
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
        "zh-CN": "通过注册中心列出、下载并合并团队共享的智能体技能。",
        "en": "List, download and merge shared agent skills through a team registry."
      },
      "source_url": "https://github.com/alibaba/nacos/blob/f394d23aedf54ba0e66ab4f45adeb28ba240e622/skills/nacos-skill-registry/SKILL.md#L31"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/nacos/commit/f394d23aedf54ba0e66ab4f45adeb28ba240e622",
        "occurred_at": "2026-12-30T11:44:31Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/alibaba/nacos/blob/f394d23aedf54ba0e66ab4f45adeb28ba240e622/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/nacos/blob/f394d23aedf54ba0e66ab4f45adeb28ba240e622/skills/nacos-skill-registry/SKILL.md#L31"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/nacos"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "skill-discovery",
        "registry-sync"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "nacos-cli skill-list",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "alibaba/nacos",
    "stargazers_count": 33622,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/nacos",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzc0NTE0MDM=",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
