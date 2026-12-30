# Unity MCP

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 17194 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:52.215335Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:43.957959Z |

## 中文

Unity MCP（MCP for Unity）是通过 Model Context Protocol（MCP）连接 AI 助手与 Unity Editor 的开源桥接工具（MIT 许可），让 Claude、Codex、Cursor、VS Code、Windsurf、Cline、Gemini CLI 及本地大模型能够直接在 Unity 编辑器内操控场景、脚本与资源。

项目提供 50 个聚焦的 MCP 工具入口与配套 `unity-mcp-skill`，使智能体可以把自然语言指令转译为场景与 GameObject 创建、C# 脚本编辑与 Roslyn 校验、资源管理、自动化测试、性能分析及构建任务。

### 主要功能

- 50 个专用 MCP 工具入口：覆盖场景与 GameObject 操控、C# 脚本编辑、资源管理、测试运行、性能剖析与工程构建。
- 多客户端自动配置：通过 Unity 编辑器菜单 `Window → MCP for Unity → Configure All Detected Clients` 一键接入常见 MCP 客户端。
- 多实例与工具分组：支持多 Unity 实例路由（Multi-Instance Routing）、按领域划分工具组（VFX、动画、UI、测试等）、Roslyn 脚本静态校验及带鉴权的远程托管服务。
- 多种安装与容器化文件：支持 Unity Package Manager Git URL 或 `openupm add com.coplaydev.unity-mcp` 安装，仓库同时提供 `Server`、`mcp_source.py`、`docker-compose.yml` 与 `unity-mcp-skill`。

### 环境要求

- Unity Editor **2021.3 LTS 至 6.x**。
- Python **3.10+**（官方推荐通过 `uv` 管理运行环境）。
- 任意兼容 MCP 协议的客户端（如 Claude Desktop / Claude Code、Codex、Cursor、VS Code、Windsurf、Cline、Gemini CLI 等）。

### 使用限制

- 必须配合已安装并打开对应工程的 Unity Editor 运行；独立 MCP 服务端本身不替代 Unity 引擎运行时。
- 通过外部商用大模型驱动操作时，模型推理或订阅费用由所选客户端/模型服务商决定。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在 Unity Package Manager 中选择 Add package from git URL，填入 `https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main`（或指定版本标签如 `#v10.4.0`，也可执行 `openupm add com.coplaydev.unity-mcp`）。
2. 在 Unity 菜单栏打开 `Window → MCP for Unity → Configure All Detected Clients` 完成客户端桥接配置。
3. 在 MCP 客户端发送自然语言指令（例如在原点创建立方体并挂载 `Rigidbody`），并在 Unity 场景中检查执行结果。

### 收录与来源

