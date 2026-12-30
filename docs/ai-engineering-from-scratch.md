# AI Engineering from Scratch

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 82505 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:32.806714Z |

## 中文

这是一个从零学习 AI 工程的免费开源课程体系：542 节课、20 个阶段，覆盖 Python、TypeScript、Rust、Julia、Go。它强调先手写小版本并运行，再看生产工具如何实现，最后保留可复现的代码与评测结果。

它帮助 AI 完成任务的方式是提供 Agent Skill：一条命令即可把编码代理变成导师，按阶段授课、出题、定位卡点并运行本地实验与项目评分。

### 主要功能

- 三条学习路径：模型基础、LLM 系统、智能体与交付；另有 MCP 与 Agent Skills 专项路线。
- 交互式实验，如梯度下降可视化，可调学习率并对比优化器实现。
- 三个项目：Retrieval Evaluation Lab（Python）、Agent Trace Debugger（TypeScript）、Tool Call Firewall（Rust），带起始代码、参考实现与本地评分器。
- 导师技能包括 start-learning、learn、course-guide、learn-mcp、learn-agent-skills、check-understanding 等。
- 网页版可直接阅读课程，无需安装或克隆。

### 环境要求

- 必需：网页版只需浏览器，无需安装。AI 导师方式需要 Node.js、npx、一个支持技能的编码代理，以及可写的项目或用户技能目录；运行专项实验还需 `python3`。
- 可选：本地代码方式需要 git；部分课程用 Python 3.10+，TypeScript 项目需 Node.js 22.18+，Rust 项目需 Rust 与 Python 3 评分器；Julia、Go 等语言工具链按所选课程安装。
- 凭据：课程本身不需要模型密钥或数据源凭据；技能安装到所选宿主目录，按代理自身配置使用。

### 使用限制

- 542 课横跨 20 个阶段与多种语言，工具链随课程变化，不是单一运行环境。
- 导师方式依赖 Node.js、npx、兼容的代理宿主和可写技能目录；否则应改用网页版。
- 真实宿主上的技能发现、调用与卸载证据需要预检环境；否则相关记录待完成。
- 项目中的指标只描述给定的判定数据，不能证明答案正确性；Tool Call Firewall 只提供单次审批，不是持久授权或操作系统沙箱。

### 开始使用

1. 网页版：打开 aiengineeringfromscratch.com，阅读任意已完成的课程。
2. AI 导师：确认 `node`、`npx`、`python3` 可用，运行 `npx skills add rohitg00/ai-engineering-from-scratch`，按提示选择宿主与作用域，再用宿主命令开始学习。
3. 本地代码：`git clone` 仓库后进入目录，运行 `python3 phases/00-setup-and-tooling/01-dev-environment/code/verify.py --route beginner`。
4. 用 `scripts/project_test.py` 初始化并运行某个项目的阶段或全部检查。

### 来源

