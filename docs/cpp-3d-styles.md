# C++ 3D Styles

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[petergpt/cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3298 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:17.980303Z |

## 中文

C++ 3D Styles 收录了 630 种程序化 C++ 三维动画风格与 16 部多镜头短片源码，配套 `AGENTS.md` 与 `skills/` 中的 Code to Video（C++）智能体技能，供编码智能体挑选视觉配方、改编场景与运镜代码并逐帧渲染 MP4 成片。

### 主要功能

- 每种风格提供 6 秒样片、视觉配方（recipe）以及完整的 C++ 建模、灯光、材质与动画渲染源码，参数与镜头时间线均可精确编辑。
- 包含 *Sora in C++*（9 个场景）、*Night Shift*（13 部有声短片）、*Twelve Steps from the Sea* 与 *Parkour* 等完整多镜头成片工程，部分工程支持程序化配乐输出。
- 提供 `AGENTS.md`、`skills/`、`styles.py`、`tools/` 与 `viewer/`，支持编码智能体按“推荐风格 → 改编 C++ 场景 → 运动预览校验 → 合成 MP4”闭环创作。

### 环境要求

- 需要 C++ 编译工具链、Python（用于 `styles.py` 与辅助脚本）及本地音视频编码工具（macOS 或 Linux 环境）。
- 通过提示词自动创作短片时，需配合可读取仓库 `AGENTS.md` 与 `skills/` 并执行本地编译渲染命令的编码智能体。

### 使用限制

- 场景完全由程序化 C++ 代码构建与渲染，复杂反射、流体或高分辨率多镜头序列的编译与逐帧渲染耗时取决于本机算力。
- 部分对比工程（如 *Parkour* 可选 4K 对比）需要用户自行准备原始参考视频文件。

### 开始使用

克隆仓库后，在编码智能体中打开工作目录，让智能体读取根目录 `AGENTS.md` 及 `skills/` 下的 Code to Video（C++）技能，或从在线/本地 `viewer/` 复制心仪风格的配方，按故事需求改编 C++ 场景并渲染导出 MP4。

### 收录与来源

- 近期活动：[2026-12-20 · Commit 21d98c1](https://github.com/petergpt/cpp-3d-styles/commit/21d98c164488e72c8a36d21b4824247d39ea9118)（发布 *Sora in C++* 九场景重制版）。
- Star 快照：[GitHub API](https://api.github.com/repos/petergpt/cpp-3d-styles) 于 `2026-12-30T04:02:05.567509Z` 记录 3298 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/README.md) · [styles.py](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/styles.py)

## English

C++ 3D Styles is a catalog of 630 procedural C++ 3D animation styles and 16 multi-shot short films paired with `AGENTS.md` and a Code to Video (C++) agent skill (`skills/`), enabling coding agents to pick a visual recipe, adapt editable C++ scene code, and render MP4 films locally.

### Features

- Bundles 630 six-second reference styles, each with a look recipe and full C++ source covering modeling, lighting, camera motion, and frame rendering.
- Includes 16 longer multi-shot C++ film projects (*Sora in C++*, *Night Shift*, *Twelve Steps from the Sea*, *Parkour*) including procedural audio scores.
- Provides `AGENTS.md`, `skills/`, `styles.py`, `tools/`, and `viewer/` so coding agents can recommend styles, test motion previews, and deliver finished MP4s alongside editable C++.

### Requirements

- A C++ compiler toolchain, Python (`styles.py`), and local media encoding tools on macOS or Linux.
- Agent-driven film production requires a coding agent configured to read `AGENTS.md` and execute local C++ builds and renders.

### Limitations

- Because geometry, lighting, and shaders are written directly in C++, render times scale with resolution, frame count, and scene complexity on local hardware.
- Optional side-by-side comparison builds (such as the 4K *Parkour* comparison) require a local copy of the reference clip.

### Getting started

Clone the repository and instruct your coding agent to read `AGENTS.md` and follow the Code to Video (C++) skill under `skills/` (or copy a style recipe from the viewer), then adapt the selected C++ shot to your story and render the MP4 output.

### Review and sources

- Recent activity: [2026-12-20 · Commit 21d98c1](https://github.com/petergpt/cpp-3d-styles/commit/21d98c164488e72c8a36d21b4824247d39ea9118) (`Release Sora in C++ with nine scenes, a wide Tokyo walk and the origi…`).
- Star snapshot: [GitHub API](https://api.github.com/repos/petergpt/cpp-3d-styles) recorded 3298 stars at `2026-12-30T04:02:05.567509Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/README.md) · [styles.py](https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/styles.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:17.980303Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cpp-3d-styles",
    "name": "C++ 3D Styles",
    "repository": "petergpt/cpp-3d-styles",
    "repo_node_id": "R_kgDOWPwZOQ",
    "category": "media",
    "summary": {
      "zh-CN": "包含 630 种程序化 C++ 三维动画风格、16 部多镜头短片源码及 Code-to-Video 智能体技能，支持按视觉配方改编 C++ 场景并渲染有声 MP4。",
      "en": "Library of 630 procedural C++ 3D animation styles, 16 multi-shot film codebases, and a Code-to-Video agent skill for adapting C++ scenes into rendered MP4 films."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:17.980303Z",
        "en": "2026-12-30T04:02:17.980303Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 AGENTS.md、Code to Video（C++）技能与 630 个可复用 C++ 镜头源码配方，供编码智能体直接检索风格、改编代码并输出三维动画视频。",
        "en": "Provides AGENTS.md, a Code to Video (C++) agent skill, and 630 reusable C++ shot recipes that let coding agents adapt procedural 3D scenes and render MP4 videos."
      },
      "source_url": "https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/petergpt/cpp-3d-styles/commit/21d98c164488e72c8a36d21b4824247d39ea9118",
        "occurred_at": "2026-12-20T09:25:38Z",
        "reviewed_at": "2026-12-30T04:02:17.980303Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 21d98c1：发布包含九个 C++ 重建镜头的 Sora in C++ 短片源码。",
          "en": "Commit 21d98c1: Release Sora in C++ with nine scenes and procedural C++ shot implementations."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/README.md"
      },
      {
        "title": "styles.py",
        "url": "https://github.com/petergpt/cpp-3d-styles/blob/21d98c164488e72c8a36d21b4824247d39ea9118/styles.py"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "c-cpp-sdk",
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "procedural-cpp-3d-animation-rendering",
        "code-to-video-agent-skill",
        "stylized-3d-look-recipe-catalog",
        "programmatic-multi-shot-film-synthesis"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code"
      ],
      "outputs": [
        "video",
        "audio",
        "image",
        "source-code"
      ],
      "platforms": [
        "macos",
        "linux",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "petergpt/cpp-3d-styles",
    "repo_node_id": "R_kgDOWPwZOQ",
    "stargazers_count": 3298,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:05.567509Z",
    "source_url": "https://api.github.com/repos/petergpt/cpp-3d-styles"
  }
}
```

</details>
