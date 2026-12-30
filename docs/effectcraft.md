# EffectCraft

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[storytold/effectcraft](https://github.com/storytold/effectcraft)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 10172 |
| 评估时间 / Evaluated at | 2026-12-25T08:35:00Z |

## 中文

EffectCraft 是用纯 Rust 编写的开源动态图形与视觉特效合成工作台（MIT / Apache-2.0 双许可），内置合成图层、关键帧曲线编辑器、308 种特效、3D 相机与软阴影灯光、双向 Lottie 导入导出及纯 Rust 音视频编码器。

它专为本地 AI 智能体调用而设计：独立命令行工具 `effectcraft-cli` 同时提供无头批量渲染、属性修改指令与基于 stdio 的 MCP 服务器（`effectcraft-cli mcp`，仓库自带 `.mcp.json` 与 OpenCode 技能），使智能体可直接读写可读的 JSON 工程文件（`.ecproj`）、操作时间轴与关键帧，并无头导出 MP4、ProRes、WebM 或 Lottie JSON。

### 主要功能

- 面向智能体的 CLI 与 MCP 接口：通过 `effectcraft-cli mcp` 暴露 stdio MCP 工具，或用 `effectcraft-cli set` / `render` / `exec` 及 `--control` JSON 控制通道读写属性树、关键帧和渲染帧。
- 可版本控制的 JSON 工程：工程文件保存为带版本的明文 JSON（`.ecproj`），便于智能体生成、审查与 Git diff。
- 完整的合成与 308 种内置特效：支持形状、文本动画器、蒙版、38 种混合模式、9 种图层样式、JavaScript 动效表达式（`wiggle`、`loopOut`）、木偶钉（Puppet pins）及带景深与软阴影的 3D 图层。
- 无需 FFmpeg 的纯 Rust 导出与双向 Lottie：内置 H.264/HEVC/AV1 MP4、带透明通道的 ProRes 4444 XQ MOV 与 VP9 WebM、EXR/PNG 序列帧及 `.json`/`.lottie` 双向导入导出。

### 环境要求

- 可直接安装官方预编译包（支持 macOS Apple Silicon/Intel、Windows x64/x86/ARM64、Linux x86_64/aarch64/riscv64、FreeBSD 15.1 及 WebAssembly 静态网页版，或通过 Homebrew 执行 `brew install --cask effectcraft` 与 `brew install effectcraft-cli`）。
- 从源码构建需 Rust 1.95 或更高版本（`cargo run --release -p effectcraft-cli`）。
- Linux AppImage/tarball 依赖 glibc 2.35+（riscv64 需 2.39+）、ALSA、Vulkan 或 OpenGL/EGL，以及 X11 或 Wayland 桌面库。

### 使用限制

- 官方明确标注项目处于早期 **alpha** 阶段（2026-10-01 首次提交，尚不建议直接用于商业客户交付），Windows 与 Linux 的交互稳定性测试少于 macOS（例如原生 Wayland 暂不支持文件拖放）。
- 仅支持原生 `.ecproj` 工程格式，不兼容闭源工程文件或 After Effects SDK 插件；无头 MCP 会话仅暴露引擎级命令，纯 UI 菜单命令需连接运行中的窗口控制通道。
- Roto Brush（MobileSAM，约 40 MB）与人脸跟踪（MediaPipe，约 3.8 MB）为按需下载的调优中模型；`docs/brand/` 下的 ArtCraft 商标与徽标受单独商标条款约束，派生分支须移除。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 在 macOS/Linux 上运行 `brew install effectcraft-cli`（或从 GitHub Releases 下载对应平台安装包，或用 Rust 1.95+ 编译）。
2. 将 `effectcraft-cli mcp`（可参考仓库 `.mcp.json` 或 `.opencode/skills/effectcraft`）接入支持 MCP 的编程智能体，以创建或编辑 `.ecproj` 合成工程。
3. 执行 `effectcraft-cli render --comp Main --out main.mp4` 无头渲染视频，或通过 `effectcraft-cli exec file.exportLottie` 导出 Lottie JSON。

### 收录与来源

AI 时代任务可用性已依据官方 README、发布记录与 GitHub 仓库元数据核对。Star 为 2026-12-25T08:33:30Z 的 GitHub API 快照，数值 10172，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-24 · commit](https://github.com/storytold/effectcraft/commit/2a24a6de40d9b8b9e00ec6bcf0aec9dddbeb4dcd)（PR #5647，近期版本 [v0.26.0](https://github.com/storytold/effectcraft/releases/tag/v0.26.0)）。发现渠道包含 X 动效开源工具整理帖（2026-12-20）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明复核窗口内有维护活动，不代表实机验证。核心代码采用 MIT 或 Apache-2.0 双许可（品牌素材除外），许可不作为准入条件。

- [Official README](https://github.com/storytold/effectcraft/blob/main/README.md)
- [Official website](https://getartcraft.com/apps/effectcraft)
- [Release v0.26.0](https://github.com/storytold/effectcraft/releases/tag/v0.26.0)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## English

EffectCraft is an open-source motion graphics and visual effects studio built in pure Rust (dual-licensed under MIT or Apache-2.0), featuring multi-layer compositing, a curve Graph Editor, 308 built-in effects, 3D cameras and lights, two-way Lottie support, and self-contained Rust codecs.

It is explicitly engineered for AI agent workflows: the standalone `effectcraft-cli` binary runs both as a headless command-line renderer/editor and as a stdio MCP server (`effectcraft-cli mcp`, with `.mcp.json` and an OpenCode skill included), enabling agents to inspect and mutate versioned JSON `.ecproj` compositions, set keyframes, and export MP4, ProRes, WebM, or Lottie files without FFmpeg.

### Features

- Agent-ready MCP server and CLI: `effectcraft-cli mcp` exposes engine commands, project/property trees, keyframes, and rendered frames over stdio MCP, complemented by one-shot CLI commands (`set`, `render`, `exec`) and a JSON-lines `--control` bridge.
- Diff-friendly JSON projects: saves compositions as readable, versioned `.ecproj` JSON files suitable for agent generation and Git version control.
- 308 effects and 2D/3D compositing: includes shape modifiers, text animators, pen masks, 38 blend modes, 9 layer styles, JavaScript motion expressions (`wiggle`, `loopOut`), puppet pins, and 3D layers with soft ray-traced shadows.
- Pure-Rust codecs and two-way Lottie: exports H.264/HEVC/AV1 MP4, alpha-capable ProRes 4444 XQ MOV and VP9 WebM, 32-bit EXR/PNG sequences, and `.json`/`.lottie` compositions without external FFmpeg dependencies.

### Requirements

- Prebuilt binaries are available via GitHub Releases and Homebrew (`brew install --cask effectcraft` and `brew install effectcraft-cli`) across macOS, Windows (x64, x86, native ARM64), Linux (x86_64, aarch64, riscv64), FreeBSD 15.1, and WebAssembly.
- Building from source requires Rust 1.95 or newer (`cargo run --release -p effectcraft-cli`).
- Linux AppImage/tarball builds require glibc 2.35+ (2.39+ on riscv64), ALSA, Vulkan or EGL/OpenGL, and X11/Wayland libraries.

### Limitations

- Currently in **alpha** (first commit on 2026-10-01; upstream notes it is not yet recommended for production client work, and Windows/Linux builds have less test mileage than macOS, including missing native Wayland file drag-and-drop).
- Uses its native `.ecproj` format and does not open proprietary After Effects files or AE SDK plugins; headless MCP sessions expose engine commands only, whereas UI-only commands require an attached app window.
- Optional Roto Brush (MobileSAM, ~40 MB) and Face Tracking (MediaPipe, ~3.8 MB) models are downloaded on demand and still under tuning; ArtCraft brand assets under `docs/brand/` are trademarked and excluded from the MIT/Apache-2.0 grant for forks.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Install via Homebrew (`brew install effectcraft-cli` / `brew install --cask effectcraft`), download a release binary, or build with Rust 1.95+.
2. Connect `effectcraft-cli mcp` to an MCP-capable coding agent (using the repository's `.mcp.json` or `.opencode/skills/effectcraft`) to author or edit `.ecproj` compositions.
3. Render headlessly with `effectcraft-cli render --comp Main --out main.mp4` or export web animations via `effectcraft-cli exec file.exportLottie`.

### Review and sources

The documented AI-era task utility was reviewed against the official README, release notes, and GitHub repository metadata. The Star snapshot at 2026-12-25T08:33:30Z is 10172, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-24 · commit](https://github.com/storytold/effectcraft/commit/2a24a6de40d9b8b9e00ec6bcf0aec9dddbeb4dcd) (PR #5647; recent release [v0.26.0](https://github.com/storytold/effectcraft/releases/tag/v0.26.0)). Discovered via a 2026-12-20 X roundup of open-source motion tools. This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Upstream is dual-licensed under MIT or Apache-2.0 (excluding brand trademarks); licensing is not an admission criterion.

- [Official README](https://github.com/storytold/effectcraft/blob/main/README.md)
- [Official website](https://getartcraft.com/apps/effectcraft)
- [Release v0.26.0](https://github.com/storytold/effectcraft/releases/tag/v0.26.0)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## Review evidence

本次依据 GitHub 官方仓库文档、API 快照与公开线索复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation, API snapshot, and public discovery post; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/storytold/effectcraft/commit/2a24a6de40d9b8b9e00ec6bcf0aec9dddbeb4dcd) (2026-12-24T19:15:41Z)
- [Official README](https://github.com/storytold/effectcraft/blob/main/README.md)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T08:35:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "effectcraft",
    "name": "EffectCraft",
    "repository": "storytold/effectcraft",
    "repo_node_id": "R_kgDOU3RjOg",
    "category": "media",
    "summary": {
      "zh-CN": "纯 Rust 动效工作台，提供 effectcraft-cli 无头渲染与 MCP 服务、308 种特效、JSON 工程及 Lottie/MP4 导出。",
      "en": "Pure-Rust motion graphics studio with effectcraft-cli headless renderer and stdio MCP server for editing JSON .ecproj timelines, 308 VFX effects, and Lottie/MP4 export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T08:35:00Z",
        "en": "2026-12-25T08:35:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "内置 effectcraft-cli 无头命令行、stdio MCP 服务器（effectcraft-cli mcp）与可读 JSON .ecproj 工程文件，供智能体直接编排图层关键帧并导出 MP4 或 Lottie。",
        "en": "Ships a headless CLI, stdio MCP server (effectcraft-cli mcp), OpenCode skill, and diffable JSON .ecproj format so agents can script keyframes, effects, and MP4/Lottie exports."
      },
      "source_url": "https://github.com/storytold/effectcraft/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/storytold/effectcraft/commit/2a24a6de40d9b8b9e00ec6bcf0aec9dddbeb4dcd",
        "occurred_at": "2026-12-24T19:15:41Z",
        "reviewed_at": "2026-12-25T08:35:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体代码提交（PR #5647），证明近三个日历月复核窗口内持续活跃维护；不代表实机运行验证。",
          "en": "A specific GitHub commit (PR #5647) establishes active maintenance within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/storytold/effectcraft/blob/main/README.md"
      },
      {
        "title": "Official website",
        "url": "https://getartcraft.com/apps/effectcraft"
      },
      {
        "title": "Release v0.26.0",
        "url": "https://github.com/storytold/effectcraft/releases/tag/v0.26.0"
      },
      {
        "title": "Discovery post (X)",
        "url": "https://x.com/wuyi_ai/status/2134535268153852140"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "desktop-app",
        "cli",
        "mcp-server",
        "agent-skill",
        "web-ui"
      ],
      "capabilities": [
        "motion-graphics-compositing",
        "headless-video-rendering",
        "keyframe-timeline-editing",
        "bidirectional-lottie-conversion",
        "json-project-authoring"
      ],
      "inputs": [
        "json-yaml",
        "image",
        "video",
        "audio"
      ],
      "outputs": [
        "video",
        "json-yaml",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "windows",
        "linux",
        "browser"
      ],
      "callable_entrypoint": "effectcraft-cli mcp",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "storytold/effectcraft",
    "repo_node_id": "R_kgDOU3RjOg",
    "stargazers_count": 10172,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T08:33:30Z",
    "source_url": "https://api.github.com/repos/storytold/effectcraft"
  }
}
```

</details>
