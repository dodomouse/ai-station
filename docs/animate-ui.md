# Animate UI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[imskyleen/animate-ui](https://github.com/imskyleen/animate-ui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5678 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198498Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

Animate UI 是基于 Motion 构建的开源动画化无头 UI 原语与组件分发库，为 Radix UI、Base UI 与 React Aria 提供即插即用（Drop-in）的动画原语替换，同时在仓库中包含 `@animate-ui/react`、`@animate-ui/vue`、`@animate-ui/cli` 以及面向编码智能体的 `skills/animate-ui/SKILL.md`。

开发者与 AI 编码智能体可以在保留现有 `shadcn/ui` 组件结构的前提下，通过一行 CLI 命令 `npx @animate-ui/cli@latest animate all` 批量为已安装组件注入动画，或直接将底层原语导入路径替换为 `@animate-ui/react/primitives/radix-ui`。

### 主要功能

- **无损替换的无头动画原语**：提供针对 Radix UI、Base UI 和 React Aria 的 Motion 动画封装，仅替换 `import` 路径即可在不重写 `shadcn/ui` 业务代码的情况下获得交互动效。
- **一键式 CLI 迁移与组件安装**：提供 `@animate-ui/cli`（如 `npx @animate-ui/cli@latest animate all`），支持自动升级现有 `shadcn/ui` 组件与安装动画图标/组件。
- **多包架构与智能体技能**：Monorepo 同时维护 `@animate-ui/react`、`@animate-ui/vue` 与 `@animate-ui/cli`，并内置 `skills/animate-ui/SKILL.md` 及 `.claude-plugin` 配置，方便编码智能体自动调用。

### 环境要求

- 使用 `@animate-ui/cli` 或安装组件包需 Node.js 环境（仓库构建引擎声明 `node >= 22.12`）及兼容的 React 或 Vue 前端工程（配合 TypeScript、Tailwind CSS 与 Motion）。
- 本地开发上游 Monorepo 需 `pnpm`（`pnpm@10.34.6`）。

### 使用限制

