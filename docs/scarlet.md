# Scarlet

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Forward-Future/scarlet](https://github.com/Forward-Future/scarlet)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2259 |
| 评估时间 / Evaluated at | 2026-12-31T02:01:14Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T01:59:11Z |

## 中文

### 主要功能

用 AI 剪辑访谈和口播，剪掉停顿、口误和重复录制的片段，逐处对照原片后导出视频或字幕。

[对白剪辑技能](https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/skills/dialogue-pass/SKILL.md)会比较同一句话的多次录音，剪去说到一半又重来的部分。可在转录稿中搜索一句话，跳到对应画面，再逐处保留、修改或撤销剪辑。导出时可选整片或指定区间，支持 MP4、SRT 和 WebVTT。

### 环境要求

[桌面版](https://github.com/Forward-Future/scarlet/releases/latest)提供 macOS、Windows 和 Ubuntu 安装包。处理自己的素材时，在 **Settings → Providers** 选择支持工具调用的模型，可使用已登录的 Codex 或 Claude Code。从源码构建[无界面引擎](https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/docs/headless.md)需要 Node.js 22 或 24、仓库指定版本的 pnpm，以及可从命令行调用的 FFmpeg 和 FFprobe。

### 使用限制

默认在本机转录。根据[项目说明](https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/README.md)，选用外部模型时，服务商可能收到提示词、转录片段、音视频或参考图。剪辑访谈时应复听前后两句，确认保留了会改变原意的限定条件。

### 开始使用

1. 选择 **Try a sample project**，无需登录即可对比示例中的剪辑。处理自己的视频时，选择 **Edit my own footage** 并导入素材。
2. 连接模型，在消息框输入 `/dialogue-pass`，要求保留完整回答并删掉重复开头。
3. 开启 **Settings → General → Review bar**，点击红点对比前后画面。确认剪辑后从 **⋯ → Export** 导出 MP4。

### 收录与来源

来自 [@SixteeN_E16 的帖子第 16 项](https://x.com/SixteeN_E16/status/2138155213769109722)。[GitHub API](https://api.github.com/repos/Forward-Future/scarlet) 在 2026-12-31T01:59:11Z 记录了 2,259 Star，达到 1,000 Star 门槛。[2026-12-30 的提交](https://github.com/Forward-Future/scarlet/commit/7bdcc2273e1620abc0c8c779af5b74722e5533a3)在近三个日历月内。该提交合并了对待审核片段播放和画面边缘残帧的修复。 本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Edit interviews and talking-head videos with AI, trim pauses and retakes, then compare each cut with the original before exporting video or captions.

The [dialogue skill](https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/skills/dialogue-pass/SKILL.md) compares repeated takes and trims abandoned starts. Search the transcript to jump to a line, then keep, revise or reject individual cuts. Export the full timeline or a selected range as MP4, SRT or WebVTT.

### Requirements

[Desktop builds](https://github.com/Forward-Future/scarlet/releases/latest) are available for macOS, Windows and Ubuntu. For AI edits, select a model that supports tool calls under **Settings → Providers**. A signed-in Codex or Claude Code account works. Building the [headless engine](https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/docs/headless.md) from source requires Node.js 22 or 24, the pinned pnpm version, and FFmpeg and FFprobe on `PATH`.

### Limitations

Transcription runs locally by default. The [project guide](https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/README.md) explains that external providers may receive prompts, transcript excerpts, audio, video or reference images. Listen on both sides of an interview cut to catch missing qualifications that change the speaker’s meaning.

### Getting started

1. Choose **Try a sample project** to compare cuts without signing in. For your own recording, choose **Edit my own footage** and import the file.
2. Connect a model and enter `/dialogue-pass` in the message box. Ask it to remove repeated starts while keeping complete answers.
3. Enable **Settings → General → Review bar** and select a red dot to compare the two versions. Review the cuts, then choose **⋯ → Export** to save an MP4.

### Review and sources

Listed as [item 16 in @SixteeN_E16’s post](https://x.com/SixteeN_E16/status/2138155213769109722). The [GitHub API](https://api.github.com/repos/Forward-Future/scarlet) reported 2,259 stars at 2026-12-31T01:59:11Z, meeting the 1,000-star threshold. The [commit on 2026-12-30](https://github.com/Forward-Future/scarlet/commit/7bdcc2273e1620abc0c8c779af5b74722e5533a3) falls within the three-month review window. This merge fixed how requested moments open for review and cleared stale frames along the viewer edge. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T02:01:14Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "scarlet",
    "name": "Scarlet",
    "repository": "Forward-Future/scarlet",
    "repo_node_id": "R_kgDOVtYWtg",
    "category": "media",
    "summary": {
      "zh-CN": "用 AI 剪辑访谈和口播，剪掉停顿、口误和重复录制的片段，逐处对照原片后导出视频或字幕。",
      "en": "Edit interviews and talking-head videos with AI, trim pauses and retakes, then compare each cut with the original before exporting video or captions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T02:01:14Z",
        "en": "2026-12-31T02:01:14Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用 /dialogue-pass 根据对白筛选重录片段，用户复核时间线后可导出 MP4。",
        "en": "The /dialogue-pass skill identifies redundant takes in dialogue and edits the timeline for review and MP4 export."
      },
      "source_url": "https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/skills/dialogue-pass/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Forward-Future/scarlet/commit/7bdcc2273e1620abc0c8c779af5b74722e5533a3",
        "occurred_at": "2026-12-30T23:03:41Z",
        "reviewed_at": "2026-12-31T02:01:14Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交合并了对待审核片段播放和画面边缘残帧的修复。",
          "en": "This merge fixed how requested moments open for review and cleared stale frames along the viewer edge."
        }
      }
    ],
    "sources": [
      {
        "title": "桌面操作与导出 / Desktop workflow and export",
        "url": "https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/README.md"
      },
      {
        "title": "对白剪辑 / Dialogue editing",
        "url": "https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/skills/dialogue-pass/SKILL.md"
      },
      {
        "title": "命令行引擎 / Headless engine",
        "url": "https://github.com/Forward-Future/scarlet/blob/7bdcc2273e1620abc0c8c779af5b74722e5533a3/docs/headless.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Forward-Future/scarlet"
      },
      {
        "title": "发现来源 / Discovery · @SixteeN_E16 #16",
        "url": "https://x.com/SixteeN_E16/status/2138155213769109722"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "desktop-app",
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "video-editing",
        "dialogue-editing",
        "retake-removal",
        "silence-trimming",
        "timeline-editing",
        "caption-export"
      ],
      "inputs": [
        "video",
        "audio",
        "natural-language-prompt",
        "image",
        "subtitle-srt"
      ],
      "outputs": [
        "video",
        "subtitle-srt"
      ],
      "platforms": [
        "macos",
        "windows",
        "linux"
      ],
      "callable_entrypoint": "/dialogue-pass",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Forward-Future/scarlet",
    "stargazers_count": 2259,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Forward-Future/scarlet",
    "repo_node_id": "R_kgDOVtYWtg",
    "last_success_at": "2026-12-31T01:59:11Z"
  }
}
```

</details>