近三个月活动：[2026-12-08 · commit](https://github.com/rohitg00/ai-engineering-from-scratch/commit/37de61e822a7b7054554a94e099cd3bf65d6427b)（站点数据重建）。Star 快照 82505，评估时间 2026-12-09T04:04:32Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/README.md)
- [Website](https://aiengineeringfromscratch.com)

## English

This is a free, open-source AI engineering curriculum: 542 lessons across 20 phases in Python, TypeScript, Rust, Julia, and Go. It asks you to write and run a small version first, then see how production tools solve the same problem, and keep the code and evaluation results.

It supports AI tasks through an Agent Skill: one command turns a coding agent into a tutor that teaches lessons, quizzes you, locates where you are stuck, and runs local labs and graded projects.

### Features

- Three learning routes: model foundations, LLM systems, and agents and delivery, plus focused MCP and Agent Skills paths.
- Interactive labs such as gradient descent visualization with adjustable learning rate and optimizer comparisons.
- Three projects with starters, reference implementations, and local graders: Retrieval Evaluation Lab (Python), Agent Trace Debugger (TypeScript), and Tool Call Firewall (Rust).
- Tutor skills including start-learning, learn, course-guide, learn-mcp, learn-agent-skills, and check-understanding.
- A website offers every completed lesson without setup or cloning.

### Requirements

- Required: a browser for the website, with no installation. The AI tutor path needs Node.js, npx, a skill-capable coding agent, and a writable user or project skill scope; focused labs also need `python3`.
- Optional: local code needs git; some lessons use Python 3.10+, the TypeScript project needs Node.js 22.18+, and the Rust project needs Rust plus Python 3 for grading; Julia and Go toolchains are installed only for those lessons.
- Credentials: none required by the curriculum; skills install into the selected host directory and use the agent's own configuration.

### Limitations

- 542 lessons span 20 phases and several languages, so the toolchain varies by lesson rather than being a single environment.
- The tutor path depends on Node.js, npx, a compatible agent host, and a writable skill scope; otherwise use the website.
- Real-host discovery, invocation, and uninstall evidence requires a preflight environment; otherwise those records remain pending.
- Project metrics describe the supplied judgments and do not establish answer correctness; Tool Call Firewall provides single-use approvals, not persistent authorization or an OS sandbox.

### Getting started

1. Website: open aiengineeringfromscratch.com and read any completed lesson.
2. AI tutor: confirm `node`, `npx`, and `python3`, run `npx skills add rohitg00/ai-engineering-from-scratch`, choose host and scope, then start with the host's command.
3. Local code: clone the repo and run `python3 phases/00-setup-and-tooling/01-dev-environment/code/verify.py --route beginner`.
4. Use `scripts/project_test.py` to initialize and run a project's stages or full checks.

### Sources

Recent activity: [2026-12-08 · commit](https://github.com/rohitg00/ai-engineering-from-scratch/commit/37de61e822a7b7054554a94e099cd3bf65d6427b) (site data rebuild). Star snapshot 82505, evaluated at 2026-12-09T04:04:32Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/README.md)
- [Website](https://aiengineeringfromscratch.com)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/rohitg00/ai-engineering-from-scratch/commit/37de61e822a7b7054554a94e099cd3bf65d6427b) (2026-12-08T10:31:42Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:32.806714Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ai-engineering-from-scratch",
    "name": "AI Engineering from Scratch",
    "repository": "rohitg00/ai-engineering-from-scratch",
    "repo_node_id": "R_kgDORqqs2A",
    "category": "knowledge",
    "summary": {
      "zh-CN": "包含 542 节课与 20 个阶段的开源 AI 工程课程，提供在线阅读站、编码代理导师技能（npx skills add）、交互实验及带本地评分器的实战项目。",
      "en": "542-lesson open AI engineering curriculum across Python, TS, Rust, Julia, and Go with a web reader, coding-agent tutor skill (`npx skills add`), labs, and local graders."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:32.806714Z",
        "en": "2026-12-09T04:04:32.806714Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "AI 工程课程体系与编码代理导师技能，包含可运行实验和带评分器的项目。",
        "en": "An AI engineering curriculum with a coding-agent tutor skill, runnable labs, and graded projects."
      },
      "source_url": "https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/rohitg00/ai-engineering-from-scratch/commit/37de61e822a7b7054554a94e099cd3bf65d6427b",
        "occurred_at": "2026-12-08T10:31:42Z",
        "reviewed_at": "2026-12-09T04:04:32.806714Z",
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
        "url": "https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book",
        "agent-skill",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "staged-ai-engineering-curriculum",
        "coding-agent-interactive-tutoring",
        "locally-graded-capstone-projects",
        "mcp-and-agent-skill-labs"
      ],
      "inputs": [
        "source-code",
        "markdown"
      ],
      "outputs": [
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": "npx skills add rohitg00/ai-engineering-from-scratch",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "rohitg00/ai-engineering-from-scratch",
    "repo_node_id": "R_kgDORqqs2A",
    "stargazers_count": 82505,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:32.806714Z",
    "source_url": "https://api.github.com/repos/rohitg00/ai-engineering-from-scratch"
  }
}
```

</details>
