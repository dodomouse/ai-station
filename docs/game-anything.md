# Game-Anything

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 4276 |
| 评估时间 / Evaluated at | 2026-12-09T16:00:58.309541Z |

## 中文

Game-Anything 是一套装进 AI 编程助手的教育游戏开发工具包，用一句话把想学的知识做成浏览器里能打开的小游戏。知识被写进游戏规则：要赢就得真的用对这门知识，而不是做选择题。同一款游戏也是 AI 智能体的训练环境，人在浏览器里点，智能体通过接口按相同规则一局局地玩。学习循环是「学 → 做 → 玩 → 反思 → 改进」。官方首页 AGX 提供游戏大厅（GameHub）和智能体竞技场，智能体在其中对战、协作与进化。

### 主要功能

- 把学习目标交给 AI 编程助手，按技能与模板生成浏览器游戏；`ga` 命令负责启动预览、检查规则、打包与发布。
- 提供 `ga init`、`ga serve`、`ga checkpoint`、`ga verify`、`ga pack`、`ga publish`、`ga mod` 等命令。一次安装即把技能装入 Codex、Claude Code、WorkBuddy、Gemini CLI、Cursor、OpenCode、GitHub Copilot 与 nanobot 等助手。
- `ga verify` 执行六项检查：能打开并游玩、新手能看懂、风格达标、好玩公平、由领域规则决定结果、可复现且智能体可训练（在留出任务上超过固定基线）。
- Agent API 提供 JavaScript 与 Python 客户端，以及随机、贪心、Q-learning、PPO 等基线策略；`ga env` 用 JSON Lines 启动训练环境，`ga arena` 给出策略在固定任务与留出任务上的结果。
- 首发 16 款游戏覆盖 10 个领域；GameHub 可浏览、试玩并按投稿指南提交 PR 上架，可玩的游戏还能生成离线 ZIP。

### 环境要求

- 制作游戏需 Node.js 20.10 或更新版本；使用 Python 客户端需 Python 3.10 或更新版本，并准备一个受支持的 AI 编程助手。
- 从源码安装需 `git clone` 后 `npm install`。安装器会下载 Chromium 供智能体截图检查；若下载失败，可在工作区运行 `npx --no-install playwright install chromium`。
- Windows 用户需在 Git Bash 或 WSL 中执行；自动浏览器检查需另行安装 Playwright Chromium。

### 使用限制

- 生成游戏时模型调用沿用所用编程助手的账号与计费方式，项目本身不绑定某个大模型。
- 题材偏理工医（16 款中 12 款）；历史、地理、文学、哲学及数学本身尚未覆盖，官方未给出补齐时间。
- 首次做出一款游戏门槛不低：装环境、与助手多轮对话、试玩改稿，一个下午通常不够；单局约二十分钟，替代不了系统课程。
- 项目 2026-12-06 才首次公开，没有正式版本号，接口和游戏都可能变动；素材中的 `install.sh "$workspace" --codex` 为旧写法，现在一次安装即为每个编程助手放好技能副本。

### 开始使用

