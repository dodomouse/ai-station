# pinyin (hotoo/pinyin)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[hotoo/pinyin](https://github.com/hotoo/pinyin)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7837 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343516Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

`hotoo/pinyin` 是采用 MIT 许可开源的 JavaScript/TypeScript 汉字转拼音工具库与命令行套件（`汉字拼音 ➜ hàn zì pīn yīn`），以 `turbo` + `pnpm` Monorepo 组织核心转换包 `pinyin`（`packages/pinyin`）、全局命令行工具 `pinyin-cli`（`packages/pinyin-cli`）与文档演示站点 `apps/website`（`pinyin.js.org`）。

在 AI 编码智能体构建中文识字与语言学习课件、TTS 语音前端注音预处理、中文检索排序索引或批处理文本转写脚本时，可直接在代码中引入 `import { pinyin } from 'pinyin'`，或在终端调用 `pinyin` CLI 完成离线汉字拼音转换。

### 主要功能

- **JavaScript/TypeScript 核心转换库（`packages/pinyin`）**：包含主入口 `packages/pinyin/index.ts` 及核心拼音映射、分词与格式化模块（`src/pinyin.ts`、`src/segment.ts`、`src/format.ts`、`src/declare.ts`），支持将中文文本转换为带声调等规范格式的拼音结果。
- **即装即用的命令行工具（`packages/pinyin-cli`）**：提供独立可执行入口 `packages/pinyin-cli/bin/cli.js`，全局安装后可在终端直接执行 `pinyin 中文` 或 `pinyin --help` 进行快速转写。
- **Monorepo 工具链与在线文档站点**：仓库包含 `apps/website`（托管于 `https://pinyin.js.org` 及 v4 API 文档）与 `packages/tools` 配套工具，便于查阅参数与在线演示。

### 环境要求

- Node.js `>= 18`（据仓库根目录 `package.json` 的 `engines.node` 字段）。
- 作为依赖包使用时可通过 `npm install pinyin`（或全局安装 CLI `npm install pinyin-cli -g`）引入；参与上游 Monorepo 构建与测试需使用 `pnpm@10.0.0` 与 `turbo`（根配置 `pnpm.onlyBuiltDependencies` 包含原生分词依赖 `nodejieba`）。

### 使用限制

- 专注于中文汉字到汉语拼音的转换、分词辅助消歧与格式化输出，不包含语音合成（TTS）或非中文语种音译能力。
- 仓库 README 目录结构中列出的 `packages/pinyin-react` 标注为“即将推出”，选型时应以已发布的 `pinyin` 核心库与 `pinyin-cli` 为准。
- 在启用基于 `nodejieba` 的原生分词构建环境时，需具备兼容当前 Node.js 版本的本地编译或预编译环境。
- 本次为文档复核，未安装或运行上游项目。所引提交仅证明复核窗口内仓库存在维护活动，不代表运行验证。许可不作为本次准入条件。

### 开始使用

