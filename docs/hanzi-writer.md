# Hanzi Writer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[chanind/hanzi-writer](https://github.com/chanind/hanzi-writer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 5116 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343496Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

Hanzi Writer（`chanind/hanzi-writer`）是面向汉字笔顺动画演示与交互式笔顺描红测验的 MIT 开源 JavaScript / TypeScript 前端库，同时支持简体字与繁体字。

开发者或编程智能体在生成语文识字卡片、电子练字帖与互动识字网页时，可通过 `hanzi-writer` 按笔画顺序逐笔渲染汉字并校验学习者的手写笔画测验，无需自行维护底层汉字轮廓路径与笔画判定算法。

### 主要功能

- **简繁汉字逐笔动画演示**：支持简体中文与繁体中文字符的笔顺动画控制，适合识字生字卡、字帖预览和课文单字讲解界面。
- **交互式笔顺练习与测验（Quiz）**：内置笔顺测验能力，可在网页中引导学习者按正确笔画顺序描红书写并给予即时反馈。
- **标准化前端模块打包与独立字库数据**：`package.json` 同时导出 CommonJS（`dist/index.cjs.js`）、ES Module（`dist/index.esm.js`）与 TypeScript 类型声明（`dist/types/index.esm.d.ts`），配套的汉字 SVG 与笔顺数据托管于独立的 `chanind/hanzi-writer-data` 包。

### 环境要求

- 浏览器 DOM 运行环境（SVG / Canvas 渲染），可直接通过 npm 或 Yarn（`hanzi-writer`）接入前端应用。
- 本地构建或参与上游开发需安装 Node.js 与 Yarn（运行 `yarn install`、`yarn test`、`yarn build`）。

### 使用限制

