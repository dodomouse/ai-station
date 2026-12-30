# Qwerty Learner

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[RealKai42/qwerty-learner](https://github.com/RealKai42/qwerty-learner)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 24376 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343545Z |

## 中文

在浏览器中选择课本词典或导入英语词表，跟着发音练习单词听写和拼写。Qwerty Learner 会记录错词，按记忆情况安排复习，并支持导出错词表。

例如，搜“人教版三年级”，选一章先看词跟打，再隐藏元音或全部字母默写。听写模式先播放读音，拼完再显示释义。想在语境中巩固单词，可以接着做例句填空。

### 开始使用

打开[在线练习页](https://qwerty.kaiyi.cool/)，选词典或导入 Excel、CSV、TXT、Markdown 文件。练完一章后，在错题本里单独重练错词或导出。自行部署时，在仓库根目录运行 `docker compose up -d`，访问 `http://localhost:8990/`。

[使用说明](https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/README.md) · [docker-compose.yaml](https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/docker-compose.yaml) · [package.json](https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/package.json)

### 环境与限制

电脑或手机浏览器均可使用，无需注册。练习记录保存在浏览器中，清理数据或换设备前应先备份。使用 FSRS 安排复习的记忆卡片目前只支持英语词典。

### 收录依据

学习助手可以把课文生词整理成 CSV 供学生导入，再根据导出的错词表编写针对性例句。

[GitHub 快照来源](https://api.github.com/repos/RealKai42/qwerty-learner)记录了 24,376 星，达到 1,000 星门槛。[2026-12-30 提交](https://github.com/RealKai42/qwerty-learner/commit/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f)修复了加载期间侧栏点击无响应以及自动保存时删除记录产生多余文件的问题。

本次为文档复核，未安装或运行上游项目。

## English

Choose a textbook dictionary or import an English word list in the browser. Qwerty Learner plays pronunciations for dictation, records misspellings, schedules reviews and exports missed words.

Search for `人教版三年级` to find a third-grade textbook list. Type a chapter with the words visible, then hide the vowels or all letters. In dictation mode, listen first and check the meaning after typing. Follow up with gap-fill exercises using example sentences.

### Getting started

Open the [practice site](https://qwerty.kaiyi.cool/) and select a dictionary or import an Excel, CSV, TXT or Markdown file. After a chapter, retry or export the missed words. To self-host, run `docker compose up -d` at the repository root and open `http://localhost:8990/`.

[README](https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/README.md) · [docker-compose.yaml](https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/docker-compose.yaml) · [package.json](https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/package.json)

### Requirements and limits

Desktop and mobile browsers work without registration. Back up browser data before clearing it or switching devices. The flashcard mode that schedules reviews with FSRS currently supports English dictionaries only.

### Review and sources

A study assistant can prepare a CSV from a reading passage and use the exported mistakes to write practice sentences for the words a learner missed.

The [GitHub snapshot](https://api.github.com/repos/RealKai42/qwerty-learner) recorded 24,376 stars, meeting the 1,000-star threshold. [Commit on 2026-12-30](https://github.com/RealKai42/qwerty-learner/commit/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f) — The change fixed unresponsive sidebar clicks during page load and extra files created when deleting records during autosave.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343545Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "qwerty-learner",
    "name": "Qwerty Learner",
    "repository": "RealKai42/qwerty-learner",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzE2MDMzMzQ=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "在浏览器中选择课本词典或导入英语词表，跟着发音练习单词听写和拼写。Qwerty Learner 会记录错词，按记忆情况安排复习，并支持导出错词表。",
      "en": "Choose a textbook dictionary or import an English word list in the browser. Qwerty Learner plays pronunciations for dictation, records misspellings, schedules reviews and exports missed words."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343545Z",
        "en": "2026-12-30T05:34:22.343545Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "学习助手可以把课文生词整理成 CSV 供学生导入，再根据导出的错词表编写针对性例句。",
        "en": "A study assistant can prepare a CSV from a reading passage and use the exported mistakes to write practice sentences for the words a learner missed."
      },
      "source_url": "https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-30T04:33:18Z",
        "url": "https://github.com/RealKai42/qwerty-learner/commit/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f",
        "reviewed_at": "2026-12-30T05:34:22.343545Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复了加载期间侧栏点击无响应以及自动保存时删除记录产生多余文件的问题。",
          "en": "The change fixed unresponsive sidebar clicks during page load and extra files created when deleting records during autosave."
        }
      }
    ],
    "sources": [
      {
        "title": "docker-compose.yaml",
        "url": "https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/docker-compose.yaml"
      },
      {
        "title": "README.md",
        "url": "https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/RealKai42/qwerty-learner/blob/62518f393b93ae5fd72c1f5bfc804bf2c74ce18f/package.json"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/RealKai42/qwerty-learner"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "personal-productivity-utilities",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "vocabulary-dictation",
        "spelling-practice",
        "spaced-repetition",
        "vocabulary-import",
        "error-review"
      ],
      "inputs": [
        "text",
        "markdown",
        "office-doc-ppt-xlsx",
        "sql-tabular-data"
      ],
      "outputs": [
        "text",
        "audio"
      ],
      "platforms": [
        "browser",
        "docker"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "RealKai42/qwerty-learner",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzE2MDMzMzQ=",
    "stargazers_count": 24376,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/RealKai42/qwerty-learner"
  }
}
```

</details>