1. 在 Node.js / TypeScript 项目中执行 `npm install pinyin` 安装核心库；若仅需终端命令，执行 `npm install pinyin-cli -g`。
2. 在代码中通过 `import { pinyin } from 'pinyin'` 调用 `pinyin('中文')`，或在终端运行 `pinyin 中文`、`pinyin --help` 查看格式化与分词选项。
3. 查阅 [pinyin.js.org v4 API 文档](https://pinyin.js.org/api/v4/index.html) 核对详细返回结构与配置参数。

### 收录与来源

AI 任务用途已依据官方 README、根目录 `package.json` 与核心源码路径核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（7837），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-26 · commit](https://github.com/hotoo/pinyin/commit/04aa88dd5598c8282bbc9eb69614035c899f6efd)（`fix: update CI workflow to include additional paths and improve cover…`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内活动证据，不代表实机运行验证。许可不作为本次准入条件（仓库采用 MIT 许可）。

- [官方中文 README / Official README](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/README.md)
- [官方英文 README / English README (`README.en_US.md`)](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/README.en_US.md)
- [核心库入口 / Core package (`packages/pinyin/index.ts`)](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/packages/pinyin/index.ts)
- [命令行入口 / CLI entrypoint (`packages/pinyin-cli/bin/cli.js`)](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/packages/pinyin-cli/bin/cli.js)
- [包清单 / package.json](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/package.json)
- [官方网站 / Official website](https://pinyin.js.org)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/hotoo/pinyin)

## English

`hotoo/pinyin` is an MIT-licensed JavaScript/TypeScript Chinese character-to-Pinyin transliteration toolkit (`汉字拼音 ➜ hàn zì pīn yīn`), organized as a `turbo` + `pnpm` monorepo containing the core `pinyin` SDK (`packages/pinyin`), the `pinyin-cli` command-line utility (`packages/pinyin-cli`), and the documentation site (`apps/website` at `pinyin.js.org`).

AI coding agents and developers building Chinese literacy and language-learning apps, TTS pronunciation preprocessing pipelines, phonetic search/sorting indexes, or shell text-processing workflows can invoke `import { pinyin } from 'pinyin'` directly in code or run the `pinyin` CLI locally offline.

### Features

- **TypeScript/JavaScript core SDK (`packages/pinyin`)**: Exposes `packages/pinyin/index.ts` backed by modular conversion, segmentation, and formatting sources (`src/pinyin.ts`, `src/segment.ts`, `src/format.ts`, `src/declare.ts`) for converting Chinese text into Pinyin representations.
- **Standalone command-line interface (`packages/pinyin-cli`)**: Ships `packages/pinyin-cli/bin/cli.js` so users and automation scripts can install `pinyin-cli` globally and run `pinyin 中文` or `pinyin --help` in the terminal.
- **Monorepo docs and API reference**: Includes `apps/website` powering `https://pinyin.js.org` and its v4 API reference alongside `packages/tools`.

### Requirements

- Node.js `>= 18` (specified by `engines.node` in the root `package.json`).
- Installable via npm (`npm install pinyin` or `npm install pinyin-cli -g`). Building and testing the upstream monorepo uses `pnpm@10.0.0` and `turbo` (with `nodejieba` listed in `pnpm.onlyBuiltDependencies`).

### Limitations

- Scoped strictly to Chinese Hanzi-to-Pinyin conversion, word-segmentation helpers, and Pinyin formatting; it does not perform audio speech synthesis or non-Chinese transliteration.
- `packages/pinyin-react` is noted in the upstream README directory overview as upcoming (`即将推出`), so integrations should rely on the published `pinyin` and `pinyin-cli` packages.
- Workflows building `nodejieba` native bindings in the workspace require a compatible Node.js build toolchain.
- This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion.

### Getting started

1. Install the library with `npm install pinyin`, or install the global CLI with `npm install pinyin-cli -g`.
2. Call `import { pinyin } from 'pinyin'` and `pinyin('中文')` in TypeScript/JavaScript, or run `pinyin 中文` (`pinyin --help` for flags) from a shell.
3. Consult the [v4 API documentation](https://pinyin.js.org/api/v4/index.html) for formatting and segmentation options.

### Review and sources

The documented AI task use was reviewed against the official README files, root `package.json`, and package entrypoints. The Star snapshot at 2026-12-30T05:34:14.618574Z records 7837 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-26 · commit](https://github.com/hotoo/pinyin/commit/04aa88dd5598c8282bbc9eb69614035c899f6efd) (`fix: update CI workflow to include additional paths and improve cover…`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (MIT licensed).

- [官方中文 README / Official README](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/README.md)
- [官方英文 README / English README (`README.en_US.md`)](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/README.en_US.md)
- [核心库入口 / Core package (`packages/pinyin/index.ts`)](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/packages/pinyin/index.ts)
- [命令行入口 / CLI entrypoint (`packages/pinyin-cli/bin/cli.js`)](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/packages/pinyin-cli/bin/cli.js)
- [包清单 / package.json](https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/package.json)
- [官方网站 / Official website](https://pinyin.js.org)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/hotoo/pinyin)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343516Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hotoo-pinyin",
    "name": "pinyin (hotoo/pinyin)",
    "aliases": {
      "zh-CN": [
        "汉字拼音转换工具",
        "pinyin",
        "pinyin-cli"
      ],
      "en": [
        "pinyin",
        "pinyin-cli",
        "pinyin.js.org"
      ]
    },
    "repository": "hotoo/pinyin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4MDIyMjk=",
    "category": "development",
    "summary": {
      "zh-CN": "MIT 开源的 JavaScript/TypeScript 汉字转拼音工具库与命令行套件（`pinyin` 与 `pinyin-cli`），支持分词消歧、声调格式化及本地离线 CLI/SDK 调用。",
      "en": "MIT-licensed JavaScript/TypeScript Chinese Hanzi-to-Pinyin conversion SDK (`pinyin`) and global CLI (`pinyin-cli`) supporting segmentation-aware transliteration and tone formatting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343516Z",
        "en": "2026-12-30T05:34:22.343516Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体构建中文识字教学应用、TTS 发音注音预处理、拼音检索排序与终端批量文本转写提供可直接调用的 TypeScript/JS SDK 与 `pinyin-cli` 命令行入口。",
        "en": "Provides a directly callable TypeScript/JavaScript SDK and `pinyin-cli` command for AI agents building Chinese language-learning tools, TTS phonetic preprocessing, and pinyin search/indexing pipelines."
      },
      "source_url": "https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/hotoo/pinyin/commit/04aa88dd5598c8282bbc9eb69614035c899f6efd",
        "occurred_at": "2026-12-26T12:52:16Z",
        "reviewed_at": "2026-12-30T05:34:22.343516Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的仓库提交，证明近 3 个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub commit establishes repository activity within the three-calendar-month review window; it does not constitute runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方中文 README / Official README",
        "url": "https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/README.md"
      },
      {
        "title": "官方英文 README / English README (README.en_US.md)",
        "url": "https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/README.en_US.md"
      },
      {
        "title": "核心库入口 / Core package (packages/pinyin/index.ts)",
        "url": "https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/packages/pinyin/index.ts"
      },
      {
        "title": "命令行入口 / CLI entrypoint (packages/pinyin-cli/bin/cli.js)",
        "url": "https://github.com/hotoo/pinyin/blob/04aa88dd5598c8282bbc9eb69614035c899f6efd/packages/pinyin-cli/bin/cli.js"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://pinyin.js.org"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/hotoo/pinyin"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk",
        "cli"
      ],
      "capabilities": [
        "chinese-hanzi-to-pinyin-conversion",
        "chinese-word-segmentation-pinyin",
        "tone-mark-and-pinyin-formatting",
        "command-line-pinyin-transliteration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "browser"
      ],
      "callable_entrypoint": "import { pinyin } from 'pinyin'",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "hotoo/pinyin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4MDIyMjk=",
    "stargazers_count": 7837,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/hotoo/pinyin"
  }
}
```

</details>
