# React Doctor

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[millionco/react-doctor](https://github.com/millionco/react-doctor)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 15382 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:03.572734Z |

## 中文

从 CLI 或智能体技能扫描 React 源码和变更，报告状态管理、副作用、性能与无障碍问题。可在 CI 中识别拉取请求引入的新问题。

静态检查会列出待处理问题，便于在提交前确定修复范围。若要调查实际交互中的性能问题，可连接本地运行的应用录制 Chrome DevTools 轨迹。

### 开始使用

在 React 项目根目录运行 `npx react-doctor@latest`。用 `npx react-doctor@latest install` 安装智能体技能。需要检查运行时性能时，启动应用并将 `npx react-doctor@latest scan http://localhost:3000` 中的地址换成实际地址。

[使用说明](https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/README.md) · [固定版本的 packages/react-doctor/README.md](https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/packages/react-doctor/README.md) · [构建清单](https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/package.json)

### 环境与限制

核对版本的包清单要求 Node.js `^20.19.0 || >=22.13.0`。CLI 默认收集崩溃报告和匿名用量，可用 `--no-telemetry` 关闭。静态诊断不能替代实际交互测试。

### 收录依据

编码智能体可在改动 React 组件后重跑确定性检查，对照问题清单复核修复。

[GitHub 快照来源](https://api.github.com/repos/millionco/react-doctor)记录了 15,382 星，达到 1,000 星门槛。[2026-12-11 提交](https://github.com/millionco/react-doctor/commit/6477745de287cea9bae6aecf6d8847d280ba5ee3)补充安全策略文档。

本次为文档复核，未安装或运行上游项目。

## English

Scan React source and changes with a CLI or agent skill to report state, effect, performance and accessibility issues. CI checks identify findings introduced by a pull request.

Use static findings to scope fixes before a commit. To investigate performance during interaction, record a Chrome DevTools trace against a running local app.

### Getting started

Run `npx react-doctor@latest` at the React project root. Use `npx react-doctor@latest install` for the agent skill. For runtime profiling, start the app and substitute its address in `npx react-doctor@latest scan http://localhost:3000`.

[README](https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/README.md) · [Pinned packages/react-doctor/README.md](https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/packages/react-doctor/README.md) · [Build manifest](https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/package.json)

### Requirements and limits

The reviewed package requires Node.js `^20.19.0 || >=22.13.0`. The CLI collects crash reports and anonymous usage by default. Use `--no-telemetry` to opt out. Check interactive behavior separately from static results.

### Review and sources

A coding agent can rerun deterministic checks after React edits and compare diagnostics to verify fixes.

The [GitHub snapshot](https://api.github.com/repos/millionco/react-doctor) recorded 15,382 stars, meeting the 1,000-star threshold. [Commit on 2026-12-11](https://github.com/millionco/react-doctor/commit/6477745de287cea9bae6aecf6d8847d280ba5ee3) — Added security policy documentation.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:03.572734Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "react-doctor",
    "name": "React Doctor",
    "repository": "millionco/react-doctor",
    "repo_node_id": "R_kgDORPXRzw",
    "category": "development",
    "summary": {
      "zh-CN": "从 CLI 或智能体技能扫描 React 源码和变更，报告状态管理、副作用、性能与无障碍问题。可在 CI 中识别拉取请求引入的新问题。",
      "en": "Scan React source and changes with a CLI or agent skill to report state, effect, performance and accessibility issues. CI checks identify findings introduced by a pull request."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:03.572734Z",
        "en": "2026-12-30T04:02:03.572734Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编码智能体可在改动 React 组件后重跑确定性检查，对照问题清单复核修复。",
        "en": "A coding agent can rerun deterministic checks after React edits and compare diagnostics to verify fixes."
      },
      "source_url": "https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/packages/react-doctor/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-11T21:36:43Z",
        "url": "https://github.com/millionco/react-doctor/commit/6477745de287cea9bae6aecf6d8847d280ba5ee3",
        "reviewed_at": "2026-12-30T04:02:03.572734Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "补充安全策略文档。",
          "en": "Added security policy documentation."
        }
      }
    ],
    "sources": [
      {
        "title": "packages/react-doctor/README.md",
        "url": "https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/packages/react-doctor/README.md"
      },
      {
        "title": "README.md",
        "url": "https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/package.json"
      },
      {
        "title": "packages/react-doctor/package.json",
        "url": "https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/packages/react-doctor/package.json"
      },
      {
        "title": "skills/react-doctor/SKILL.md",
        "url": "https://github.com/millionco/react-doctor/blob/6477745de287cea9bae6aecf6d8847d280ba5ee3/skills/react-doctor/SKILL.md"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/millionco/react-doctor"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "x_opensource"
      ],
      "x_sources": [
        "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "react-code-analysis",
        "accessibility-diagnostics",
        "performance-tracing",
        "pull-request-regression-detection"
      ],
      "inputs": [
        "source-code",
        "git-diff",
        "url-webpage"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx react-doctor@latest",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "millionco/react-doctor",
    "repo_node_id": "R_kgDORPXRzw",
    "stargazers_count": 15382,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:31.798481Z",
    "source_url": "https://api.github.com/repos/millionco/react-doctor"
  }
}
```

</details>
