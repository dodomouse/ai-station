# Genex Desktop

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[genex-games/genex-desktop](https://github.com/genex-games/genex-desktop)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1030 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:10.358683Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:03.692480Z |

## 中文

Genex 是游戏开发桌面应用，智能体可根据玩法描述在 Unreal Engine、Unity、Godot、Roblox Studio 或 Three.js 中构建并试玩原型，输出可运行的游戏和网页或桌面发行包。

### 主要功能

可以让不同模型分别负责开发和复核。智能体能按需加入多人服务器，也能调用素材工具制作模型、贴图或音效。Godot 项目中，素材文件存入 `godot/assets/`，引擎通过 `res://assets/` 引用。

### 环境要求

README 提供 Apple Silicon Mac、Linux x64 和 Windows x64 安装包。可连接 Claude Code 或 Codex 账号，也可接入 Ollama、LM Studio 或 llama.cpp。上游源码开发流程要求 Apple Silicon Mac、Git 和 Node.js 24。

### 使用限制

Windows 版仍为未签名预览包。可选的 Genex Tools 素材服务使用账户额度。下列托管 MCP 地址用于请求素材，完整游戏的构建与试玩通过桌面应用进行。

### 开始使用

打开应用并连接模型，输入“用 Godot 做一个收集十颗星就过关的小游戏，试玩并检查计数”。在聊天旁试玩，检查第十颗星是否触发过关。若只需为现有工程生成星形模型，可让外部 MCP 客户端连接 `https://mcp.genex.games/mcp`，请求该素材并检查返回的模型。

### 收录与来源

[2026-12-29 · Commit 75a87b3](https://github.com/genex-games/genex-desktop/commit/75a87b3f9922ab463b518784194664d36ce95451) · 修改 README 标题，说明应用用于制作和游玩游戏。 GitHub 在 2026-12-30T04:01:03.692480Z 记录了 1030 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/README.md) · [src/plugins/genex/skills/genex/SKILL.md](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/src/plugins/genex/skills/genex/SKILL.md) · [src/game-template/src/main.js](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/src/game-template/src/main.js) · [package.json](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/package.json) · [README.zh-Hans.md](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/README.zh-Hans.md) · [GitHub API](https://api.github.com/repos/genex-games/genex-desktop) · [X 发现渠道 / Discovery on X](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## English

Genex is a desktop app where agents turn gameplay descriptions into playable prototypes in Unreal Engine, Unity, Godot, Roblox Studio or Three.js, play-test them and prepare web or desktop builds.

### Features

Developers can assign different models to implementation and review. Agents can add a multiplayer server or request models, textures and sound effects. In Godot projects, generated files go into `godot/assets/` and load through `res://assets/`.

### Requirements

The README offers builds for Apple Silicon Macs, Linux x64 and Windows x64. Connect Claude Code or Codex with an existing plan, or use Ollama, LM Studio or llama.cpp locally. The documented source development setup requires an Apple Silicon Mac, Git and Node.js 24.

### Limitations

The Windows preview is unsigned. Optional Genex Tools asset generation uses account credits. The hosted MCP endpoint below handles asset requests. Use the desktop app to build and play-test complete games.

### Getting started

Connect a model in the app and ask it to build and play-test a Godot game where collecting ten stars completes the level. Play beside the chat and check that the tenth star triggers completion. For a star model alone, connect an external MCP client to `https://mcp.genex.games/mcp` and inspect the requested asset.

### Review and sources

[2026-12-29 · Commit 75a87b3](https://github.com/genex-games/genex-desktop/commit/75a87b3f9922ab463b518784194664d36ce95451) · Updated the README headline to describe building and playing games. GitHub recorded 1030 stars at 2026-12-30T04:01:03.692480Z, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X link records how the project was found.

[README.md](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/README.md) · [src/plugins/genex/skills/genex/SKILL.md](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/src/plugins/genex/skills/genex/SKILL.md) · [src/game-template/src/main.js](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/src/game-template/src/main.js) · [package.json](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/package.json) · [README.zh-Hans.md](https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/README.zh-Hans.md) · [GitHub API](https://api.github.com/repos/genex-games/genex-desktop) · [X 发现渠道 / Discovery on X](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:10.358683Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "genex-desktop",
    "name": "Genex Desktop",
    "repository": "genex-games/genex-desktop",
    "repo_node_id": "R_kgDOU5KrOg",
    "category": "development",
    "summary": {
      "zh-CN": "Genex 是游戏开发桌面应用，智能体可根据玩法描述在 Unreal Engine、Unity、Godot、Roblox Studio 或 Three.js 中构建并试玩原型，输出可运行的游戏和网页或桌面发行包。",
      "en": "Genex is a desktop app where agents turn gameplay descriptions into playable prototypes in Unreal Engine, Unity, Godot, Roblox Studio or Three.js, play-test them and prepare web or desktop builds."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:10.358683Z",
        "en": "2026-12-30T04:01:10.358683Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "可以让不同模型分别负责开发和复核。智能体能按需加入多人服务器，也能调用素材工具制作模型、贴图或音效。Godot 项目中，素材文件存入 `godot/assets/`，引擎通过 `res://assets/` 引用。",
        "en": "Developers can assign different models to implementation and review. Agents can add a multiplayer server or request models, textures and sound effects. In Godot projects, generated files go into `godot/assets/` and load through `res://assets/`."
      },
      "source_url": "https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/genex-games/genex-desktop/commit/75a87b3f9922ab463b518784194664d36ce95451",
        "occurred_at": "2026-12-29T22:51:11Z",
        "reviewed_at": "2026-12-30T04:01:10.358683Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修改 README 标题，说明应用用于制作和游玩游戏。",
          "en": "Updated the README headline to describe building and playing games."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/README.md"
      },
      {
        "title": "src/plugins/genex/skills/genex/SKILL.md",
        "url": "https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/src/plugins/genex/skills/genex/SKILL.md"
      },
      {
        "title": "src/game-template/src/main.js",
        "url": "https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/src/game-template/src/main.js"
      },
      {
        "title": "package.json",
        "url": "https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/package.json"
      },
      {
        "title": "README.zh-Hans.md",
        "url": "https://github.com/genex-games/genex-desktop/blob/75a87b3f9922ab463b518784194664d36ce95451/README.zh-Hans.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/genex-games/genex-desktop"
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
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "desktop-app",
        "mcp-server"
      ],
      "capabilities": [
        "game-prototyping",
        "agent-playtesting",
        "game-asset-generation",
        "multiplayer-game-development",
        "web-game-publishing"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "3d-mesh-scene",
        "image",
        "audio"
      ],
      "platforms": [
        "macos",
        "apple-silicon",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "https://mcp.genex.games/mcp",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "genex-games/genex-desktop",
    "repo_node_id": "R_kgDOU5KrOg",
    "stargazers_count": 1030,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:03.692480Z",
    "source_url": "https://api.github.com/repos/genex-games/genex-desktop"
  }
}
```

</details>
