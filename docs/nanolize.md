# nanolize

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/nanolize](https://github.com/NVlabs/nanolize)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1953 |
| 评估时间 / Evaluated at | 2026-12-23T14:51:14Z |

## 中文

nanolize 是 NVIDIA Research（NVlabs）开源的编码智能体精简代码方案，同时覆盖“从零写出精简代码”和“将现有仓库重写为精简版本”两类任务。它以零后台守护进程的 `nano-skill` 技能包与可接入多种编码智能体的 CLI / 插件 / MCP 工作流，帮助 AI 智能体减少源码 token 体积并在重写过程中保持经验证的行为一致。

仓库内置 [`nano-skill/nano-code2video`](https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video) 子目录技能，专门面向程序化视频、3D 场景与着色器制作任务，并与 `product=video` 模式配套支持视频与音频渲染验收。

### 主要功能

- **`nano-skill`（从零精简编码）**：提供两个可复制到智能体 `skills/` 目录的零守护进程技能，按需加载参考规范：
  - `nano-coding`：面向常规软件开发与重构的精简工程技能，强调扁平模块结构、减少无用抽象与冗余代码。
  - [`nano-code2video`](https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video)：面向 Code2Video（Python 2D、ModernGL/GLSL、Blender、Three.js/Canvas、纯 C++17 + FFmpeg 及程序化音频）的技能，通过声明式分镜表、共享原语、单路径直接渲染、联系表（contact-sheet）外观调试与 `ffprobe` 校验，在较少代理轮次内生成低 token 且确定性的视频渲染代码。
- **`nanolize` 仓库重写工作流**：通过 CLI、MCP 服务（`nanolize serve`）或 Claude Code / Codex / Gemini & Antigravity 插件，先静态盘点仓库并生成功能图，由用户选择保留范围（或以 `scope=all unattended=on` 全量无人值守运行），冻结原版测试与行为基线，再由独立实现代理按功能契约从空工作区重写并对照原版测试验收与修复。
- **视频产物模式（`product=video`）**：针对以渲染视频为目的的仓库，自动追踪渲染命令实际读取的文件并原地精简代码；默认 `accept=visual`（画面在设定视觉容差内一致且音频、流结构与时间轴逐比特一致）与 `sizes=one`（单尺寸验证），也支持 `accept=exact` 逐帧一致与 `sizes=all` 全尺寸验证。
- **运行观测、保留策略与交付报告**：提供本地运行页与终端视图 `nanolize run-watch`；支持 `carry=auto` / 指定路径原样保留设备内核或特定文件、`untested=keep|rewrite|drop` 处理本机不可测模块、`pair=on` 双任务并行，以及 Slurm 集群参数（如 `gpu_partition=`、`gpu_qos=`）；官方另在 [`nanolize/code2video-nano`](https://github.com/nanolize/code2video-nano) 公开 21 个 Code2Video 项目的基线与 Nano Skills 源码对照示例。

### 环境要求

- **仅使用 `nano-skill`（`nano-coding` / `nano-code2video`）**：具备支持技能目录的 AI 编码智能体（如 Claude Code、Codex、Gemini / Antigravity、Cursor）；运行 `nano-code2video` 生成的代码时按具体技术栈准备对应渲染环境（例如 Python、FFmpeg/FFprobe、OpenGL/ModernGL、Blender、Node.js/Three.js 或 C++17 编译器）。
- **运行 `nanolize` CLI / 插件 / MCP**：需要 Python 3.11+ 与 Git（官方 Quick Start 使用 `uv tool install --python 3.12`，也支持 `pipx` 或标准 `venv`）；Linux 上运行 Claude Code / Gemini runner 以及 `product=video` 渲染需要 `bwrap`（bubblewrap）。
- **可选依赖**：目标仓库自身的构建与测试环境（支持 Python、Node/TypeScript、Go 等）；首次构建结构索引时会自动下载固定版本 `codegraph`（约 66 MB 压缩包，解压约 310 MB）到 `~/.cache/nanolize/tools/`；Slurm 集群仅在多节点调度场景需要。

### 使用限制

- 有限测试通过不代表已证明全部功能等价；`product=video` 的默认 `accept=visual` 不保证逐帧完全一致，且 `sizes=one` 仅验证单个声明尺寸，其余尺寸、CLI 参数或未被渲染读取的文件可能不再保留。
- 目标仓库存在未提交、非测试且未被 `.gitignore` 忽略的文件时无法启动作业；`product=video` 不能与 `scope=`、`carry=`、`untested=`、`performance=on`、`pair=on` 组合使用。
- 作业在运行期间会隔离在 `nanolize-runs/<repository>/` 与独立输入分支/工作树，不直接改动当前分支，但依赖环境准备与渲染/测试命令会以本机用户权限执行目标项目代码，且可能联网下载依赖；完成后可用 `nanolize stop` 清理后台进程。
- 项目采用 Apache-2.0 许可。本次为文档复核，未安装或运行上游软件。

### 开始使用

1. **仅安装 `nano-skill`（含 `nano-code2video`）**：按[官方 README](https://github.com/NVlabs/nanolize/blob/main/README.md) 浅克隆仓库并将 `nano-skill/nano-*` 复制到对应智能体的技能目录（例如 `~/.claude/skills/`、`~/.codex/skills/`、`~/.gemini/antigravity/skills/` 或 `~/.cursor/skills/`），保持 `nano-code2video/` 内的 `references/` 与 `assets/` 目录完整。
2. **安装 `nanolize` CLI 与插件**：运行 `uv tool install --python 3.12 git+https://github.com/NVlabs/nanolize.git`（或使用 `pipx` / `venv`），再按宿主安装插件（Claude Code：`claude plugin marketplace add https://github.com/NVlabs/nanolize.git && claude plugin install nanolize@nanolize`；Codex：`codex plugin marketplace add` / `codex plugin add`；Gemini/Antigravity：`agy plugin install https://github.com/NVlabs/nanolize.git`；其他 MCP 客户端：`nanolize serve`）。
3. **启动仓库重写或视频产物精简**：在干净的 Git 仓库上执行 `/nanolize:nanolize path/to/repo`（交互选功能）、`/nanolize:nanolize path/to/repo scope=all unattended=on`（全量无人值守）或 `/nanolize:nanolize path/to/repo product=video`（Code2Video 仓库渲染验收精简）。

### 收录与来源

Star 快照 1953（2026-12-23T14:51:14Z），满足总量 ≥1,000 条件；近期活动：[2026-12-21 · commit](https://github.com/NVlabs/nanolize/commit/b184db3dbd47c0a0b7ee6bf2fb9164c314239319)（新增可选白盒差分测试与正向改进保护机制）。许可不作为准入条件。

- [Official README](https://github.com/NVlabs/nanolize/blob/main/README.md)
- [nano-code2video Skill](https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video)
- [Product Mode (Code2Video)](https://github.com/NVlabs/nanolize/blob/main/docs/product-mode.md)
- [中文手册](https://github.com/NVlabs/nanolize/blob/main/docs/manual.zh-CN.md)
- [Code2Video Examples Repo (`nanolize/code2video-nano`)](https://github.com/nanolize/code2video-nano)

## English

nanolize is an open-source toolkit from NVIDIA Research (NVlabs) that helps AI coding agents write lean code from the first pass and rewrite existing repositories into smaller, behavior-verified "nano" implementations. It combines zero-daemon agent skills (`nano-skill`) with a CLI, plugin, and MCP workflow (`nanolize`) for Claude Code, Codex, Gemini/Antigravity, Cursor, and generic MCP clients.

The repository includes the [`nano-skill/nano-code2video`](https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video) skill directory for procedural video, 3D, and shader generation, paired with `product=video` mode for render-verified repository shrinking.

### Features

- **`nano-skill` (write lean code from scratch)**: Two zero-daemon skill folders copied into an agent's `skills/` directory with progressive disclosure of stack-specific `references/`:
  - `nano-coding`: An always-on lean engineering skill for everyday coding, greenfield projects, and refactoring with flat topology and minimal boilerplate.
  - [`nano-code2video`](https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video): A skill for procedural video and synced audio-visual code across Python 2D, ModernGL/GLSL, Blender, Three.js/Canvas, pure C++17 + FFmpeg, and procedural audio, using declarative shot tables, shared primitives, a single direct render path, contact-sheet look-dev, and `ffprobe` QA to keep code token counts and agent turns low.
- **`nanolize` repository rewrite workflow**: Accessible via CLI, MCP (`nanolize serve`), or plugins for Claude Code, Codex, and Gemini/Antigravity. It inventories a repository, builds a capability graph for interactive scope selection (or full-repo `scope=all unattended=on`), freezes baseline tests/behavior contracts, rewrites selected capabilities in a fresh workspace, and runs independent verification and repair loops.
- **Video product mode (`product=video`)**: Traces only files read during rendering and shrinks Code2Video repositories in place without capability selection. Defaults to `accept=visual` (bounded visual match plus bit-identical audio, streams, and timing) and `sizes=one`, with `accept=exact` and `sizes=all` options for frame-identical multi-size verification.
- **Observability, retention controls, and examples**: Includes a local run dashboard and `nanolize run-watch` terminal monitor, `carry=auto`/path retention for device kernels or chosen files, `untested=keep|rewrite|drop` policies, optional `pair=on` dual-job runs, and Slurm cluster flags. Side-by-side source comparisons for 21 Code2Video projects are published in the companion [`nanolize/code2video-nano`](https://github.com/nanolize/code2video-nano) repository.

### Requirements

- **Using `nano-skill` (`nano-coding` / `nano-code2video`) only**: An AI coding agent that supports skill directories (Claude Code, Codex, Gemini/Antigravity, or Cursor); rendering outputs from `nano-code2video` requires the relevant stack tools (such as Python, FFmpeg/FFprobe, ModernGL/OpenGL, Blender, Node.js/Three.js, or a C++17 toolchain).
- **Running the `nanolize` CLI / plugin / MCP server**: Python 3.11+ and Git (Quick Start uses `uv tool install --python 3.12`, with `pipx` and standard `venv` alternatives). Linux requires `bwrap` (bubblewrap) for Claude Code / Gemini runners and `product=video` renders.
- **Optional**: Target-repository build/test toolchains (Python, Node/TypeScript, Go, etc.); building the optional structure index downloads a pinned `codegraph` binary (~66 MB archive, ~310 MB extracted) into `~/.cache/nanolize/tools/`; Slurm is needed only for cluster scheduling.

### Limitations

- Passing finite test suites does not prove full functional equivalence. Under `product=video`, the default `accept=visual` mode does not require frame-identical pixels, and `sizes=one` verifies only one declared render size—other sizes, extra CLI flags, and files unread by the render may be dropped.
- Runs require a clean Git checkout without untracked non-test files; `product=video` cannot be combined with `scope=`, `carry=`, `untested=`, `performance=on`, or `pair=on`.
- While runs isolate work under `nanolize-runs/<repository>/` and separate input branches/worktrees without editing your active checkout, test environment setup and render/check commands execute project code with local permissions and may access the network; use `nanolize stop` to shut down leftover background processes.
- Licensed under Apache-2.0. This entry is a documentation review; the upstream software was not installed or run.

### Getting started

1. **Install `nano-skill` (including `nano-code2video`)**: Following the [Official README](https://github.com/NVlabs/nanolize/blob/main/README.md), shallow-clone the repository and copy `nano-skill/nano-*` into your agent's skill directory (`~/.claude/skills/`, `~/.codex/skills/`, `~/.gemini/antigravity/skills/`, or `~/.cursor/skills/`), keeping `references/` and `assets/` intact inside `nano-code2video/`.
2. **Install the `nanolize` CLI and plugin**: Run `uv tool install --python 3.12 git+https://github.com/NVlabs/nanolize.git` (or install via `pipx`/`venv`), then add the plugin for your harness (Claude Code: `claude plugin marketplace add https://github.com/NVlabs/nanolize.git && claude plugin install nanolize@nanolize`; Codex: `codex plugin marketplace add` / `codex plugin add`; Gemini/Antigravity: `agy plugin install https://github.com/NVlabs/nanolize.git`; other MCP clients: `nanolize serve`).
3. **Run on a clean Git checkout**: Invoke `/nanolize:nanolize path/to/repo` for interactive capability selection, `/nanolize:nanolize path/to/repo scope=all unattended=on` for a full-repo unattended rewrite, or `/nanolize:nanolize path/to/repo product=video` for video-verified Code2Video shrinking.

### Review and sources

Star snapshot 1953 at 2026-12-23T14:51:14Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · commit](https://github.com/NVlabs/nanolize/commit/b184db3dbd47c0a0b7ee6bf2fb9164c314239319), adding opt-in white-box differential testing and positive improvement guards. Licensing is not an admission criterion.

- [Official README](https://github.com/NVlabs/nanolize/blob/main/README.md)
- [nano-code2video Skill](https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video)
- [Product Mode (Code2Video)](https://github.com/NVlabs/nanolize/blob/main/docs/product-mode.md)
- [Chinese User Manual](https://github.com/NVlabs/nanolize/blob/main/docs/manual.zh-CN.md)
- [Code2Video Examples Repo (`nanolize/code2video-nano`)](https://github.com/nanolize/code2video-nano)

## Review evidence

本次依据用户提供的 GitHub 仓库链接，通过 GitHub API 与官方文档（含 `nano-skill/nano-code2video/SKILL.md`、`docs/product-mode.md`、`docs/manual.zh-CN.md`）完成复核，未安装或运行上游软件。

Reviewed from user-provided GitHub links against GitHub API metadata and official documentation (including `nano-skill/nano-code2video/SKILL.md`, `docs/product-mode.md`, and `docs/manual.zh-CN.md`); upstream software was not installed or run.

- [GitHub activity](https://github.com/NVlabs/nanolize/commit/b184db3dbd47c0a0b7ee6bf2fb9164c314239319) (2026-12-21T20:27:00Z)
- [nano-code2video Skill](https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T14:51:14Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "nanolize",
    "name": "nanolize",
    "repository": "NVlabs/nanolize",
    "repo_node_id": "R_kgDOWG-6lw",
    "category": "development",
    "summary": {
      "zh-CN": "面向 AI 编码智能体的精简代码技能包（nano-coding / nano-code2video）与 CLI/MCP 仓库重写工具链，支持行为与视频渲染验收。",
      "en": "Lean-code skills (nano-coding and nano-code2video) and a CLI/MCP repository rewrite toolchain for AI coding agents with behavior and video-render verification."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T14:51:14Z",
        "en": "2026-12-23T14:51:14Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供面向 AI 编码智能体的精简开发与 Code2Video 技能（nano-coding、nano-code2video）以及 CLI/MCP/插件重写工作流，帮助智能体写出更精简的代码并在行为或视频渲染验收下重写现有仓库。",
        "en": "Provides lean coding and Code2Video agent skills (nano-coding, nano-code2video) plus a CLI/MCP/plugin rewrite workflow that helps AI coding agents write compact code and rewrite existing repositories under behavior or video-render verification."
      },
      "source_url": "https://github.com/NVlabs/nanolize/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/nanolize/commit/b184db3dbd47c0a0b7ee6bf2fb9164c314239319",
        "occurred_at": "2026-12-21T20:27:00Z",
        "reviewed_at": "2026-12-23T14:51:14Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体提交活动，证明近 3 个日历月窗口内有维护活动；不代表运行验证。",
          "en": "A specific GitHub API commit establishes maintenance activity within the three-calendar-month window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/NVlabs/nanolize/blob/main/README.md"
      },
      {
        "title": "nano-code2video Skill",
        "url": "https://github.com/NVlabs/nanolize/tree/main/nano-skill/nano-code2video"
      },
      {
        "title": "Product Mode (Code2Video)",
        "url": "https://github.com/NVlabs/nanolize/blob/main/docs/product-mode.md"
      },
      {
        "title": "Chinese User Manual",
        "url": "https://github.com/NVlabs/nanolize/blob/main/docs/manual.zh-CN.md"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "agent-skill",
        "cli",
        "mcp-server"
      ],
      "capabilities": [
        "lean-code-repository-rewriting",
        "behavior-verified-code-shrinking",
        "procedural-code2video-generation",
        "visual-render-equivalence-checking"
      ],
      "inputs": [
        "source-code",
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code",
        "video"
      ],
      "platforms": [
        "linux",
        "macos"
      ],
      "callable_entrypoint": "nanolize serve",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVlabs/nanolize",
    "repo_node_id": "R_kgDOWG-6lw",
    "stargazers_count": 1953,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T14:51:14Z",
    "source_url": "https://api.github.com/repos/NVlabs/nanolize"
  }
}
```

</details>
