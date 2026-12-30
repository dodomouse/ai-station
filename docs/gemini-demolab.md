# Gemini DemoLab

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-gemini/demolab](https://github.com/google-gemini/demolab)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7458 |
| 评估时间 / Evaluated at | 2026-12-12T16:00:45.522525Z |

## 中文

Gemini DemoLab 是 Gemini 团队维护的 AI 编码智能体 Skill 库。官方 README 将 Skills 描述为一种轻量、开放的技术：在任务需要时把可复用的工艺、设计方向和工作流交给编码智能体，而不必塞进每一条提示词。

它帮助 AI 完成具体任务——深度研究、前端与 Web App 设计、构建滚动驱动的 2.5D 视差叙事网站。仓库当前收录三个 Skill。

### 主要功能

- `deep-research`：面向复杂主题的多智能体深度研究。并行启动子 Agent，独立检索并验证一手来源，产出带引用的报告。
- `gemini-frontend-design`：按需求设计并构建网站与 Web App，覆盖首屏形式、布局、配色、字体、定制图像、文案与动效。
- `nano-banana-parallax`：利用 Gemini Nano Banana 3 的原生图像透明度、Node.js + sharp 的 RGBA 管线与 Playwright 像素对比度 QA，构建滚动驱动的 4K 多平面 2.5D 视差叙事网站。

README 给出的性能口径：deep-research 在数百次 Gemini 4 盲评中被评审超过 90% 的情况下更受偏好；gemini-frontend-design 相对无 Skill 为 67%、相对第三方前端设计 Skill 为 75%。这些数字属易变的宣传口径，仅供参考。

### 环境要求

- Skills 面向 AI 编码助手安装。README 列出多种安装入口：Vercel skills CLI（`npx skills add google-gemini/demolab --skill nano-banana-parallax`）、Context7 skills CLI、Antigravity（`agy plugin install https://github.com/google-gemini/demolab`）、Claude Code（`/plugin marketplace add google-gemini/demolab`、`/plugin install demolab@demolab`）、Cursor（`/add-plugin google-gemini/demolab`）、OpenAI Codex（`codex plugin marketplace add https://github.com/google-gemini/demolab`、`codex plugin add demolab@demolab`）。
- nano-banana-parallax 依赖 Node.js、sharp 与 Playwright 浏览器。据原文引用的 SKILL.md，生成素材时通过环境变量 `GEMINI_API_KEY` 或 `GOOGLE_API_KEY` 读取密钥，默认模型为 `gemini-nano-banana-3`。

### 使用限制

- README 免责声明：这不是谷歌官方支持的产品，也不在谷歌开源软件漏洞奖励计划范围内。
- nano-banana-parallax 默认走摄影驱动的叙事路线；需要结账流程之类的页面时，需让 Agent 另行补齐。
- 生成 4K 素材与多轮一致性修改会调用 Gemini API，按量计费（据原文）。
- README 中的评测百分比为易变宣传口径，不能视为稳定能力承诺。

### 开始使用

1. 按 README 的安装章节，用所选 AI 编码助手对应的命令安装单个 Skill；例如 Vercel skills CLI：`npx skills add google-gemini/demolab --skill nano-banana-parallax`。
2. 使用 nano-banana-parallax 前，将 Gemini API 密钥写入环境变量 `GEMINI_API_KEY` 或 `GOOGLE_API_KEY`（据原文引用的 SKILL.md）。
3. 向 Agent 给出一句需求，由 Skill 先规划场景与图层，再逐层生成素材并完成验收。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-12T16:00:45Z 的快照（7458），满足总量 ≥1,000 条件，无需另行核对净增。

近期活动：[2026-12-08 · commit](https://github.com/google-gemini/demolab/commit/482f4ef68d6faf4daca4443aca7a63d073f8f21d)：合并 PR #5，加入 nano-banana-parallax。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件。

- [Official README](https://github.com/google-gemini/demolab/blob/main/README.md)
- [nano-banana-parallax SKILL.md](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md)

## English

Gemini DemoLab is a library of AI coding-agent skills maintained by the Gemini team. The official README describes Skills as a lightweight, open technique for giving a coding agent reusable craft, design direction, and workflow guidance exactly when a task needs them — without bloating every prompt.

It helps AI complete concrete tasks: deep research, frontend and web-app design, and building scroll-driven 2.5D parallax storytelling websites. The repository currently ships three skills.

### Features

- `deep-research`: deep, multi-agent research on complex topics; spawns parallel subagents that independently search, verify primary sources, and synthesize cited reports.
- `gemini-frontend-design`: designs and builds polished websites and web apps, covering opening screen format, layout, color, typography, custom imagery, copy, and motion.
- `nano-banana-parallax`: builds scroll-driven 4K multi-plane 2.5D parallax storytelling sites using Gemini Nano Banana 3's native image transparency, a Node.js + sharp RGBA pipeline, and Playwright pixel-contrast QA.

The README reports that deep-research was preferred in over 90% of hundreds of blind evaluations with Gemini 4 models, and that users preferred gemini-frontend-design outputs 67% of the time versus no skill and 75% versus popular third-party frontend design skills. These figures are changing promotional claims and are reference only.

### Requirements

- Skills are installed for AI coding assistants. The README lists several entry points: Vercel skills CLI (`npx skills add google-gemini/demolab --skill nano-banana-parallax`), Context7 skills CLI, Antigravity (`agy plugin install https://github.com/google-gemini/demolab`), Claude Code (`/plugin marketplace add google-gemini/demolab`, `/plugin install demolab@demolab`), Cursor (`/add-plugin google-gemini/demolab`), and OpenAI Codex (`codex plugin marketplace add https://github.com/google-gemini/demolab`, `codex plugin add demolab@demolab`).
- nano-banana-parallax depends on Node.js, sharp, and Playwright. According to the SKILL.md quoted in the source article, generation reads the API key from `GEMINI_API_KEY` or `GOOGLE_API_KEY`, with `gemini-nano-banana-3` as the default model.

### Limitations

- README disclaimer: this is not an officially supported Google product and is not eligible for the Google Open Source Software Vulnerability Rewards Program.
- nano-banana-parallax focuses on photography-driven storytelling by default; pages such as checkout flows must be built out by the agent.
- Generating 4K assets and iterative consistency edits call the Gemini API and are billed by usage (per the source article).
- The README's evaluation percentages are changing promotional claims, not stable capability guarantees.

### Getting started

1. Follow the README installation section and install an individual skill with your assistant's command; for example, with Vercel skills CLI: `npx skills add google-gemini/demolab --skill nano-banana-parallax`.
2. Before using nano-banana-parallax, put a Gemini API key into `GEMINI_API_KEY` or `GOOGLE_API_KEY` (per the SKILL.md quoted in the source article).
3. Give the agent a one-sentence brief; the skill plans scenes and layers first, then generates assets layer by layer and runs QA.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-12T16:00:45Z is 7458, meeting the total-Star threshold of 1,000; no growth check is required.

Recent activity: [2026-12-08 · commit](https://github.com/google-gemini/demolab/commit/482f4ef68d6faf4daca4443aca7a63d073f8f21d), merging PR #5 to add nano-banana-parallax.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/google-gemini/demolab/blob/main/README.md)
- [nano-banana-parallax SKILL.md](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/google-gemini/demolab/commit/482f4ef68d6faf4daca4443aca7a63d073f8f21d) (2026-12-08T16:46:51Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489975&idx=1&sn=981cd6a8758dcc52ea28f525e174fede&chksm=e8be056bdfc98c7dde23ae4d5a00bf6bb9a0efebc9d2a1e57dbd20680e34996f97732016f0b5)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-12T16:00:45.522525Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gemini-demolab",
    "name": "Gemini DemoLab",
    "repository": "google-gemini/demolab",
    "repo_node_id": "R_kgDOVQvlIg",
    "category": "development",
    "summary": {
      "zh-CN": "Gemini 团队开源的编码智能体技能库，包含多子代理深度研究、前端界面设计以及带 Playwright 对比度校验的 4K 2.5D 视差网站构建流程。",
      "en": "Gemini team skill pack for coding agents offering cited multi-agent deep research, frontend web app design, and 4K 2.5D parallax site generation with Playwright QA."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-12T16:00:45.522525Z",
        "en": "2026-12-12T16:00:45.522525Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Gemini 团队开源的 AI 编码智能体 Skill 库，提供深度研究、前端设计与 2.5D 视差网站构建等可复用工作流。",
        "en": "A library of reusable skills from the Gemini team that gives coding agents workflows for deep research, frontend design, and 2.5D parallax website building."
      },
      "source_url": "https://github.com/google-gemini/demolab/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-gemini/demolab/commit/482f4ef68d6faf4daca4443aca7a63d073f8f21d",
        "occurred_at": "2026-12-08T16:46:51Z",
        "reviewed_at": "2026-12-12T16:00:45.522525Z",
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
        "url": "https://github.com/google-gemini/demolab/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247489975&idx=1&sn=981cd6a8758dcc52ea28f525e174fede&chksm=e8be056bdfc98c7dde23ae4d5a00bf6bb9a0efebc9d2a1e57dbd20680e34996f97732016f0b5"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "ide-plugin"
      ],
      "capabilities": [
        "multi-agent-deep-research",
        "frontend-web-app-design",
        "2-5d-parallax-website-generation",
        "rgba-layer-asset-pipeline",
        "playwright-contrast-qa"
      ],
      "inputs": [
        "natural-language-prompt",
        "url-webpage",
        "image"
      ],
      "outputs": [
        "markdown",
        "html-css",
        "source-code",
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx skills add google-gemini/demolab --skill nano-banana-parallax",
      "constraints": [
        "requires-api-key",
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "google-gemini/demolab",
    "repo_node_id": "R_kgDOVQvlIg",
    "stargazers_count": 7458,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-12T16:00:45.522525Z",
    "source_url": "https://api.github.com/repos/google-gemini/demolab"
  }
}
```

</details>
