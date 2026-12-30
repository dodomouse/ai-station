# Agent Sprite Forge

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 14465 |
| 评估时间 / Evaluated at | 2026-12-30T15:30:18Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T15:27:02Z |

## 中文

### 主要功能

让智能体根据文字或已有图像制作 2D 游戏精灵、动作和地图，并导出动画图集。

[`generate2dsprite`](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/SKILL.md) 可将已有帧对齐、缩放并编排成动画片段。`video2dsprite` 处理视频动作，`generate2dmap` 制作地图。角色可以先确认一张定稿图，再以它为参照制作多个动作。

### 环境要求

[基础环境](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/docs/tools.md#requirements)为 Python 3.10+、NumPy 1.26+、Pillow 10.1+ 和 SciPy 1.11+。视频和精灵集打包需要在 `PATH` 中配置支持 libvpx-vp9 和 libx264 的 FFmpeg 5.1+。使用模型生成新图时，可用已登录的 Codex CLI 或配置受支持的服务密钥。

### 使用限制

[导出脚本](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/scripts/export_engine.py)会回读文件检查结构。[上游说明](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/references/engine-export.md)指出，仍需在目标编辑器中手动验证锚点、帧时长和循环效果。导出目录必须是项目内尚不存在的目录。

### 开始使用

1. 下载仓库后，在根目录运行 `python -m pip install -r requirements.txt`，再运行 [`python tools/install_skills.py --apply --host codex`](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/tools/install_skills.py)。安装器会备份并替换同名技能。
2. 在新的 Codex 会话中提供按顺序编号的 PNG 帧，例如输入「`$generate2dsprite` 把 frames/ 下的图片按文件名顺序做成每秒 12 帧的待机循环，固定脚底锚点，导出 Godot 4 SpriteFrames」。
3. 检查 `animation-clips.json` 里的帧顺序，再将导出的资源导入 Godot 预览，观察角色脚底是否滑动。

### 收录与来源

[GitHub API 快照](https://api.github.com/repos/0x0funky/agent-sprite-forge)于 2026-12-30T15:27:02Z 记录 14,465 Star，达到 1,000 Star 门槛。[2026-12-29 的 ASF 1.2.1 提交](https://github.com/0x0funky/agent-sprite-forge/commit/b04eff2879d7197150dc0cc62ced638d3f0ddeb8)在近三个日历月内。本次为文档与源码复核，未安装或运行上游项目。

## English

### Features

Use agent skills to create 2D game sprites, moves and maps from prompts or existing images, then export animation atlases.

[`generate2dsprite`](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/SKILL.md) aligns and scales existing frames and groups them into clips. Use `video2dsprite` for motion from video and `generate2dmap` for maps. A single approved character image can serve as the reference for multiple actions.

### Requirements

The [base installation](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/docs/tools.md#requirements) uses Python 3.10+, NumPy 1.26+, Pillow 10.1+ and SciPy 1.11+. Video and sprite set packaging require FFmpeg 5.1+ on `PATH` with libvpx-vp9 and libx264. To generate new images with a model, use a signed-in Codex CLI or configure a supported provider key.

### Limitations

The [exporter](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/scripts/export_engine.py) reads its output back to check the file structure. The [export guide](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/references/engine-export.md) recommends checking the pivot, frame timing and loops in the target editor. Choose a new output directory inside the project.

### Getting started

1. Download the repository. From its root, run `python -m pip install -r requirements.txt` followed by [`python tools/install_skills.py --apply --host codex`](https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/tools/install_skills.py). The installer backs up and replaces matching skills.
2. Supply numbered PNG frames in a new Codex session and ask “`$generate2dsprite` Turn the images in frames/ into a 12 fps idle loop in filename order. Anchor the feet and export Godot 4 SpriteFrames.”
3. Check the frame order in `animation-clips.json`. Import the result into Godot and preview the loop to check for sliding feet.

### Review and sources

The [GitHub API snapshot](https://api.github.com/repos/0x0funky/agent-sprite-forge) at 2026-12-30T15:27:02Z recorded 14,465 stars, meeting the 1,000-star threshold. The [ASF 1.2.1 commit on 2026-12-29](https://github.com/0x0funky/agent-sprite-forge/commit/b04eff2879d7197150dc0cc62ced638d3f0ddeb8) falls within the three-month review window. This review covered documentation and source code only. The project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T15:30:18Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "agent-sprite-forge",
    "name": "Agent Sprite Forge",
    "aliases": {
      "zh-CN": [],
      "en": [
        "agent-sprite-forge"
      ]
    },
    "repository": "0x0funky/agent-sprite-forge",
    "repo_node_id": "R_kgDOSK6S5Q",
    "category": "media",
    "summary": {
      "zh-CN": "让智能体根据文字或已有图像制作 2D 游戏精灵、动作和地图，并导出动画图集。",
      "en": "Use agent skills to create 2D game sprites, moves and maps from prompts or existing images, then export animation atlases."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T15:30:18Z",
        "en": "2026-12-30T15:30:18Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可调用 generate2dsprite 对齐已有帧，构建动画清单并导出 Godot 4 的 SpriteFrames 资源。",
        "en": "An agent can invoke generate2dsprite to align supplied frames, build a clip manifest and export Godot 4 SpriteFrames."
      },
      "source_url": "https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/0x0funky/agent-sprite-forge/commit/b04eff2879d7197150dc0cc62ced638d3f0ddeb8",
        "occurred_at": "2026-12-29T21:19:16Z",
        "reviewed_at": "2026-12-30T15:30:18Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "主分支的 ASF 1.2.1 提交在复核日前三个日历月内。",
          "en": "The ASF 1.2.1 commit on main falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/README.md"
      },
      {
        "title": "安装与环境 / Installation and requirements",
        "url": "https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/docs/tools.md"
      },
      {
        "title": "技能安装脚本 / Skill installer",
        "url": "https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/tools/install_skills.py"
      },
      {
        "title": "精灵技能 / Sprite skill",
        "url": "https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/SKILL.md"
      },
      {
        "title": "引擎导出说明 / Engine export guide",
        "url": "https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/references/engine-export.md"
      },
      {
        "title": "导出脚本 / Export script",
        "url": "https://github.com/0x0funky/agent-sprite-forge/blob/b04eff2879d7197150dc0cc62ced638d3f0ddeb8/skills/generate2dsprite/scripts/export_engine.py"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/0x0funky/agent-sprite-forge"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "sprite-generation",
        "frame-alignment",
        "sprite-atlas-export",
        "game-map-generation"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "video",
        "json-yaml"
      ],
      "outputs": [
        "image",
        "json-yaml",
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "$generate2dsprite",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "0x0funky/agent-sprite-forge",
    "stargazers_count": 14465,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/0x0funky/agent-sprite-forge",
    "repo_node_id": "R_kgDOSK6S5Q",
    "last_success_at": "2026-12-30T15:27:02Z"
  }
}
```

</details>
