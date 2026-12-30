# Nemotron

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/Nemotron](https://github.com/NVIDIA-NeMo/Nemotron)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2900 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

把模型定制需求拆成有依赖关系的步骤，检查产物衔接并生成 YAML 配置。

### 环境要求

示例环境为 Claude Code, nemotron-customize。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/README.md)。

### 使用限制

插件要从含 src/nemotron/steps 的仓库根目录运行，生成配置后需单独执行训练。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/README.md#L62)，按示例准备输入和参数。入口为 `/nemotron-customize`。
2. 先描述一个单阶段任务，核对生成的 YAML 中输入与产物路径是否连通。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/Nemotron)于 2026-12-30T14:29:20Z 记录 2900 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/NVIDIA-NeMo/Nemotron/commit/3342218a79430894f687601c25fabe2796feda78)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Plan dependent steps for model customization, validate artifact connections and emit YAML configurations.

### Requirements

The example uses Claude Code, nemotron-customize. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/README.md) for setup details.

### Limitations

Run the plugin from the repository containing src/nemotron/steps. Training runs separately from configuration generation.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/README.md#L62) to prepare the inputs and arguments for `/nemotron-customize`.
2. Describe one stage and inspect input and artifact paths in the generated YAML.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/Nemotron) snapshot at 2026-12-30T14:29:20Z recorded 2900 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/NVIDIA-NeMo/Nemotron/commit/3342218a79430894f687601c25fabe2796feda78) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "nemotron",
    "name": "Nemotron",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/Nemotron",
    "repo_node_id": "R_kgDOP7s-wQ",
    "category": "ai",
    "summary": {
      "zh-CN": "把模型定制需求拆成有依赖关系的步骤，检查产物衔接并生成 YAML 配置。",
      "en": "Plan dependent steps for model customization, validate artifact connections and emit YAML configurations."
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
        "zh-CN": "把模型定制需求拆成有依赖关系的步骤，检查产物衔接并生成 YAML 配置。",
        "en": "Plan dependent steps for model customization, validate artifact connections and emit YAML configurations."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/README.md#L62"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/Nemotron/commit/3342218a79430894f687601c25fabe2796feda78",
        "occurred_at": "2026-12-18T21:05:24Z",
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
        "url": "https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/Nemotron/blob/3342218a79430894f687601c25fabe2796feda78/README.md#L62"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/Nemotron"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "training-recipe-generation",
        "artifact-validation"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "/nemotron-customize",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/Nemotron",
    "stargazers_count": 2900,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/Nemotron",
    "repo_node_id": "R_kgDOP7s-wQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
