# OpenMontage

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 91919 |
| 评估时间 / Evaluated at | 2026-12-30T04:20:55.530873Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:46.660602Z |

## 中文

OpenMontage 让编程智能体按自然语言要求编写脚本、制作动画、配音和剪辑视频，也提供将 JSON 分镜渲染为 H.264 MP4 的 Remotion 命令行示例。

例如，给出“用 60 秒动画解释神经网络如何学习”的要求，智能体可把解说词拆成镜头，安排旁白和字幕，再合成解说视频。

### 主要功能

可根据参考视频或本地片段规划镜头，用 Remotion 制作标题、数字卡片和动态图表，用 Piper 合成旁白，再由 FFmpeg 混音、压制字幕。

### 环境要求

自行部署需要 Python 3.10+、FFmpeg 和 Node.js（仓库指定 22.23.4）。确保能找到 npm 和 npx。在项目根目录运行 `make setup`，用 Codex 等编程助手打开项目后输入制作要求。

### 使用限制

演示脚本只读取预置的 Remotion JSON，要求 `cuts` 至少有一项。它无需 API 密钥，首次安装缺失的依赖可能需要联网。完整制作流程可按所选云服务在 `.env` 中配置密钥。

### 开始使用

在项目根目录运行 `python render_demo.py world-in-numbers`。脚本读取 `remotion-composer/public/demo-props/world-in-numbers.json`，将标题、统计卡片和图表依次渲染到 `projects/demos/renders/world-in-numbers.mp4`。可对照输入中的 `in_seconds` 和 `out_seconds`，检查城市柱状图是否在第 7.5 到 13 秒出现。

### 收录与来源

