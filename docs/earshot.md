# earshot

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Leonxlnx/earshot](https://github.com/Leonxlnx/earshot)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6053 |
| 评估时间 / Evaluated at | 2026-11-29T16:00:57.665822Z |

## 中文

earshot 为听不到声音的编码 Agent 生成音效。Agent 用自然语言描述想要的音效，earshot 从 922 个设计中选出最匹配的一个，并重新渲染出一段新的音频；若目录里没有对应音效，则用 earshot build 从录制的声音部件拼装，并用内置聆听模型评估契合度。它也能聆听任意音频文件，用文字和数字加以描述。

它为 Claude Code 一类编写界面、游戏和影片代码的 Agent 及使用者设计，运行在用户本机 CPU 上，提供命令行、Python 包、MCP 服务与 Claude Code 插件四种入口。

### 主要功能

- earshot make：从 922 个设计（384 个 families）中按文字描述匹配并渲染音效，其中 309 个由 692 段公有领域录音学习而来，仓库不含音频文件，声音全部由代码生成。
- earshot build：用录制的部件拼装目录中没有的音效，以 JSON recipe 描述排布，并用聆听模型听后调优；附带 99 个 recipe。
- 聆听能力：描述文件音色、与描述的契合度、长录音中的最佳片段、是否像实录，以及逐秒的音轨说明。
- 影视声音工具：252 个以代码存储的音效库、影视声音套件、按聆听写合成代码的 forge，以及把录音转成代码的 fit。
- 提供 20 个工具的 MCP 服务、含两个命令的 Claude Code 插件，以及两个 Agent skill。

### 环境要求

- Python 3.10 及以上，仅 CPU，不需要显卡。
- 基础安装约 350 MB，不含模型，生成音效时不下载任何内容；写出 ogg、mp3、m4a、webm 或读取视频时才需要 PATH 上的 ffmpeg（wav、flac 不需要）。
- 聆听类功能需额外依赖：listen 额外项约下载 1.1 GB、落盘约 2.2 GB，首次使用时下载 CLAP 与 AST 两个固定版本模型；另有 mcp、measure、images、llm、all 等额外项。
- 可从 GitHub 安装：pip install "earshot @ git+https://github.com/Leonxlnx/earshot"；Agent skill 用 npx skills add Leonxlnx/earshot。

### 使用限制

- PyPI 上的 earshot 名称属于另一个项目，必须从 GitHub 安装。
- 基础安装不含聆听模型；describe、match 与 build 的聆听评估需安装 listen 额外项并下载模型，离线场景需预先缓存。
- 仅 CPU 运行；部分音频格式与视频读取依赖 ffmpeg。
- 无法识别的描述词会明确提示 not understood；除德语通过常见词表映射外，其它语言要求用英文描述。

### 开始使用

1. 按安装说明从 GitHub 安装，运行 earshot make "a soft success sound" -o success.wav 验证首个音效。
2. 需要 Agent 接入时安装 mcp 与 listen 额外项，用 earshot doctor --fetch 预先下载聆听模型，并通过 MCP 服务或 Claude Code 插件调用。
3. 目录里没有的音效用 earshot build，以 --part 指定部件文字描述，生成 x.wav 与 x.recipe.json。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-11-29T16:00:57.665822Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-11-20 · commit](https://github.com/Leonxlnx/earshot/commit/7a7f7c5c70d4a763a1eca4b3666af7c77e313f97)，release: 1.0.0 (#51)。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为准入条件。

- [Official README](https://github.com/Leonxlnx/earshot/blob/main/README.md)
- [earshot site](https://leonxlnx.github.io/earshot-site/)

## English

earshot makes sound effects for a coding agent that cannot hear them. The agent asks in words; earshot picks the closest of 922 designs and renders a new take. When the catalogue has no such sound, earshot build assembles it from recorded parts and uses a built-in listening model to judge the fit. It can also listen to any sound file and describe it in words and numbers.

It is made for agents such as Claude Code that write the code of interfaces, games and films, and for the people working with them. It runs on the user's own CPU as a CLI, Python package, MCP server and Claude Code plugin.

### Features

- earshot make matches a plain-language request against 922 designs in 384 families and renders a new take; 309 are learned from 692 public-domain recordings, with no audio files in the repo and every sound rendered by code.
- earshot build assembles sounds the catalogue lacks from recorded parts described as a JSON recipe, then listens and tunes with the listening model; 99 recipes ship.
- Listening: describe a file, how well it fits a description, the best moment in a long recording, whether it sounds recorded, and a second-by-second soundtrack account.
- Film sound: a bank of 252 code-stored effects, film kits, forge which writes synthesis code by listening, and fit which turns a recording into code.
- An MCP server with 20 tools, a Claude Code plugin with two commands, and two agent skills.

### Requirements

- Python 3.10 or newer, CPU only, no GPU.
- Base install about 350 MB with no model; making a sound downloads nothing. ffmpeg on PATH is only needed for ogg, mp3, m4a, webm or reading video; wav and flac need none.
- Listening needs extras: listen downloads about 1.1 GB and uses about 2.2 GB on disk for the pinned CLAP and AST models on first use; mcp, measure, images, llm and all extras are also available.
- Install from GitHub: pip install "earshot @ git+https://github.com/Leonxlnx/earshot"; add the agent skill with npx skills add Leonxlnx/earshot.

### Limitations

- The name earshot on PyPI belongs to another project; install from GitHub.
- The base install has no listening model; describe, match and build listening need the listen extra and a model download, which must be cached for offline use.
- CPU only; ffmpeg is required for some formats and video reading.
- Unrecognized words are reported as not understood; besides German via a word table, other languages are asked to be written in English.

### Getting started

1. Install from GitHub per the install instructions, then run earshot make "a soft success sound" -o success.wav to verify the first sound.
2. For agent access install the mcp and listen extras, run earshot doctor --fetch to pre-download the listening models, and call it via the MCP server or Claude Code plugin.
3. For sounds the catalogue lacks use earshot build with --part descriptions, producing x.wav and x.recipe.json.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-11-29T16:00:57.665822Z meets the total-Star threshold of 1,000.

Recent activity: 2026-11-20 commit release: 1.0.0 (#51).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/Leonxlnx/earshot/blob/main/README.md)
- [earshot site](https://leonxlnx.github.io/earshot-site/)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/Leonxlnx/earshot/commit/7a7f7c5c70d4a763a1eca4b3666af7c77e313f97) (2026-11-20T21:32:54Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538738&idx=1&sn=b16e91824ec21c44e2fa753ab02f2557&chksm=f9a28bfbced502ed9f5a0b669b3f85cd5477c172b92703b2b0d97da2d16c7b533519a5e62446)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-29T16:00:57.665822Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "earshot",
    "name": "earshot",
    "repository": "Leonxlnx/earshot",
    "repo_node_id": "R_kgDOVKgi0A",
    "category": "media",
    "summary": {
      "zh-CN": "面向编码智能体的纯 CPU 音效合成与音频描述工具，提供 earshot CLI、Python 包、MCP 服务、Claude Code 插件与技能。",
      "en": "CPU-only sound-effect synthesizer and audio listener for coding agents, providing the earshot CLI, Python package, 20-tool MCP server, Claude Code plugin, and agent skills."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-29T16:00:57.665822Z",
        "en": "2026-11-29T16:00:57.665822Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为编码 Agent 用自然语言生成音效的开源工具，提供 MCP 服务、Claude Code 插件与 Agent skill。",
        "en": "Open-source tool that renders sound effects for coding agents from plain-language requests, with an MCP server, Claude Code plugin and agent skills."
      },
      "source_url": "https://github.com/Leonxlnx/earshot/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Leonxlnx/earshot/commit/7a7f7c5c70d4a763a1eca4b3666af7c77e313f97",
        "occurred_at": "2026-11-20T21:32:54Z",
        "reviewed_at": "2026-11-29T16:00:57.665822Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/Leonxlnx/earshot/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538738&idx=1&sn=b16e91824ec21c44e2fa753ab02f2557&chksm=f9a28bfbced502ed9f5a0b669b3f85cd5477c172b92703b2b0d97da2d16c7b533519a5e62446"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "cli",
        "python-sdk",
        "mcp-server",
        "agent-skill",
        "ide-plugin"
      ],
      "capabilities": [
        "sound-effect-synthesis",
        "procedural-audio-rendering",
        "audio-description",
        "audio-prompt-matching",
        "recipe-based-foley-assembly"
      ],
      "inputs": [
        "natural-language-prompt",
        "audio",
        "json-yaml"
      ],
      "outputs": [
        "audio",
        "json-yaml",
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "earshot make \"a soft success sound\" -o success.wav",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Leonxlnx/earshot",
    "repo_node_id": "R_kgDOVKgi0A",
    "stargazers_count": 6053,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-11-29T16:00:57.665822Z",
    "source_url": "https://api.github.com/repos/Leonxlnx/earshot"
  }
}
```

</details>
