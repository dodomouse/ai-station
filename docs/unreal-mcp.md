# EngineWire (Unreal MCP)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ChiR24/Unreal_mcp](https://github.com/ChiR24/Unreal_mcp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1192 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:52.215283Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:43.957959Z |

## 中文

EngineWire 通过 MCP 服务器和 Unreal Editor 插件把自然语言请求转成关卡操作，支持查询 Actor、布置灯光、编辑蓝图与材质并截取视口画面。

### 主要功能

智能体可以先查询当前关卡已有的 Actor，按指定坐标放置点光源，再请求截图核对照明。开发版还展示了按坡度和间距规则生成植被的 `compile_biome`。

### 环境要求

Windows、macOS 或 Linux 上需在项目中启用 EngineWire 插件并重启编辑器。HTTP 客户端可直连插件。只支持 stdio 的客户端可用 Node.js 20.19+ 运行 `npx -y unreal-engine-mcp-server`，将 `UE_PROJECT_PATH` 指向项目目录。

### 使用限制

此快照对应开发分支，文档列出的稳定版 0.6.0 支持 UE 5.0–5.8。UE 5.9 属于开发版范围。编辑器关闭时代理返回 `NOT_CONNECTED`，项目令牌应保密。

### 开始使用

确认状态栏显示 `MCP :3000 (0)` 后，把客户端地址设为 `http://127.0.0.1:3000/mcp`，将 `Saved/MCP/capability-token` 中的值填入 `X-MCP-Capability-Token` 请求头。连接数增加后，先要求列出当前关卡的 Actor，再要求在原点上方 300 个单位处放置点光源并截图。

### 收录与来源

[2026-12-29 · Commit 88e9bb0](https://github.com/ChiR24/Unreal_mcp/commit/88e9bb060e90771f3f970cba316b850e2108df79) · 修正图校验逻辑，拒绝不同写法下没有去向的 Path。 GitHub 在 2026-12-30T04:00:43.957959Z 记录了 1192 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/README.md) · [src/cli.ts](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/src/cli.ts) · [package.json](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/package.json) · [src/proxy/endpoint.ts](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/src/proxy/endpoint.ts) · [GitHub API](https://api.github.com/repos/ChiR24/Unreal_mcp) · [X 发现渠道 / Discovery on X](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## English

EngineWire connects MCP clients to a running Unreal Editor through a plugin. Use natural language to inspect level actors, place lights, edit Blueprints and materials, and capture viewport screenshots.

### Features

An agent can inspect existing actors, place a point light at a specified position and request a screenshot to review lighting. The development README also shows `compile_biome` placing vegetation by slope and spacing rules.

### Requirements

Enable the EngineWire plugin in the project and restart the editor on Windows, macOS or Linux. HTTP clients can connect directly. For stdio clients, use Node.js 20.19+ with `npx -y unreal-engine-mcp-server` and set `UE_PROJECT_PATH` to the project directory.

### Limitations

The snapshot follows the development branch, which lists UE 5.9 support. The documented stable release 0.6.0 covers UE 5.0–5.8. The proxy returns `NOT_CONNECTED` when the editor is closed. Keep the project token private.

### Getting started

When the status bar reads `MCP :3000 (0)`, point the client at `http://127.0.0.1:3000/mcp` and set the `X-MCP-Capability-Token` header to the value in `Saved/MCP/capability-token`. Once the connection count rises, ask for a list of level actors, a point light 300 units above the origin and a viewport screenshot.

### Review and sources

[2026-12-29 · Commit 88e9bb0](https://github.com/ChiR24/Unreal_mcp/commit/88e9bb060e90771f3f970cba316b850e2108df79) · Updated graph validation to reject paths with no destination across different representations. GitHub recorded 1192 stars at 2026-12-30T04:00:43.957959Z, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X link records how the project was found.

[README.md](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/README.md) · [src/cli.ts](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/src/cli.ts) · [package.json](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/package.json) · [src/proxy/endpoint.ts](https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/src/proxy/endpoint.ts) · [GitHub API](https://api.github.com/repos/ChiR24/Unreal_mcp) · [X 发现渠道 / Discovery on X](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:52.215283Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unreal-mcp",
    "name": "EngineWire (Unreal MCP)",
    "repository": "ChiR24/Unreal_mcp",
    "repo_node_id": "R_kgDOPrQY7Q",
    "category": "development",
    "summary": {
      "zh-CN": "EngineWire 通过 MCP 服务器和 Unreal Editor 插件把自然语言请求转成关卡操作，支持查询 Actor、布置灯光、编辑蓝图与材质并截取视口画面。",
      "en": "EngineWire connects MCP clients to a running Unreal Editor through a plugin. Use natural language to inspect level actors, place lights, edit Blueprints and materials, and capture viewport screenshots."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:52.215283Z",
        "en": "2026-12-30T04:00:52.215283Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可以先查询当前关卡已有的 Actor，按指定坐标放置点光源，再请求截图核对照明。开发版还展示了按坡度和间距规则生成植被的 `compile_biome`。",
        "en": "An agent can inspect existing actors, place a point light at a specified position and request a screenshot to review lighting. The development README also shows `compile_biome` placing vegetation by slope and spacing rules."
      },
      "source_url": "https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ChiR24/Unreal_mcp/commit/88e9bb060e90771f3f970cba316b850e2108df79",
        "occurred_at": "2026-12-29T07:10:53Z",
        "reviewed_at": "2026-12-30T04:00:52.215283Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修正图校验逻辑，拒绝不同写法下没有去向的 Path。",
          "en": "Updated graph validation to reject paths with no destination across different representations."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/README.md"
      },
      {
        "title": "src/cli.ts",
        "url": "https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/src/cli.ts"
      },
      {
        "title": "package.json",
        "url": "https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/package.json"
      },
      {
        "title": "src/proxy/endpoint.ts",
        "url": "https://github.com/ChiR24/Unreal_mcp/blob/88e9bb060e90771f3f970cba316b850e2108df79/src/proxy/endpoint.ts"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/ChiR24/Unreal_mcp"
      },
      {
        "title": "X 发现渠道 / Discovery on X",
        "url": "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "mcp-server",
        "cli"
      ],
      "capabilities": [
        "unreal-editor-automation",
        "level-actor-inspection",
        "blueprint-editing",
        "viewport-screenshot",
        "terrain-generation"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml",
        "3d-mesh-scene"
      ],
      "outputs": [
        "3d-mesh-scene",
        "image",
        "text"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux"
      ],
      "callable_entrypoint": "http://127.0.0.1:3000/mcp",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "ChiR24/Unreal_mcp",
    "repo_node_id": "R_kgDOPrQY7Q",
    "stargazers_count": 1192,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:43.957959Z",
    "source_url": "https://api.github.com/repos/ChiR24/Unreal_mcp"
  }
}
```

</details>