1. 按[快速开始](https://github.com/HKUDS/Game-Anything/blob/main/README.md#quick-start)：`git clone https://github.com/HKUDS/Game-Anything.git game-anything && cd game-anything && npm install`，再用 `node harness/cli/ga.mjs --help` 确认 CLI。
2. 在单独工作区安装：`workspace=$(mktemp -d); bash scripts/install.sh "$workspace"; cd "$workspace"`，用编程助手打开该工作区，一句话描述想学的主题即可开始。
3. 用模板做首款游戏：`npx --no-install ga init first-game --id first-game --title "First Game" --template room-management`，随后 `npx --no-install ga serve first-game`；玩现成作品可在浏览器打开 [GameHub](https://agx.cool/#/gamehub)，中文界面加 `?lang=zh-CN`。

### 收录与来源

AI 任务用途依据官方 README 核对：项目是面向 AI 编程助手的工具包，其 Agent API、`ga env` / `ga arena` 与智能体训练环境确实帮助 AI 完成训练与评估这类具体任务。Star 快照 4276 达到总量 ≥1,000 条件；近期活动见 2026-12-09 的 commit。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/HKUDS/Game-Anything/blob/main/README.md)
- [AGX 官方首页](https://agx.cool/)
- [GameHub](https://agx.cool/#/gamehub)
- [2026-12-09 commit](https://github.com/HKUDS/Game-Anything/commit/b426224c327e9452aed548ae1702b8efd164b75f)

## English

Game-Anything is an educational game-development toolkit that plugs into AI coding assistants. It turns anything you want to learn into a browser game: knowledge is encoded in the rules, so winning requires actually using the knowledge rather than answering multiple-choice questions. Each game is also a training environment for AI agents — people click in a browser while agents play by the same rules through an API. Its learning loop is Learn → Build → Play → Reflect → Improve. The official AGX site hosts a GameHub and an agent arena where agents compete, collaborate and evolve.

### Features

- Describe a learning goal to an AI coding assistant; it builds a browser game from the provided skills and templates. The `ga` CLI starts previews, checks rules, packages and publishes.
- Commands include `ga init`, `ga serve`, `ga checkpoint`, `ga verify`, `ga pack`, `ga publish` and `ga mod`. One installer run adds the skills to Codex, Claude Code, WorkBuddy, Gemini CLI, Cursor, OpenCode, GitHub Copilot and nanobot.
- `ga verify` runs six checks: opens and plays, a newcomer knows what to do, looks good in the chosen style, fun and fair, outcomes decided by domain rules, and replays reliably with agents trainable (beating a frozen baseline on held-out tasks).
- The Agent API offers JavaScript and Python clients plus random, greedy, Q-learning and PPO baselines; `ga env` starts training environments via JSON Lines and `ga arena` reports strategies on fixed and held-out tasks.
- Sixteen launch games span ten fields; GameHub lets you browse, play and submit a PR for publication, and playable games get an offline ZIP.

### Requirements

- Building games needs Node.js 20.10 or later; the Python client needs Python 3.10 or later, plus a supported AI coding assistant.
- Source install requires `git clone` then `npm install`. The installer downloads Chromium for agent screenshots; if that fails, run `npx --no-install playwright install chromium` in the workspace.
- On Windows, run from Git Bash or WSL. Automated browser checks require Playwright Chromium.

### Limitations

- When generating games, model calls use the chosen assistant's account and billing; the project is not tied to a specific LLM.
- Topics skew STEM/medicine (12 of 16 games); history, geography, literature, philosophy and mathematics itself are not yet covered, with no date given.
- The first game has a real learning curve: setup, several rounds with the assistant, and playtesting; one afternoon is usually not enough. A single run is about twenty minutes and cannot replace a full course.
- First released 2026-12-06 with no stable version number; interfaces and games may change. The circulated `install.sh "$workspace" --codex` is outdated — one install now sets up skills for every supported coding agent.

### Getting started

1. Follow the [quick start](https://github.com/HKUDS/Game-Anything/blob/main/README.md#quick-start): `git clone https://github.com/HKUDS/Game-Anything.git game-anything && cd game-anything && npm install`, then `node harness/cli/ga.mjs --help`.
2. Install into a separate workspace: `workspace=$(mktemp -d); bash scripts/install.sh "$workspace"; cd "$workspace"`. Open it in your assistant and describe a topic in one sentence.
3. Build a first game from a template: `npx --no-install ga init first-game --id first-game --title "First Game" --template room-management`, then `npx --no-install ga serve first-game`. To play existing titles, open [GameHub](https://agx.cool/#/gamehub); add `?lang=en` or `?lang=zh-CN` to switch language.

### Review and sources

The documented AI task use was reviewed: the project is a toolkit for AI coding assistants, and its Agent API, `ga env` / `ga arena` and agent training environments concretely help AI complete training and evaluation tasks. The Star snapshot of 4276 meets the total-Star threshold of 1,000; recent activity includes a 2026-12-09 commit. This is a documentation review; the upstream software was not installed or run.

- [Official README](https://github.com/HKUDS/Game-Anything/blob/main/README.md)
- [AGX](https://agx.cool/)
- [GameHub](https://agx.cool/#/gamehub)
- [2026-12-09 commit](https://github.com/HKUDS/Game-Anything/commit/b426224c327e9452aed548ae1702b8efd164b75f)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/HKUDS/Game-Anything/commit/b426224c327e9452aed548ae1702b8efd164b75f) (2026-12-09T06:33:07Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489869&idx=1&sn=e54b7d1153844aa7d417be1b6cd99ce5&chksm=e8be0591dfc98c87762ad77511bc8ee1a668a840cb33974c2fce018bbe7d85c71b5ea51a100b)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T16:00:58.309541Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "game-anything",
    "name": "Game-Anything",
    "repository": "HKUDS/Game-Anything",
    "repo_node_id": "R_kgDOWImaRw",
    "category": "knowledge",
    "summary": {
      "zh-CN": "面向编程智能体的教育游戏开发技能与 ga CLI，将领域知识编码为可游玩的浏览器游戏，并提供 Python/JS 智能体训练与竞技评测环境。",
      "en": "Agent skill, ga CLI, and Python/JS SDK that builds rule-driven educational browser games from prompts and exposes JSONL training and arena evaluation environments."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T16:00:58.309541Z",
        "en": "2026-12-09T16:00:58.309541Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把知识写成规则、由 AI 编程助手生成浏览器教育游戏，并提供智能体训练与评估环境",
        "en": "Turns knowledge into game rules that AI coding assistants build into browser games, with agent training and evaluation environments"
      },
      "source_url": "https://github.com/HKUDS/Game-Anything/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/HKUDS/Game-Anything/commit/b426224c327e9452aed548ae1702b8efd164b75f",
        "occurred_at": "2026-12-09T06:33:07Z",
        "reviewed_at": "2026-12-09T16:00:58.309541Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/HKUDS/Game-Anything/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489869&idx=1&sn=e54b7d1153844aa7d417be1b6cd99ce5&chksm=e8be0591dfc98c87762ad77511bc8ee1a668a840cb33974c2fce018bbe7d85c71b5ea51a100b"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "cli",
        "agent-skill",
        "js-ts-sdk",
        "python-sdk",
        "web-ui"
      ],
      "capabilities": [
        "educational-browser-game-generation",
        "domain-rule-verification",
        "rl-agent-training-environment",
        "policy-arena-benchmarking",
        "offline-game-packaging"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml"
      ],
      "outputs": [
        "html-css",
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": "node harness/cli/ga.mjs --help",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "HKUDS/Game-Anything",
    "repo_node_id": "R_kgDOWImaRw",
    "stargazers_count": 4276,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T16:00:58.309541Z",
    "source_url": "https://api.github.com/repos/HKUDS/Game-Anything"
  }
}
```

</details>
