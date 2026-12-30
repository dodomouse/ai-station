# Tone.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tonejs/Tone.js](https://github.com/Tonejs/Tone.js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 15209 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530854Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:46.660602Z |

## 中文

`Tone.js`（npm 包名 `tone`）是构建在浏览器 Web Audio API 之上的 MIT 开源交互式音乐与程序化音频框架，使用 TypeScript 编写，同时兼顾音乐创作者熟悉的 DAW（数字音频工作站）概念与底层信号模块化编程能力。

在 AI 编码智能体生成网页电子乐器、HTML5 游戏程序化音效、音序器（Sequencer）或互动视听艺术页面时，可直接通过 `import * as Tone from "tone"` 调用内置合成器（如 `Tone.Synth`）、效果器、支持音高/节拍记谱法的采样级精确时钟（如 `"C4"`、`"8n"`、`"1m"`）以及全局走带调度器（`Tone.getTransport()`、`Tone.Loop`、`Tone.Part`）。

### 主要功能

- **开箱即用的合成器与效果器构建块**：提供 `Tone.Synth`（振荡器 + ADSR 包络）等预置合成器、音效节点与底层控制信号模块，可通过 `.toDestination()` 直接连接主输出。
- **音乐语义化采样级时间表达**：对 `AudioContext` 时钟进行抽象，所有时间参数既支持秒数，也支持速度相对记谱字符串（如四分音符 `"4n"`、八分三连音 `"8t"`、一小节 `"1m"`）以及赫兹或音高-八度记法（如 `440` 或 `"D#2"`）。
- **DAW 级全局走带与循环编排**：通过 `Tone.getTransport()` 提供可随时启动、停止、循环和动态调速的全局时间轴，配合 `Tone.Loop` 与 `Tone.Part` 同步多轨音乐事件。

### 环境要求

- 支持 Web Audio API 的现代 Web 浏览器环境，可通过 `npm install tone`（或预览版 `npm install tone@next`）在前端 TypeScript/JavaScript 项目中按 ES 模块或 UMD（`build/Tone.js`）引入。

### 使用限制

- **浏览器自动播放策略限制**：上游 README 特别强调，浏览器在用户触发交互事件（如 `"click"` 或 `"keydown"`）之前禁止播放任何音频；必须在用户事件回调中调用并 `await Tone.start()` 待 Promise 完成后再启动合成或调度，否则会导致静音或时间轴错位。
- 依赖浏览器 Web Audio `AudioContext` 运行时，不能在无 Web Audio 实现的纯 Node.js 终端进程中直接发声。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在前端项目中运行 `npm install tone` 安装依赖，并在代码中导入 `import * as Tone from "tone";`。
2. 在页面播放按钮的点击监听函数中执行 `await Tone.start();` 激活浏览器 `AudioContext`。
3. 创建合成器并触发音符，例如 `const synth = new Tone.Synth().toDestination(); synth.triggerAttackRelease("C4", "8n");`，或通过 `Tone.getTransport()` 编排多小节序列。

### 收录与来源

