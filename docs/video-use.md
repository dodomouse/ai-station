# video-use

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[browser-use/video-use](https://github.com/browser-use/video-use)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 32896 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:11.278294Z |

## 中文

把几段访谈原片和剪辑要求交给 video-use，智能体会根据 ElevenLabs Scribe 的逐词时间戳挑选片段。你确认剪辑方案后，它会将选段写入 `edit/edl.json`，再渲染出 `edit/final.mp4`。

### 主要功能

智能体从 `takes_packed.md` 对比不同说法，遇到难以判断的停顿时可查看同时标有画面、波形和词语的时间线。渲染脚本逐段调色，在切点做 30 毫秒淡入淡出，最后叠加动画并烧录字幕。

### 环境要求

在 macOS 或 Linux 上准备 Python 3.10+，确保能从命令行调用 `ffmpeg` 和 `ffprobe`。在技能仓库运行 `uv sync`，按 `install.md` 注册技能，并为转写设置 `ELEVENLABS_API_KEY`。

### 使用限制

默认转写会向 ElevenLabs 发送音频。处理保密访谈前，先确认允许上传。单独调用渲染脚本时需要已有的剪辑清单，自动生成字幕还需要 `edit/transcripts/` 中的逐词转写。缺少转写的片段会跳过字幕。

### 开始使用

在素材目录启动 `claude`，提出“剪掉重复回答和长停顿，保留提问，给访谈加字幕”。确认方案并完成剪辑后，如需重新生成 `master.srt` 并烧录到成片，在技能仓库根目录用已安装依赖的 Python 运行下例，将两处路径换成实际素材路径。

```bash
python helpers/render.py /path/to/videos/edit/edl.json -o /path/to/videos/edit/final.mp4 --build-subtitles
```

### 收录与来源

[2026-12-27 · PR #251](https://github.com/browser-use/video-use/pull/251) 在近三个月内有更新，合并状态未核实。[GitHub API](https://api.github.com/repos/browser-use/video-use) 在 2026-12-30T04:21:06.316579Z 记录了 32896 Star，达到 1,000 Star 收录门槛。X 搜索仅用于发现项目。

本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/README.md) · [SKILL.md](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/SKILL.md) · [helpers/render.py](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/render.py) · [helpers/transcribe.py](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/transcribe.py) · [pyproject.toml](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/pyproject.toml) · [install.md](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/install.md) · [GitHub API](https://api.github.com/repos/browser-use/video-use) · [X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28%22video%20editor%22%20OR%20%22video%20editing%22%20OR%20ffmpeg%20OR%20timeline%29%20min_faves%3A15&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top)

## English

Give video-use a folder of interview takes and an editing brief. The agent uses word timestamps from ElevenLabs Scribe to select passages. Once you approve the plan, it records the cuts in `edit/edl.json` and renders `edit/final.mp4`.

### Features

The agent compares takes in `takes_packed.md` and can inspect a filmstrip with waveforms and word labels at ambiguous pauses. The renderer grades each segment, adds 30 ms audio fades at cuts, composites overlays and burns in subtitles last.

### Requirements

On macOS or Linux, use Python 3.10+ with `ffmpeg` and `ffprobe` on PATH. Run `uv sync` in the skill repository, register the skill as described in `install.md` and set `ELEVENLABS_API_KEY` for transcription.

### Limitations

Default transcription sends audio to ElevenLabs. Check upload permissions for confidential interviews. Standalone rendering requires an existing edit decision list (EDL). Building subtitles also requires word transcripts in `edit/transcripts/`. Segments without transcripts are left uncaptioned.

### Getting started

Launch `claude` in the footage folder and ask “Remove repeated answers and long pauses, keep the questions and caption the interview.” Approve the plan. To rebuild `master.srt` and burn it into the edited video, run this from the skill repository root in the prepared Python environment, replacing both footage paths.

```bash
python helpers/render.py /path/to/videos/edit/edl.json -o /path/to/videos/edit/final.mp4 --build-subtitles
```

### Review and sources

GitHub recorded an update to [2026-12-27 · PR #251](https://github.com/browser-use/video-use/pull/251) within the three-month review window. Merge status was not checked. The [GitHub API](https://api.github.com/repos/browser-use/video-use) snapshot at 2026-12-30T04:21:06.316579Z recorded 32896 stars, meeting the 1,000-star threshold. X searches served only as discovery sources.

This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/README.md) · [SKILL.md](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/SKILL.md) · [helpers/render.py](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/render.py) · [helpers/transcribe.py](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/transcribe.py) · [pyproject.toml](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/pyproject.toml) · [install.md](https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/install.md) · [GitHub API](https://api.github.com/repos/browser-use/video-use) · [X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28%22video%20editor%22%20OR%20%22video%20editing%22%20OR%20ffmpeg%20OR%20timeline%29%20min_faves%3A15&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:11.278294Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "video-use",
    "name": "video-use",
    "repository": "browser-use/video-use",
    "repo_node_id": "R_kgDOSAP_Zw",
    "category": "media",
    "summary": {
      "zh-CN": "面向 Claude Code 和 Codex 的视频剪辑技能，按逐词转写去掉口头禅、重录和停顿，用 Python 与 FFmpeg 将剪辑清单渲染为带字幕的 MP4。",
      "en": "Video editing skill for Claude Code and Codex that cuts fillers, retakes and pauses using word timestamps, then renders the edit list to a captioned MP4 with Python and FFmpeg."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:11.278294Z",
        "en": "2026-12-30T04:21:11.278294Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把几段访谈原片和剪辑要求交给 video-use，智能体会根据 ElevenLabs Scribe 的逐词时间戳挑选片段。你确认剪辑方案后，它会将选段写入 `edit/edl.json`，再渲染出 `edit/final.mp4`。",
        "en": "Give video-use a folder of interview takes and an editing brief. The agent uses word timestamps from ElevenLabs Scribe to select passages. Once you approve the plan, it records the cuts in `edit/edl.json` and renders `edit/final.mp4`."
      },
      "source_url": "https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "occurred_at": "2026-12-27T03:38:10Z",
        "url": "https://github.com/browser-use/video-use/pull/251",
        "detail": "updatedAt",
        "reviewed_at": "2026-12-30T04:21:11.278294Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 PR #251 更新时间为 2026-12-27T03:38:10Z，在评估日前三个月内。仅据此确认活动，未核实合并状态。",
          "en": "GitHub recorded an update to PR #251 at 2026-12-27T03:38:10Z, within the three-month review window. Merge status was not assessed."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/README.md"
      },
      {
        "title": "SKILL.md",
        "url": "https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/SKILL.md"
      },
      {
        "title": "helpers/render.py",
        "url": "https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/render.py"
      },
      {
        "title": "helpers/transcribe.py",
        "url": "https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/helpers/transcribe.py"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/pyproject.toml"
      },
      {
        "title": "install.md",
        "url": "https://github.com/browser-use/video-use/blob/43cfc566833548093455c9d4a46bd69913b7e552/install.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/browser-use/video-use"
      },
      {
        "title": "X 发现渠道 / Discovery on X 1",
        "url": "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 2",
        "url": "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 3",
        "url": "https://x.com/search?q=github.com%20%28%22video%20editor%22%20OR%20%22video%20editing%22%20OR%20ffmpeg%20OR%20timeline%29%20min_faves%3A15&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 4",
        "url": "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22video%20editor%22%20OR%20%22video%20editing%22%20OR%20ffmpeg%20OR%20timeline%29%20min_faves%3A15&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "transcript-based-video-editing",
        "silence-removal",
        "filler-word-removal",
        "subtitle-burn-in",
        "color-grading",
        "animation-overlays"
      ],
      "inputs": [
        "video",
        "natural-language-prompt",
        "json-yaml",
        "subtitle-srt"
      ],
      "outputs": [
        "video",
        "markdown",
        "json-yaml",
        "subtitle-srt"
      ],
      "platforms": [
        "macos",
        "linux"
      ],
      "callable_entrypoint": "python helpers/render.py /path/to/videos/edit/edl.json -o /path/to/videos/edit/final.mp4 --build-subtitles",
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "browser-use/video-use",
    "repo_node_id": "R_kgDOSAP_Zw",
    "stargazers_count": 32896,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:06.316579Z",
    "source_url": "https://api.github.com/repos/browser-use/video-use"
  }
}
```

</details>