[2026-12-24 · Commit cdf36a0](https://github.com/OpenMontageInc/OpenMontage/commit/cdf36a075870201b164c1d865c00dbf7243c9ac0) · 调整 `edit_decisions` 的校验规则，允许传入 Explainer 场景参数。 [GitHub API](https://api.github.com/repos/OpenMontageInc/OpenMontage) 在 2026-12-30T04:20:46.660602Z 记录了 91919 Star，达到总量 1,000 的门槛。

本次为文档复核，未安装或运行上游项目。X 搜索链接仅用于记录发现渠道。

[README.md](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/README.md) · [render_demo.py](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/render_demo.py) · [world-in-numbers.json](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/remotion-composer/public/demo-props/world-in-numbers.json) · [setup.py](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/setup.py) · [render-demo.sh](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/render-demo.sh)

## English

OpenMontage gives coding agents tools to turn prompts into scripts, animation, narration and edited video. Its Remotion CLI demo renders JSON scene descriptions to H.264 MP4.

Given a brief for a 60-second animation on how neural networks learn, an agent can divide the script into shots, time the voiceover and captions, and render the explainer.

### Features

Plan shots from a reference video or local clip, animate titles, statistics and charts in Remotion, synthesize narration with Piper, and mix audio and burn in subtitles with FFmpeg.

### Requirements

Self-hosting uses Python 3.10+, FFmpeg and Node.js (the repository pins 22.23.4). Make npm and npx available on PATH. Run `make setup` at the repository root and open the project in a coding assistant such as Codex to submit a brief.

### Limitations

The demo script accepts bundled Remotion JSON with at least one item in `cuts`. It needs no API key, though installing missing dependencies may require network access. Configure keys in `.env` for any cloud providers you select for production.

### Getting started

Run `python render_demo.py world-in-numbers` at the repository root. It reads `remotion-composer/public/demo-props/world-in-numbers.json` and renders the title, statistics and charts to `projects/demos/renders/world-in-numbers.mp4`. Compare the city bar chart with its `in_seconds` and `out_seconds` values. It should appear from 7.5 to 13 seconds.

### Review and sources

[2026-12-24 · Commit cdf36a0](https://github.com/OpenMontageInc/OpenMontage/commit/cdf36a075870201b164c1d865c00dbf7243c9ac0) · Updated the `edit_decisions` schema to accept Explainer scene properties. The [GitHub API](https://api.github.com/repos/OpenMontageInc/OpenMontage) snapshot at 2026-12-30T04:20:46.660602Z recorded 91919 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. X search links record discovery only.

[README.md](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/README.md) · [render_demo.py](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/render_demo.py) · [world-in-numbers.json](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/remotion-composer/public/demo-props/world-in-numbers.json) · [setup.py](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/setup.py) · [render-demo.sh](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/render-demo.sh)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:20:55.530873Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openmontage",
    "name": "OpenMontage",
    "repository": "OpenMontageInc/OpenMontage",
    "repo_node_id": "R_kgDORz_BDQ",
    "category": "media",
    "summary": {
      "zh-CN": "OpenMontage 让编程智能体按自然语言要求编写脚本、制作动画、配音和剪辑视频，也提供将 JSON 分镜渲染为 H.264 MP4 的 Remotion 命令行示例。",
      "en": "OpenMontage gives coding agents tools to turn prompts into scripts, animation, narration and edited video. Its Remotion CLI demo renders JSON scene descriptions to H.264 MP4."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:20:55.530873Z",
        "en": "2026-12-30T04:20:55.530873Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "例如，给出“用 60 秒动画解释神经网络如何学习”的要求，智能体可把解说词拆成镜头，安排旁白和字幕，再合成解说视频。",
        "en": "Given a brief for a 60-second animation on how neural networks learn, an agent can divide the script into shots, time the voiceover and captions, and render the explainer."
      },
      "source_url": "https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/OpenMontageInc/OpenMontage/commit/cdf36a075870201b164c1d865c00dbf7243c9ac0",
        "occurred_at": "2026-12-24T17:43:11Z",
        "reviewed_at": "2026-12-30T04:20:55.530873Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "调整 `edit_decisions` 的校验规则，允许传入 Explainer 场景参数。",
          "en": "Updated the `edit_decisions` schema to accept Explainer scene properties."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/README.md"
      },
      {
        "title": "render_demo.py",
        "url": "https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/render_demo.py"
      },
      {
        "title": "world-in-numbers.json",
        "url": "https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/remotion-composer/public/demo-props/world-in-numbers.json"
      },
      {
        "title": "setup.py",
        "url": "https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/setup.py"
      },
      {
        "title": "render-demo.sh",
        "url": "https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/render-demo.sh"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/OpenMontageInc/OpenMontage"
      },
      {
        "title": "X 发现源 / X discovery 1",
        "url": "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / X discovery 2",
        "url": "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / X discovery 3",
        "url": "https://x.com/search?q=github.com%20%28%22video%20editor%22%20OR%20%22video%20editing%22%20OR%20ffmpeg%20OR%20timeline%29%20min_faves%3A15&src=typed_query&f=top"
      },
      {
        "title": "X 发现源 / X discovery 4",
        "url": "https://x.com/search?q=github.com%20%28%22motion%20graphics%22%20OR%20animation%20OR%20lottie%20OR%20pixijs%20OR%20gsap%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28video%20generation%20OR%20text-to-video%20OR%20image-to-video%29%20min_faves%3A5&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22video%20editor%22%20OR%20%22video%20editing%22%20OR%20ffmpeg%20OR%20timeline%29%20min_faves%3A15&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22motion%20graphics%22%20OR%20animation%20OR%20lottie%20OR%20pixijs%20OR%20gsap%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "agent-skill",
        "cli",
        "desktop-app"
      ],
      "capabilities": [
        "prompt-to-video",
        "explainer-script-generation",
        "remotion-motion-graphics",
        "voiceover-and-subtitle-timing",
        "ffmpeg-video-composition"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml",
        "video",
        "url-webpage"
      ],
      "outputs": [
        "video",
        "text",
        "audio"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "python render_demo.py world-in-numbers",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "OpenMontageInc/OpenMontage",
    "repo_node_id": "R_kgDORz_BDQ",
    "stargazers_count": 91919,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:46.660602Z",
    "source_url": "https://api.github.com/repos/OpenMontageInc/OpenMontage"
  }
}
```

</details>