AI 任务用途已依据官方文档与 `package.json` 导出配置核对。Star 为 2026-12-30T04:20:46.660602Z 的 GitHub API 快照（15209），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/Tonejs/Tone.js/commit/1c08fdaf778c36cdacca45cbabd145a36750bc72)（`v15.5.115`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/README.md)
- [主入口源码 / Main entry (`Tone/index.ts`)](https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/Tone/index.ts)
- [包清单 / package.json](https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/package.json)
- [API 文档 / Official API docs](https://tonejs.github.io/docs/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Tonejs/Tone.js)

## English

`Tone.js` (`tone` on npm) is an MIT-licensed TypeScript Web Audio framework for creating interactive music and procedural audio in the browser, offering DAW-style transport scheduling alongside modular synthesizers, effects, and control signals.

AI coding agents generating web instruments, interactive music apps, HTML5 game sound effects, or algorithmic compositions can script musical notes and timelines directly in code (`import * as Tone from "tone"`) without external audio asset files.

### Features

- **Prebuilt synths, effects, and signal blocks**: Provides instruments like `Tone.Synth` (oscillator + ADSR envelope), effects, and modular Web Audio building blocks routed via `.toDestination()`.
- **Sample-accurate musical time notation**: Abstracts `AudioContext` time (`Tone.now()`) so scheduling methods accept either seconds or tempo-relative musical notation (`"4n"`, `"8t"`, `"1m"`) alongside Hz or pitch-octave strings (`"C4"`, `"D#2"`).
- **Global DAW Transport and event loops**: Exposes `Tone.getTransport()`, `Tone.Loop`, and `Tone.Part` to start, stop, loop, and synchronize multi-part musical arrangements dynamically.

### Requirements

- A modern browser supporting the Web Audio API, installed via `npm install tone` (ESM `build/esm/index.js` with TypeScript declarations `build/esm/index.d.ts`, or browser bundle `build/Tone.js`).

### Limitations

- **Browser user-gesture requirement**: Browsers block audio playback until a user action (`"click"`, `"keydown"`, etc.) invokes `await Tone.start()`; scheduling or triggering sound before that Promise resolves causes silence or faulty timing.
- Requires a browser Web Audio `AudioContext` runtime rather than a headless server-only Node.js process.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Install the package with `npm install tone` and import it via `import * as Tone from "tone";`.
2. Call `await Tone.start();` inside a user-triggered event listener such as a play button click handler.
3. Instantiate a synth (`const synth = new Tone.Synth().toDestination();`) and play or schedule notes (`synth.triggerAttackRelease("C4", "8n");` or via `Tone.getTransport()`).

### Review and sources

The documented AI task use was reviewed against the official README and `package.json`. The Star snapshot at 2026-12-30T04:20:46.660602Z records 15209 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/Tonejs/Tone.js/commit/1c08fdaf778c36cdacca45cbabd145a36750bc72) (`v15.5.115`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/README.md)
- [主入口源码 / Main entry (`Tone/index.ts`)](https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/Tone/index.ts)
- [包清单 / package.json](https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/package.json)
- [API 文档 / Official API docs](https://tonejs.github.io/docs/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Tonejs/Tone.js)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530854Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "tone-js",
    "name": "Tone.js",
    "repository": "Tonejs/Tone.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzYxODkwMQ==",
    "category": "media",
    "summary": {
      "zh-CN": "基于浏览器 Web Audio API 的 MIT 开源 TypeScript 交互音乐与程序化合成框架，内置合成器、效果器、音符/节拍时间记法与全局 DAW Transport 调度器。",
      "en": "MIT-licensed TypeScript Web Audio framework (`tone`) for browser-based interactive music, procedural sound effects, synthesizers, tempo-relative note scheduling, and DAW-style Transport orchestration."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530854Z",
        "en": "2026-12-30T04:20:55.530854Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "让 AI 编码智能体无需外部音频素材即可直接用纯 TypeScript/JavaScript 代码生成网页合成器、音序器、算法作曲和 HTML5 游戏交互音效。",
        "en": "Enables AI coding agents to synthesize interactive browser music, sequencers, algorithmic compositions, and HTML5 game sound effects purely through typed JavaScript/TypeScript code."
      },
      "source_url": "https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tonejs/Tone.js/commit/1c08fdaf778c36cdacca45cbabd145a36750bc72",
        "occurred_at": "2026-12-29T21:10:17Z",
        "reviewed_at": "2026-12-30T04:20:55.530854Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 v15.5.115 版本提交，证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub v15.5.115 commit establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/README.md"
      },
      {
        "title": "主入口源码 / Main entry (Tone/index.ts)",
        "url": "https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/Tone/index.ts"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/Tonejs/Tone.js/blob/1c08fdaf778c36cdacca45cbabd145a36750bc72/package.json"
      },
      {
        "title": "API 文档 / Official API docs",
        "url": "https://tonejs.github.io/docs/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/Tonejs/Tone.js"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "browser-web-audio-synthesis",
        "daw-transport-timeline-scheduling",
        "tempo-relative-musical-timing",
        "programmable-synths-and-audio-effects"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import * as Tone from \"tone\"",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tonejs/Tone.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzYxODkwMQ==",
    "stargazers_count": 15209,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/Tonejs/Tone.js"
  }
}
```

</details>
