# Shorts Studio Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[fahniazz/shorts-studio-skills](https://github.com/fahniazz/shorts-studio-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1272 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:10.358646Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:03.692480Z |

## 中文

Shorts Studio Skills 为 Claude Code、Codex 和 Gemini CLI 提供四个短视频制作技能，涵盖竖屏故事脚本、Remotion 与 three.js 三维动画、逐词同步字幕和独立字幕视频导出。

### 主要功能

智能体可用 `cartoon-3d-short` 将故事拆成旁白和镜头，再用 `captions` 按语音时间戳分组显示字幕，检查文字是否遮挡 Shorts 界面。另两个技能分别用于 Minecraft 脚本和故事视频。

### 环境要求

准备 Git 和 Node.js 20+，在仓库根目录运行 `node install.mjs shared` 供 Codex 和 Gemini CLI 使用，或用 `node install.mjs claude` 安装到 Claude Code。字幕渲染需要 Python 3、Pillow、字体和 FFmpeg，三维制作另需 Remotion 与 `@remotion/three`。

### 使用限制

安装器只复制技能。字幕脚本位于卡通技能的 `templates/scripts/`，须在含该脚本的制作工程中调用。上游记录了 Windows 和 macOS 示例，尚未测试 Linux。Minecraft 纹理需自行提供。

### 开始使用

例如为一段旁白预览前 10 秒字幕。准备 `words.json`，每项用 `w`、`s`、`e` 表示词、起始秒和结束秒。运行 `python scripts/captions.py words.json out/captions --start 0 --dur 10 --alpha`，在输出目录核对 `captions_green.mp4`、透明通道版 `captions_alpha.mov` 和分组时间表 `captions.json`。

### 收录与来源

[2026-12-22 · Commit 63b9d9f](https://github.com/fahniazz/shorts-studio-skills/commit/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee) · 更新 Minecraft 机制讲解方法，要求通过可见动作和物品栏变化展示机制。 GitHub 在 2026-12-30T04:01:03.692480Z 记录了 1272 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/README.md) · [skills/captions/SKILL.md](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/captions/SKILL.md) · [skills/cartoon-3d-short/templates/scripts/captions.py](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/cartoon-3d-short/templates/scripts/captions.py) · [install.mjs](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/install.mjs) · [GitHub API](https://api.github.com/repos/fahniazz/shorts-studio-skills) · [X 发现渠道 / Discovery on X](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## English

Shorts Studio Skills gives Claude Code, Codex and Gemini CLI four skills for scripting vertical shorts, rendering 3D animation with Remotion and three.js, and exporting separate word-synced caption clips.

### Features

An agent can use `cartoon-3d-short` to plan narration and shots, then use `captions` to group words by voice timing and check for overlap with the Shorts interface. Two further skills cover Minecraft scripts and story videos.

### Requirements

With Git and Node.js 20+ installed, run `node install.mjs shared` from the repository root for Codex and Gemini CLI or `node install.mjs claude` for Claude Code. Caption rendering needs Python 3, Pillow, a font and FFmpeg. For 3D production add Remotion and `@remotion/three`.

### Limitations

The installer copies only the skills. Run the caption script in a production project populated from the cartoon skill’s `templates/scripts/` directory. Upstream documents Windows and macOS examples and lists Linux as untested. Minecraft textures are supplied by the user.

### Getting started

To review the first ten seconds of narration, prepare `words.json` with `w` for each word and `s` and `e` for start and end times in seconds. Run `python scripts/captions.py words.json out/captions --start 0 --dur 10 --alpha`. Inspect the green-screen `captions_green.mp4`, transparent `captions_alpha.mov` and grouped timings in `captions.json`.

### Review and sources

[2026-12-22 · Commit 63b9d9f](https://github.com/fahniazz/shorts-studio-skills/commit/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee) · Updated Minecraft mechanics guidance to show actions and inventory evidence. GitHub recorded 1272 stars at 2026-12-30T04:01:03.692480Z, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X link records how the project was found.

[README.md](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/README.md) · [skills/captions/SKILL.md](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/captions/SKILL.md) · [skills/cartoon-3d-short/templates/scripts/captions.py](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/cartoon-3d-short/templates/scripts/captions.py) · [install.mjs](https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/install.mjs) · [GitHub API](https://api.github.com/repos/fahniazz/shorts-studio-skills) · [X 发现渠道 / Discovery on X](https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:10.358646Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "shorts-studio-skills",
    "name": "Shorts Studio Skills",
    "repository": "fahniazz/shorts-studio-skills",
    "repo_node_id": "R_kgDOVyt5wA",
    "category": "media",
    "summary": {
      "zh-CN": "Shorts Studio Skills 为 Claude Code、Codex 和 Gemini CLI 提供四个短视频制作技能，涵盖竖屏故事脚本、Remotion 与 three.js 三维动画、逐词同步字幕和独立字幕视频导出。",
      "en": "Shorts Studio Skills gives Claude Code, Codex and Gemini CLI four skills for scripting vertical shorts, rendering 3D animation with Remotion and three.js, and exporting separate word-synced caption clips."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:10.358646Z",
        "en": "2026-12-30T04:01:10.358646Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用 `cartoon-3d-short` 将故事拆成旁白和镜头，再用 `captions` 按语音时间戳分组显示字幕，检查文字是否遮挡 Shorts 界面。另两个技能分别用于 Minecraft 脚本和故事视频。",
        "en": "An agent can use `cartoon-3d-short` to plan narration and shots, then use `captions` to group words by voice timing and check for overlap with the Shorts interface. Two further skills cover Minecraft scripts and story videos."
      },
      "source_url": "https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/captions/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/fahniazz/shorts-studio-skills/commit/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee",
        "occurred_at": "2026-12-22T04:40:07Z",
        "reviewed_at": "2026-12-30T04:01:10.358646Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新 Minecraft 机制讲解方法，要求通过可见动作和物品栏变化展示机制。",
          "en": "Updated Minecraft mechanics guidance to show actions and inventory evidence."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/README.md"
      },
      {
        "title": "skills/captions/SKILL.md",
        "url": "https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/captions/SKILL.md"
      },
      {
        "title": "skills/cartoon-3d-short/templates/scripts/captions.py",
        "url": "https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/skills/cartoon-3d-short/templates/scripts/captions.py"
      },
      {
        "title": "install.mjs",
        "url": "https://github.com/fahniazz/shorts-studio-skills/blob/63b9d9f9f1d3b43b1cd6a882bb12efff76cc15ee/install.mjs"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/fahniazz/shorts-studio-skills"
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
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "vertical-short-production",
        "remotion-threejs-rendering",
        "word-synced-captions",
        "green-screen-caption-export"
      ],
      "inputs": [
        "natural-language-prompt",
        "markdown",
        "audio",
        "json-yaml",
        "video"
      ],
      "outputs": [
        "video",
        "json-yaml",
        "text"
      ],
      "platforms": [
        "windows",
        "macos"
      ],
      "callable_entrypoint": "python scripts/captions.py words.json out/captions --start 0 --dur 10 --alpha",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "fahniazz/shorts-studio-skills",
    "repo_node_id": "R_kgDOVyt5wA",
    "stargazers_count": 1272,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:03.692480Z",
    "source_url": "https://api.github.com/repos/fahniazz/shorts-studio-skills"
  }
}
```

</details>
