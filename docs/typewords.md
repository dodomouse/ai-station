# TypeWords

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[zyronon/TypeWords](https://github.com/zyronon/TypeWords)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 12852 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343551Z |

## 中文

在 TypeWords 网页端导入课文做逐句英语听写，也可跟打或对照双语译文背诵。单词练习会统计拼写错误，自动把错词收入错词本。

例如，先听一句课文并跟打，再切到听写模式凭读音还原句子。单词练习可按记忆曲线分配学习量，也可自己选词，把已掌握的单词标记为熟词，之后自动跳过。

### 开始使用

打开 [TypeWords](https://typewords.cc)，在文章练习中添加一段课文，按句练习。若要在本机运行，先用 `git clone --depth 1 https://github.com/zyronon/TypeWords.git` 获取源码，在 `TypeWords` 目录依次执行 `pnpm install` 和 `pnpm run dev`，访问 `http://localhost:5567`。

[使用说明](https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/README.md) · [nuxt.config.ts](https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/nuxt.config.ts) · [package.json](https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/package.json)

### 环境与限制

本地版基于 Nuxt，需要 Node.js 和 pnpm。学习数据保存在本机，换设备需手动备份。上游列出的四六级、雅思等内置词库仅在官网提供。

### 收录依据

教师可用学习助手把本周错词编成短文，核对后导入文章练习，让学生在句子中重新听写这些词。

[GitHub 快照来源](https://api.github.com/repos/zyronon/TypeWords)记录了 12,852 星，达到 1,000 星门槛。[2026-12-16 提交](https://github.com/zyronon/TypeWords/commit/2365041420a50c4dc1c598a46b9527fbc5ee84e7)更新了 README。

本次为文档复核，未安装或运行上游项目。

## English

Import an English passage into TypeWords to type along, take sentence-by-sentence dictation or study with a bilingual text. The web app tracks spelling errors during vocabulary drills and saves missed words for review.

Try typing one sentence while listening to it, then switch to dictation and reconstruct it from the audio. For vocabulary drills, follow the memory-based schedule or choose words yourself. Mark mastered words to skip them in later sessions.

### Getting started

Open [TypeWords](https://typewords.cc), add a passage in article practice and work through it sentence by sentence. For a local instance, run `git clone --depth 1 https://github.com/zyronon/TypeWords.git`. Inside `TypeWords`, run `pnpm install` and `pnpm run dev`, then visit `http://localhost:5567`.

[README](https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/README.md) · [nuxt.config.ts](https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/nuxt.config.ts) · [package.json](https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/package.json)

### Requirements and limits

Running the Nuxt app locally requires Node.js and pnpm. Back up local learning data manually before switching devices. The listed exam collections, including CET and IELTS, are available only on the official site.

### Review and sources

A teacher can ask a study assistant for a passage using the week’s missed words, review it and import it for dictation in context.

The [GitHub snapshot](https://api.github.com/repos/zyronon/TypeWords) recorded 12,852 stars, meeting the 1,000-star threshold. [Commit on 2026-12-16](https://github.com/zyronon/TypeWords/commit/2365041420a50c4dc1c598a46b9527fbc5ee84e7) — The commit updated the README.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343551Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "typewords",
    "name": "TypeWords",
    "repository": "zyronon/TypeWords",
    "repo_node_id": "R_kgDOKC9FFA",
    "category": "knowledge",
    "summary": {
      "zh-CN": "在 TypeWords 网页端导入课文做逐句英语听写，也可跟打或对照双语译文背诵。单词练习会统计拼写错误，自动把错词收入错词本。",
      "en": "Import an English passage into TypeWords to type along, take sentence-by-sentence dictation or study with a bilingual text. The web app tracks spelling errors during vocabulary drills and saves missed words for review."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343551Z",
        "en": "2026-12-30T05:34:22.343551Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "教师可用学习助手把本周错词编成短文，核对后导入文章练习，让学生在句子中重新听写这些词。",
        "en": "A teacher can ask a study assistant for a passage using the week’s missed words, review it and import it for dictation in context."
      },
      "source_url": "https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-16T05:56:11Z",
        "url": "https://github.com/zyronon/TypeWords/commit/2365041420a50c4dc1c598a46b9527fbc5ee84e7",
        "reviewed_at": "2026-12-30T05:34:22.343551Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新了 README。",
          "en": "The commit updated the README."
        }
      }
    ],
    "sources": [
      {
        "title": "nuxt.config.ts",
        "url": "https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/nuxt.config.ts"
      },
      {
        "title": "README.md",
        "url": "https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/zyronon/TypeWords/blob/2365041420a50c4dc1c598a46b9527fbc5ee84e7/package.json"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/zyronon/TypeWords"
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
        "article-memorization",
        "sentence-dictation",
        "spelling-practice",
        "error-review"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text",
        "audio"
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
    "full_name": "zyronon/TypeWords",
    "repo_node_id": "R_kgDOKC9FFA",
    "stargazers_count": 12852,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/zyronon/TypeWords"
  }
}
```

</details>