- 仅负责汉字笔顺图形动画与笔顺书写测验，不包含汉语拼音转换、词语释义或自由手写 OCR 识别（需要注音时可搭配拼音库使用）。
- 代码采用 MIT 许可，但其配套汉字图形与笔顺数据源自 `skishore/makemeahanzi`（提取自文鼎科技 1999 年发布的字体），数据部分遵循 **Arphic Public License**（`ARPHICPL.TXT`）；再分发字库数据时需遵守对应署名与许可要求。
- 如不在本地自托管 `hanzi-writer-data` 字库 JSON 文件，运行时需加载远端字库数据。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在前端项目中安装 `hanzi-writer`（如 `npm install hanzi-writer` 或 `yarn add hanzi-writer`），并查阅 [官方文档](https://hanziwriter.org)（或 [GitHub Pages 文档](https://chanind.github.io/hanzi-writer)）与 [在线演示](https://chanind.github.io/hanzi-writer/demo.html)。
2. 在模块代码中通过 `import HanziWriter from 'hanzi-writer'` 引入，绑定页面目标 DOM 容器创建目标汉字实例。
3. 调用实例方法播放笔顺动画或开启笔顺练习测验；如需离线部署，可配合 `hanzi-writer-data` 本地加载汉字数据。

### 收录与来源

AI 时代任务可用性已依据官方 README 与 `package.json` 核对：编程智能体与教育应用可直接导入 `hanzi-writer` 生成可交互的简繁汉字笔顺动画页与生字描红测验组件。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（5116），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-16 · PR #347](https://github.com/chanind/hanzi-writer/pull/347)。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月复核窗口内的仓库活动证据，不代表变更已合入或问题已解决。许可不作为本次准入条件（上游代码采用 MIT 许可，配套字库数据采用 Arphic Public License）。

- [官方 README / Official README](https://github.com/chanind/hanzi-writer/blob/83a762374e2344f2fb8cceca4a2ac5dfeca386f5/README.md)
- [包清单 / package.json](https://github.com/chanind/hanzi-writer/blob/83a762374e2344f2fb8cceca4a2ac5dfeca386f5/package.json)
- [官方网站 / Official website](https://hanziwriter.org)
- [在线演示 / Live demo](https://chanind.github.io/hanzi-writer/demo.html)
- [字库数据仓库 / Hanzi Writer Data](https://github.com/chanind/hanzi-writer-data)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/chanind/hanzi-writer)

## English

Hanzi Writer (`chanind/hanzi-writer`) is an MIT-licensed JavaScript and TypeScript library for rendering Chinese character stroke-order animations and interactive stroke-order practice quizzes, supporting both simplified and traditional characters.

Coding agents and web developers building Chinese literacy flashcards, digital copybooks, and interactive language drills can import `hanzi-writer` to animate strokes and quiz learners directly in the browser without building custom glyph vector paths or stroke-matching logic.

### Features

- **Simplified and traditional stroke-order animations**: Renders stroke-by-stroke character animations for both simplified and traditional Chinese characters.
- **Interactive stroke-order practice quizzes**: Lets learners trace characters in the browser to test and reinforce correct stroke sequence.
- **Modern module builds and decoupled character data**: Ships CommonJS (`dist/index.cjs.js`), ES Module (`dist/index.esm.js`), and TypeScript declaration (`dist/types/index.esm.d.ts`) targets, paired with character SVG and stroke data derived from `Make Me A Hanzi` in `chanind/hanzi-writer-data`.

### Requirements

- A browser DOM environment supporting SVG/Canvas rendering, installed via npm or Yarn (`hanzi-writer`).
- Local development and testing of the upstream repository require Node.js and Yarn (`yarn install`, `yarn test`, `yarn build`).

### Limitations

- Focused strictly on character stroke-order animation and stroke-sequence quizzing; it does not provide pinyin romanization, dictionary definitions, or freehand OCR.
- While the library code is MIT-licensed, the underlying character SVG and stroke data (derived from `skishore/makemeahanzi` using 1999 Arphic Technology fonts) is governed by the **Arphic Public License** (`ARPHICPL.TXT`).
- Offline deployments must bundle or self-host character JSON files from `hanzi-writer-data` rather than relying on remote data loading.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Add `hanzi-writer` to your web project via npm or Yarn, and review the documentation at [hanziwriter.org](https://hanziwriter.org) (or [chanind.github.io/hanzi-writer](https://chanind.github.io/hanzi-writer)) and the [live demo](https://chanind.github.io/hanzi-writer/demo.html).
2. Import the library with `import HanziWriter from 'hanzi-writer'` and attach an instance to a target DOM element for the desired character.
3. Trigger stroke-order animations or launch interactive stroke quizzes, optionally supplying a custom data loader backed by local `hanzi-writer-data` files for offline operation.

### Review and sources

AI-era task usability was reviewed against the official README and `package.json`: coding agents and education tools can programmatically embed simplified and traditional Chinese stroke-order animations and interactive quizzes via `import HanziWriter from 'hanzi-writer'`. The Star snapshot at 2026-12-30T05:34:14.618574Z records 5116 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-16 · PR #347](https://github.com/chanind/hanzi-writer/pull/347).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion (code is MIT; character stroke data uses the Arphic Public License).

- [官方 README / Official README](https://github.com/chanind/hanzi-writer/blob/83a762374e2344f2fb8cceca4a2ac5dfeca386f5/README.md)
- [包清单 / package.json](https://github.com/chanind/hanzi-writer/blob/83a762374e2344f2fb8cceca4a2ac5dfeca386f5/package.json)
- [官方网站 / Official website](https://hanziwriter.org)
- [在线演示 / Live demo](https://chanind.github.io/hanzi-writer/demo.html)
- [字库数据仓库 / Hanzi Writer Data](https://github.com/chanind/hanzi-writer-data)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/chanind/hanzi-writer)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343496Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hanzi-writer",
    "name": "Hanzi Writer",
    "repository": "chanind/hanzi-writer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDAxNTY0Ng==",
    "category": "knowledge",
    "summary": {
      "zh-CN": "支持简体字与繁体字的 MIT 开源汉字笔顺动画与交互式描红测验 JavaScript/TypeScript 库，提供 ESM/CJS 模块与类型声明，便于在识字卡片与电子字帖网页中嵌入笔顺演示与练习。",
      "en": "MIT-licensed JavaScript/TypeScript library for simplified and traditional Chinese character stroke-order animations and interactive stroke practice quizzes, shipping ESM/CJS builds and TypeScript types."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343496Z",
        "en": "2026-12-30T05:34:22.343496Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为编程智能体生成交互式语文生字卡、电子练字帖和汉字笔顺测验网页提供开箱即用的 JS/TS 组件接口。",
        "en": "Gives coding agents and educational web apps a programmatic JS/TS SDK to render Chinese character stroke-order animations and interactive stroke quizzes."
      },
      "source_url": "https://github.com/chanind/hanzi-writer/blob/83a762374e2344f2fb8cceca4a2ac5dfeca386f5/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/chanind/hanzi-writer/pull/347",
        "occurred_at": "2026-12-16T10:48:58Z",
        "reviewed_at": "2026-12-30T05:34:22.343496Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #347 在复核窗口内有活动更新记录；PR 或 issue 仅证明近三个日历月内存在仓库活动，不代表变更已合入或问题已解决，亦不代表实机运行验证。",
          "en": "Activity on pull request #347 establishes repository activity within the three-calendar-month review window only, not a merged change, resolved issue, or runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/chanind/hanzi-writer/blob/83a762374e2344f2fb8cceca4a2ac5dfeca386f5/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/chanind/hanzi-writer/blob/83a762374e2344f2fb8cceca4a2ac5dfeca386f5/package.json"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://hanziwriter.org"
      },
      {
        "title": "在线演示 / Live demo",
        "url": "https://chanind.github.io/hanzi-writer/demo.html"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/chanind/hanzi-writer"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "chinese-character-stroke-order-animation",
        "interactive-hanzi-stroke-quiz",
        "simplified-and-traditional-hanzi-rendering",
        "svg-and-canvas-character-practice"
      ],
      "inputs": [
        "text",
        "json-yaml"
      ],
      "outputs": [
        "svg-diagram",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import HanziWriter from 'hanzi-writer'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "chanind/hanzi-writer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDAxNTY0Ng==",
    "stargazers_count": 5116,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/chanind/hanzi-writer"
  }
}
```

</details>
