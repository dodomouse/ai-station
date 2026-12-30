# Oppia

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[oppia/oppia](https://github.com/oppia/oppia)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 7090 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343482Z |

## 中文

Oppia 让教师在网页中把题目、答案规则和反馈编成可分享的互动课程。学生在分数等数学练习中提交答案，按回答获得提示并进入相应的下一步。

例如，设计一道比较分数大小的题。教师可以为只比较分母的回答编写提示，引导学生画图再试，并让答对的学生进入下一题。课程用答案分组把不同回答关联到反馈和后续步骤。

### 开始使用

学生可从[分数课程](https://www.oppia.org/fractions)选择一课，提交答案后查看反馈。备课时，按[用户指南](https://oppia.github.io/)创建互动活动（exploration），给同一道题配置正确回答和常见误答，分别试答并核对下一步，再分享课程。

[使用说明](https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/.github/README.md) · [core/domain/state_domain.py](https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/core/domain/state_domain.py) · [pyproject.toml](https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/pyproject.toml)

### 环境与限制

在线学习使用浏览器。自行部署涉及 Python、Angular 和 Google App Engine，环境配置见[安装指南](https://github.com/oppia/oppia/wiki/Installing-Oppia)。教学反馈取决于作者设置的规则，需检查未匹配到预设答案时的默认反馈。

### 收录依据

备课助手可先起草分步问题、常见误解和提示，教师再把审核后的内容编成可反复练习的课程。

[GitHub 快照来源](https://api.github.com/repos/oppia/oppia)记录了 7,090 星，达到 1,000 星门槛。[2026-12-29 提交](https://github.com/oppia/oppia/commit/0678196550c6d05688233fd8d4a36a0a806e6779)将配音提交者的验收测试迁移到 Playwright。

本次为文档复核，未安装或运行上游项目。

## English

With Oppia’s web editor, teachers turn questions, answer rules and feedback into shareable interactive lessons. In math exercises such as fractions, learners submit answers and get feedback and a next step based on their response.

For a fraction comparison, a teacher can prompt learners who compare only the denominators to draw a diagram and try again. A correct response can lead to the next question. Answer groups connect each response pattern to feedback and a destination.

### Getting started

Start with a [fractions lesson](https://www.oppia.org/fractions) and submit an answer to see the feedback. To prepare a lesson, follow the [user guide](https://oppia.github.io/) to create an exploration. Configure correct and common incorrect responses, try each path and check its destination before sharing.

[README](https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/.github/README.md) · [core/domain/state_domain.py](https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/core/domain/state_domain.py) · [pyproject.toml](https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/pyproject.toml)

### Requirements and limits

Learners use a browser. Self-hosting involves Python, Angular and Google App Engine. See the [installation guide](https://github.com/oppia/oppia/wiki/Installing-Oppia). Feedback depends on authored rules, so check the default response for answers that match no rule.

### Review and sources

A lesson-planning assistant can draft questions, likely misconceptions and hints for a teacher to review and turn into repeatable exercises.

The [GitHub snapshot](https://api.github.com/repos/oppia/oppia) recorded 7,090 stars, meeting the 1,000-star threshold. [Commit on 2026-12-29](https://github.com/oppia/oppia/commit/0678196550c6d05688233fd8d4a36a0a806e6779) — The change migrated the voiceover submitter acceptance test to Playwright.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343482Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "oppia",
    "name": "Oppia",
    "repository": "oppia/oppia",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDY4NzU2Mw==",
    "category": "knowledge",
    "summary": {
      "zh-CN": "Oppia 让教师在网页中把题目、答案规则和反馈编成可分享的互动课程。学生在分数等数学练习中提交答案，按回答获得提示并进入相应的下一步。",
      "en": "With Oppia’s web editor, teachers turn questions, answer rules and feedback into shareable interactive lessons. In math exercises such as fractions, learners submit answers and get feedback and a next step based on their response."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343482Z",
        "en": "2026-12-30T05:34:22.343482Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "备课助手可先起草分步问题、常见误解和提示，教师再把审核后的内容编成可反复练习的课程。",
        "en": "A lesson-planning assistant can draft questions, likely misconceptions and hints for a teacher to review and turn into repeatable exercises."
      },
      "source_url": "https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/.github/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-29T05:03:59Z",
        "url": "https://github.com/oppia/oppia/commit/0678196550c6d05688233fd8d4a36a0a806e6779",
        "reviewed_at": "2026-12-30T05:34:22.343482Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "将配音提交者的验收测试迁移到 Playwright。",
          "en": "The change migrated the voiceover submitter acceptance test to Playwright."
        }
      }
    ],
    "sources": [
      {
        "title": "core/domain/state_domain.py",
        "url": "https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/core/domain/state_domain.py"
      },
      {
        "title": ".github/README.md",
        "url": "https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/.github/README.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/pyproject.toml"
      },
      {
        "title": "core/domain/exp_domain.py",
        "url": "https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/core/domain/exp_domain.py"
      },
      {
        "title": "requirements.txt",
        "url": "https://github.com/oppia/oppia/blob/0678196550c6d05688233fd8d4a36a0a806e6779/requirements.txt"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/oppia/oppia"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "interactive-math-lessons",
        "lesson-authoring",
        "answer-based-feedback",
        "branching-exercises"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "oppia/oppia",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MDY4NzU2Mw==",
    "stargazers_count": 7090,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/oppia/oppia"
  }
}
```

</details>