AI 时代任务可用性已依据官方 README 与仓库结构核对。Star 为 2026-12-30T04:00:43.957959Z 的 GitHub API 快照（17194），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-30 · commit](https://github.com/CoplayDev/unity-mcp/commit/2194c9c5d799f7a971507366e30cf3b4b8eddba8)（Merge pull request #1597 from CoplayDev/docs/release-notes-52646684590，同期发布 [v10.4.1 release](https://github.com/CoplayDev/unity-mcp/releases/tag/v10.4.1)）。

本次为文档复核，未安装或运行上游项目。所引记录仅用于证明近三个日历月内的仓库活动，不代表实机验证。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/CoplayDev/unity-mcp/blob/2194c9c5d799f7a971507366e30cf3b4b8eddba8/README.md)
- [MCP 源码入口 / MCP source script](https://github.com/CoplayDev/unity-mcp/blob/2194c9c5d799f7a971507366e30cf3b4b8eddba8/mcp_source.py)
- [官方文档站点 / Documentation site](https://coplaydev.github.io/unity-mcp/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/CoplayDev/unity-mcp)

## English

Unity MCP (MCP for Unity) is an MIT-licensed Model Context Protocol (MCP) bridge connecting AI coding assistants and local LLMs—including Claude, Codex, Cursor, VS Code, Windsurf, Cline, and Gemini CLI—directly to the Unity Editor.

It exposes 50 focused MCP tool entrypoints alongside an accompanying `unity-mcp-skill`, enabling AI agents to translate natural-language instructions into scene and GameObject operations, C# script edits with Roslyn validation, asset management, automated test runs, profiling, and builds.

### Features

- 50 focused MCP tool entrypoints: create and manipulate scenes and GameObjects, edit C# scripts, manage Unity assets, run tests, profile performance, and trigger builds.
- One-step MCP client configuration: detects and configures installed MCP clients from `Window → MCP for Unity → Configure All Detected Clients` inside Unity.
- Advanced workflow support: includes multi-instance routing across concurrent Unity Editors, domain tool groups (VFX, animation, UI, testing), Roslyn script validation, and remote-hosted server authentication guides.
- Flexible package installation: installs via Unity Package Manager Git URL or `openupm add com.coplaydev.unity-mcp`, with `Server`, `mcp_source.py`, `docker-compose.yml`, and `unity-mcp-skill` in the repository.

### Requirements

- Unity Editor **2021.3 LTS through 6.x**.
- Python **3.10+** (managed via `uv` per upstream quickstart).
- Any MCP-compatible AI client (Claude Desktop & Code, Codex, Cursor, VS Code, Windsurf, Cline, Gemini CLI, or local LLM harnesses).

### Limitations

- Requires an active Unity Editor project environment; the MCP server bridges commands to Unity rather than replacing the Unity runtime.
- When paired with commercial LLM providers, API or subscription usage is billed separately by the chosen provider.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Add the package in Unity Package Manager via git URL `https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main` (or pin a release tag such as `#v10.4.0`, or run `openupm add com.coplaydev.unity-mcp`).
2. Open `Window → MCP for Unity → Configure All Detected Clients` in the Unity Editor.
3. Prompt your MCP client (for example, *"Create a cube at the origin and add a Rigidbody."*) and verify the updated scene in Unity.

### Review and sources

The documented AI-era task usability was reviewed against the official README and repository layout. The Star snapshot at 2026-12-30T04:00:43.957959Z is 17194, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-30 · commit](https://github.com/CoplayDev/unity-mcp/commit/2194c9c5d799f7a971507366e30cf3b4b8eddba8) (alongside [release v10.4.1](https://github.com/CoplayDev/unity-mcp/releases/tag/v10.4.1)).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/CoplayDev/unity-mcp/blob/2194c9c5d799f7a971507366e30cf3b4b8eddba8/README.md)
- [MCP 源码入口 / MCP source script](https://github.com/CoplayDev/unity-mcp/blob/2194c9c5d799f7a971507366e30cf3b4b8eddba8/mcp_source.py)
- [官方文档站点 / Documentation site](https://coplaydev.github.io/unity-mcp/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/CoplayDev/unity-mcp)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:52.215335Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unity-mcp",
    "name": "Unity MCP",
    "aliases": {
      "en": [
        "MCP for Unity"
      ],
      "zh-CN": [
        "MCP for Unity"
      ]
    },
    "repository": "CoplayDev/unity-mcp",
    "repo_node_id": "R_kgDOOKh0xg",
    "category": "development",
    "summary": {
      "zh-CN": "连接 AI 编码助手与 Unity Editor 的 MCP 服务端与编辑器插件，提供 50 个工具入口操控 3D 场景与 GameObject、编辑并 Roslyn 校验 C# 脚本、管理资源及运行测试构建。",
      "en": "Model Context Protocol server and Unity Editor package exposing 50 MCP tool entrypoints for AI agents to manipulate Unity scenes and GameObjects, edit C# scripts with Roslyn validation, manage assets, and automate tests and builds."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:52.215335Z",
        "en": "2026-12-30T04:00:52.215335Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 MCP 协议将 Claude、Codex、Cursor、VS Code 等智能体接入 Unity Editor，执行场景搭建、C# 脚本编辑、资源管理与自动化测试构建。",
        "en": "Bridges MCP-compatible AI assistants such as Claude, Codex, Cursor, and VS Code with the Unity Editor to automate scene assembly, C# script editing, asset management, testing, and builds."
      },
      "source_url": "https://github.com/CoplayDev/unity-mcp/blob/2194c9c5d799f7a971507366e30cf3b4b8eddba8/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/CoplayDev/unity-mcp/commit/2194c9c5d799f7a971507366e30cf3b4b8eddba8",
        "occurred_at": "2026-12-30T00:33:10Z",
        "reviewed_at": "2026-12-30T04:00:52.215335Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并 PR #1597 更新发布说明文档，证明近三个日历月复核窗口内有仓库维护活动；不代表实机运行验证。",
          "en": "Merge commit #1597 updating release notes establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/CoplayDev/unity-mcp/blob/2194c9c5d799f7a971507366e30cf3b4b8eddba8/README.md"
      },
      {
        "title": "MCP 源码入口 / MCP source script",
        "url": "https://github.com/CoplayDev/unity-mcp/blob/2194c9c5d799f7a971507366e30cf3b4b8eddba8/mcp_source.py"
      },
      {
        "title": "官方文档站点 / Documentation site",
        "url": "https://coplaydev.github.io/unity-mcp/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/CoplayDev/unity-mcp"
      }
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "mcp-server",
        "ide-plugin",
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "unity-editor-mcp-bridge",
        "scene-and-gameobject-manipulation",
        "csharp-script-editing-and-roslyn-validation",
        "unity-asset-and-test-automation",
        "multi-instance-unity-routing"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "3d-mesh-scene",
        "json-yaml"
      ],
      "outputs": [
        "3d-mesh-scene",
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "windows",
        "linux",
        "docker"
      ],
      "callable_entrypoint": "openupm add com.coplaydev.unity-mcp",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "CoplayDev/unity-mcp",
    "repo_node_id": "R_kgDOOKh0xg",
    "stargazers_count": 17194,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:43.957959Z",
    "source_url": "https://api.github.com/repos/CoplayDev/unity-mcp"
  }
}
```

</details>
