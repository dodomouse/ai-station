# pinyin-pro

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[zh-lx/pinyin-pro](https://github.com/zh-lx/pinyin-pro)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4789 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343548Z |

## 中文

用 JavaScript 或 TypeScript 给识字课文和生字卡注音。pinyin-pro 将汉字转成带声调的拼音字符串、音节数组或注音 HTML，还能按拼音查找对应汉字。

制作声调练习时，可将同一个词分别显示为带调号、带调值数字或不标声调的拼音。多音字最好放在词句中处理，例如 `pinyin("睡着了")` 返回 `shuì zháo le`。

### 开始使用

在项目中运行 `npm install pinyin-pro`。在 JavaScript 模块中写入 `import { pinyin } from "pinyin-pro"`，调用 `pinyin("汉语拼音", { type: "array" })` 可得到 `["hàn", "yǔ", "pīn", "yīn"]`，用于逐字显示读音。

[包使用说明](https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/packages/pinyin-pro/README.md) · [包配置](https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/packages/pinyin-pro/package.json) · [package.json](https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/package.json)

### 环境与限制

发布包支持 ES 模块和 CommonJS，附带 TypeScript 类型。开发上游仓库需要 Node.js 18 或更高版本，项目指定 pnpm 10.8.0。人名和生僻词应复核读音，可使用姓氏模式或自定义读音。

### 收录依据

编程智能体可调用同一个函数生成逐字注音和声调练习的参考答案。

[GitHub 快照来源](https://api.github.com/repos/zh-lx/pinyin-pro)记录了 4,789 星，达到 1,000 星门槛。[2026-12-29 的 PR #392](https://github.com/zh-lx/pinyin-pro/pull/392)有更新，涉及 `toneNone` 未去除数字声调的问题。

本次为文档复核，未安装或运行上游项目。

## English

Annotate Chinese reading passages and flashcards in JavaScript or TypeScript. pinyin-pro converts Chinese text to tone-marked pinyin, syllable arrays or annotated HTML and matches pinyin queries to character positions.

For a tone exercise, show the same word with diacritics, tone numbers or no tones. Supply context for characters with multiple readings. For example, `pinyin("睡着了")` returns `shuì zháo le`.

### Getting started

Run `npm install pinyin-pro` in your project. In a JavaScript module, use `import { pinyin } from "pinyin-pro"` and call `pinyin("汉语拼音", { type: "array" })` to get `["hàn", "yǔ", "pīn", "yīn"]` for character-by-character display.

[Package README](https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/packages/pinyin-pro/README.md) · [Package manifest](https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/packages/pinyin-pro/package.json) · [package.json](https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/package.json)

### Requirements and limits

The published package supports ES modules and CommonJS and includes TypeScript declarations. Working on the upstream repository requires Node.js 18 or later and the project specifies pnpm 10.8.0. Review names and uncommon terms using surname mode or custom readings where appropriate.

### Review and sources

A coding agent can use the same function to annotate each character and produce an answer key for tone drills.

The [GitHub snapshot](https://api.github.com/repos/zh-lx/pinyin-pro) recorded 4,789 stars, meeting the 1,000-star threshold. [PR #392 on 2026-12-29](https://github.com/zh-lx/pinyin-pro/pull/392) — The pull request addressed numeric tone markers left in the output by `toneNone`.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343548Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pinyin-pro",
    "name": "pinyin-pro",
    "repository": "zh-lx/pinyin-pro",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDcwODkwMTA=",
    "category": "development",
    "summary": {
      "zh-CN": "用 JavaScript 或 TypeScript 给识字课文和生字卡注音。pinyin-pro 将汉字转成带声调的拼音字符串、音节数组或注音 HTML，还能按拼音查找对应汉字。",
      "en": "Annotate Chinese reading passages and flashcards in JavaScript or TypeScript. pinyin-pro converts Chinese text to tone-marked pinyin, syllable arrays or annotated HTML and matches pinyin queries to character positions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343548Z",
        "en": "2026-12-30T05:34:22.343548Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编程智能体可调用同一个函数生成逐字注音和声调练习的参考答案。",
        "en": "A coding agent can use the same function to annotate each character and produce an answer key for tone drills."
      },
      "source_url": "https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/packages/pinyin-pro/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "occurred_at": "2026-12-29T18:27:44Z",
        "url": "https://github.com/zh-lx/pinyin-pro/pull/392",
        "reviewed_at": "2026-12-30T05:34:22.343548Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "有更新，涉及 `toneNone` 未去除数字声调的问题。",
          "en": "The pull request addressed numeric tone markers left in the output by `toneNone`."
        }
      }
    ],
    "sources": [
      {
        "title": "packages/pinyin-pro/README.md",
        "url": "https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/packages/pinyin-pro/README.md"
      },
      {
        "title": "README.md",
        "url": "https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/package.json"
      },
      {
        "title": "packages/pinyin-pro/package.json",
        "url": "https://github.com/zh-lx/pinyin-pro/blob/0785234b4dc0fa3ea9f244e3d77703b2df6a9db4/packages/pinyin-pro/package.json"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/zh-lx/pinyin-pro"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "hanzi-to-pinyin",
        "tone-conversion",
        "polyphonic-character-disambiguation",
        "pinyin-matching",
        "ruby-annotation"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text",
        "html-css"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import { pinyin } from \"pinyin-pro\"",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "zh-lx/pinyin-pro",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMDcwODkwMTA=",
    "stargazers_count": 4789,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/zh-lx/pinyin-pro"
  }
}
```

</details>
