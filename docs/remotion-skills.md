# Remotion Agent Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[remotion-dev/skills](https://github.com/remotion-dev/skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 10594 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530847Z |

## 中文

在编程智能体中用 /remotion-create 把文字描述或视频素材编排成 React 合成，添加字幕后可用 /remotion-render 导出视频、静帧或可编辑时间线。

例如，让智能体按文件名排列一组短片，用 `/remotion-captions` 加字幕，再通过 `/remotion-studio` 预览。若要交给剪辑师继续调整，可以导出 OpenTimelineIO 时间线。

### 开始使用

在已有 Remotion 项目中运行 `npx remotion skills add`。在支持这些技能的智能体中输入 `/remotion-create 按文件名顺序把 Downloads 中的视频放到时间线上`。预览后用 `/remotion-render` 指定要导出的合成。

[使用说明](https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/README.md) · [固定版本的 skills/remotion-render/SKILL.md](https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/skills/remotion-render/SKILL.md) · [依赖清单](https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/package.json)

### 环境与限制

新建项目需要 Node.js 和 Git。技能负责指导智能体写代码，实际渲染由 Remotion 及其配套浏览器完成。批处理时可先用 `npx remotion compositions` 查合成 ID，避免渲染时弹出交互选择。

### 收录依据

这些技能给编程智能体提供了从创建合成、编排素材到导出成片的可复用步骤。

[GitHub 快照来源](https://api.github.com/repos/remotion-dev/skills)记录了 10,594 星，达到 1,000 星门槛。[2026-12-28 提交](https://github.com/remotion-dev/skills/commit/f5a5c35113cc558a1cadb5c2c1201adbdba368e3)更新了模板。

本次为文档复核，未安装或运行上游项目。

## English

Use /remotion-create in a coding agent to arrange a brief or video clips into a React composition, add captions and export video, stills or an editable timeline with /remotion-render.

For example, ask the agent to sequence clips by filename, add subtitles with `/remotion-captions` and preview the result with `/remotion-studio`. Export an OpenTimelineIO timeline for another editor to refine.

### Getting started

Run `npx remotion skills add` in a Remotion project. In a compatible agent, try `/remotion-create Put the videos in my Downloads folder on a timeline in filename order.` Preview the result and tell `/remotion-render` which composition to export.

[README](https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/README.md) · [Pinned skills/remotion-render/SKILL.md](https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/skills/remotion-render/SKILL.md) · [Dependencies](https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/package.json)

### Requirements and limits

Scaffolding requires Node.js and Git. The skills guide the agent as it writes code. Remotion renders the composition with its bundled browser. For batch jobs, use `npx remotion compositions` to find the ID and pass it to the renderer to avoid an interactive prompt.

### Review and sources

The skills give coding agents reusable instructions for creating compositions, arranging media and rendering deliverables.

The [GitHub snapshot](https://api.github.com/repos/remotion-dev/skills) recorded 10,594 stars, meeting the 1,000-star threshold. [Commit on 2026-12-28](https://github.com/remotion-dev/skills/commit/f5a5c35113cc558a1cadb5c2c1201adbdba368e3) — The change updated the template.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530847Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "remotion-skills",
    "name": "Remotion Agent Skills",
    "repository": "remotion-dev/skills",
    "repo_node_id": "R_kgDOQ8srOw",
    "category": "media",
    "summary": {
      "zh-CN": "在编程智能体中用 /remotion-create 把文字描述或视频素材编排成 React 合成，添加字幕后可用 /remotion-render 导出视频、静帧或可编辑时间线。",
      "en": "Use /remotion-create in a coding agent to arrange a brief or video clips into a React composition, add captions and export video, stills or an editable timeline with /remotion-render."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530847Z",
        "en": "2026-12-30T04:20:55.530847Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "这些技能给编程智能体提供了从创建合成、编排素材到导出成片的可复用步骤。",
        "en": "The skills give coding agents reusable instructions for creating compositions, arranging media and rendering deliverables."
      },
      "source_url": "https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-28T09:48:51Z",
        "url": "https://github.com/remotion-dev/skills/commit/f5a5c35113cc558a1cadb5c2c1201adbdba368e3",
        "reviewed_at": "2026-12-30T04:20:55.530847Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新了模板。",
          "en": "The change updated the template."
        }
      }
    ],
    "sources": [
      {
        "title": "skills/remotion-render/SKILL.md",
        "url": "https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/skills/remotion-render/SKILL.md"
      },
      {
        "title": "README.md",
        "url": "https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/package.json"
      },
      {
        "title": "skills/remotion-create/SKILL.md",
        "url": "https://github.com/remotion-dev/skills/blob/f5a5c35113cc558a1cadb5c2c1201adbdba368e3/skills/remotion-create/SKILL.md"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/remotion-dev/skills"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "video",
        "voice",
        "3d"
      ],
      "x_sources": [
        "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top",
        "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "video-composition",
        "captioning",
        "video-rendering",
        "timeline-export"
      ],
      "inputs": [
        "natural-language-prompt",
        "video",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx remotion skills add",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "remotion-dev/skills",
    "repo_node_id": "R_kgDOQ8srOw",
    "stargazers_count": 10594,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/remotion-dev/skills"
  }
}
```

</details>