- 上游 README 明确采用 `MIT license with the Commons Clause`（`LICENSE.md`）：允许在商业或非商业应用、网站和产品中自由使用，但禁止单独出售或重新分发组件本身。
- 自动批量动画化依赖项目采用受支持的 `shadcn/ui` 或 Radix UI / Base UI / React Aria 原语结构。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在已有 `shadcn/ui` 工程根目录运行 `npx @animate-ui/cli@latest animate all`，一键将已安装组件切换为动画版本。
2. 或按需手动替换原语导入，例如将 `import { Accordion as AccordionPrimitive } from 'radix-ui'` 替换为 `import { Accordion as AccordionPrimitive } from '@animate-ui/react/primitives/radix-ui'`。
3. 查阅 [animate-ui.com/docs](https://animate-ui.com/docs) 或仓库内的 [`skills/animate-ui/SKILL.md`](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/skills/animate-ui/SKILL.md) 了解更多原语、动态图标与智能体集成方式。

### 收录与来源

AI 任务用途已依据官方文档、CLI 说明与仓库内智能体技能文件核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（5678），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-21 · commit](https://github.com/imskyleen/animate-ui/commit/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb)（`chore(release): bump React to 2.5.2 and Vue to 2.4.7`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/README.md)
- [智能体技能 / Agent Skill (`skills/animate-ui/SKILL.md`)](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/skills/animate-ui/SKILL.md)
- [CLI 入口 / CLI entry (`packages/cli/src/index.ts`)](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/packages/cli/src/index.ts)
- [官方文档 / Documentation](https://animate-ui.com/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/imskyleen/animate-ui)

## English

Animate UI is an open-source animated component and primitive distribution built with Motion, TypeScript, and Tailwind CSS, providing drop-in animated primitives for Radix UI, Base UI, and React Aria alongside `@animate-ui/react`, `@animate-ui/vue`, `@animate-ui/cli`, and an in-repo Agent Skill (`skills/animate-ui/SKILL.md`).

Developers and AI coding agents can animate existing `shadcn/ui` components in one command via `npx @animate-ui/cli@latest animate all` or swap primitive imports directly (for example to `@animate-ui/react/primitives/radix-ui`) without discarding existing component markup.

### Features

- **Drop-in animated UI primitives**: Wraps Radix UI, Base UI, and React Aria primitives with Motion animations so `shadcn/ui` components gain fluid motion by swapping imports.
- **Automated CLI codemod and installer**: Ships `@animate-ui/cli` (`npx @animate-ui/cli@latest animate all`) to upgrade installed `shadcn/ui` components automatically.
- **React, Vue, and coding-agent support**: Publishes `@animate-ui/react` and `@animate-ui/vue` packages and includes `skills/animate-ui/SKILL.md` plus `.claude-plugin` metadata in the repository.

### Requirements

- Node.js (upstream monorepo specifies `node >= 22.12`) and a React or Vue project configured with Motion and Tailwind CSS / `shadcn/ui` primitives as applicable.
- Developing the upstream monorepo from source uses `pnpm` (`pnpm@10.34.6`).

### Limitations

- Licensed under `MIT + Commons Clause` (`LICENSE.md`): free to use in commercial and non-commercial applications, websites, and products, but reselling or redistributing the components themselves as a standalone product is prohibited.
- One-command CLI migration targets projects structured around supported `shadcn/ui` and Radix UI / Base UI / React Aria primitives.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Run `npx @animate-ui/cli@latest animate all` inside a project with `shadcn/ui` components to animate installed primitives automatically.
2. Alternatively, replace a primitive import manually, such as changing `import { Accordion as AccordionPrimitive } from 'radix-ui'` to `import { Accordion as AccordionPrimitive } from '@animate-ui/react/primitives/radix-ui'`.
3. Browse [animate-ui.com/docs](https://animate-ui.com/docs) or inspect [`skills/animate-ui/SKILL.md`](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/skills/animate-ui/SKILL.md) for full component and coding-agent usage details.

### Review and sources

The documented AI task use was reviewed against the official README, `package.json`, and `skills/animate-ui/SKILL.md`. The Star snapshot at 2026-12-30T04:00:05.029816Z records 5678 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-21 · commit](https://github.com/imskyleen/animate-ui/commit/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb) (`chore(release): bump React to 2.5.2 and Vue to 2.4.7`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/README.md)
- [智能体技能 / Agent Skill (`skills/animate-ui/SKILL.md`)](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/skills/animate-ui/SKILL.md)
- [CLI 入口 / CLI entry (`packages/cli/src/index.ts`)](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/packages/cli/src/index.ts)
- [官方文档 / Documentation](https://animate-ui.com/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/imskyleen/animate-ui)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198498Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "animate-ui",
    "name": "Animate UI",
    "repository": "imskyleen/animate-ui",
    "repo_node_id": "R_kgDOOO68ow",
    "category": "development",
    "summary": {
      "zh-CN": "基于 Motion 的开源动画 UI 原语与组件库，支持 Radix UI、Base UI、React Aria 与 Vue，可通过 CLI 一键动画化 shadcn/ui 组件并提供智能体技能。",
      "en": "Motion-powered animated UI primitives and components for Radix UI, Base UI, React Aria, and Vue with a one-command CLI (`npx @animate-ui/cli@latest animate all`) for shadcn/ui and an Agent Skill."
    },
    "alternatives": [
      "magicui",
      "react-bits"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198498Z",
        "en": "2026-12-30T04:00:11.198498Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 @animate-ui/cli 命令行一键升级、无损原语导入替换以及仓库内置 skills/animate-ui/SKILL.md，便于 AI 编码智能体为 shadcn/ui 与 React/Vue 应用添加平滑交互动画。",
        "en": "Provides `@animate-ui/cli`, drop-in animated UI primitive imports, and an in-repo `skills/animate-ui/SKILL.md` skill enabling AI coding agents to add fluid animations to shadcn/ui, React, and Vue apps."
      },
      "source_url": "https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/imskyleen/animate-ui/commit/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb",
        "occurred_at": "2026-12-21T11:41:25Z",
        "reviewed_at": "2026-12-30T04:00:11.198498Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的版本发布提交（bump React to 2.5.2 and Vue to 2.4.7），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub release commit (bump React to 2.5.2 and Vue to 2.4.7) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/README.md"
      },
      {
        "title": "智能体技能 / Agent Skill (skills/animate-ui/SKILL.md)",
        "url": "https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/skills/animate-ui/SKILL.md"
      },
      {
        "title": "CLI 入口 / CLI entry (packages/cli/src/index.ts)",
        "url": "https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/packages/cli/src/index.ts"
      },
      {
        "title": "官方文档 / Documentation",
        "url": "https://animate-ui.com/docs"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/imskyleen/animate-ui"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli",
        "js-ts-sdk",
        "agent-skill"
      ],
      "capabilities": [
        "animated-drop-in-ui-primitives",
        "radix-base-ui-react-aria-wrappers",
        "shadcn-component-cli-animation",
        "coding-agent-ui-skill"
      ],
      "inputs": [
        "source-code",
        "html-css"
      ],
      "outputs": [
        "source-code",
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "npx @animate-ui/cli@latest animate all",
      "constraints": [
        "requires-browser-runtime",
        "source-available-components",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "imskyleen/animate-ui",
    "repo_node_id": "R_kgDOOO68ow",
    "stargazers_count": 5678,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/imskyleen/animate-ui"
  }
}
```

</details>
