# NeonClipping

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[iamajmeena/neonclipping](https://github.com/iamajmeena/neonclipping)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3911 |
| 评估时间 / Evaluated at | 2026-12-31T02:01:14Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T01:59:11Z |

## 中文

### 主要功能

从长视频或直播回放中挑选高光切片，按语句调整起止点，批量导出带字幕的竖屏短视频。

[快速模式](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/README.md)先根据响度突变和人声变化定位候选片段，再用 YouTube 字幕或本地 Whisper 转录稿确定句子边界。可用 Ollama 给片段打分、拟标题，也可直接按音频和运动信号选段。支持将字幕压入 9∶16 的 MP4，或另存 SRT、WebVTT 字幕。

### 环境要求

准备 Python 3.10–3.13，将 FFmpeg 加入 `PATH`。支持 Windows、macOS 和 Linux。可用 CPU 处理，NVIDIA GPU 可加速转录和编码。通过 MCP 调用还需安装 uv，并保持本地应用运行。

### 使用限制

快速模式可能漏掉安静的画面变化。深度模式会下载完整视频分析运动和镜头切换，耗时和磁盘占用都更高。没有现成字幕时，CPU 转录可能较慢。启用云端模型评分会将候选片段的转录文本发给服务商。

### 开始使用

1. 下载仓库，在根目录运行 [`./run.ps1`](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/run.ps1)（Windows）或 [`./run.sh`](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/run.sh)（macOS、Linux）。首次启动会创建虚拟环境并安装依赖。
2. 打开本地页面（默认 `http://127.0.0.1:8770`），粘贴视频链接，选择 **Make clips**。在 **My clips** 中检查开头是否缺字、字幕是否对齐，再保存 MP4。
3. 如需接入智能体，在 MCP 客户端配置 [`uv run --script /绝对路径/neon_mcp.py`](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/neon_mcp.py)，替换为实际路径。用 `create_clips` 提交链接，用 `batch_status` 查询任务。通过 `list_clips` 获取成片 ID 后调用 `download_clip`。若应用使用其他端口，在客户端设置相同的 `NEONCLIPPING_PORT`。

### 收录与来源

来自 [@SixteeN_E16 的帖子第 19 项](https://x.com/SixteeN_E16/status/2138155213769109722)。[GitHub API](https://api.github.com/repos/iamajmeena/neonclipping) 在 2026-12-31T01:59:11Z 记录了 3,911 Star，达到 1,000 Star 门槛。[2026-12-06 的提交](https://github.com/iamajmeena/neonclipping/commit/e9732583995c924378c3e64bcd3567e19e0bfdf2)在近三个日历月内。该提交更新了网站上英文和印地语指南的 PDF 链接。 本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Find highlight clips in long videos or stream recordings, trim at sentence boundaries and export captioned vertical videos in batches.

[Fast mode](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/README.md) detects changes in loudness and speech, then uses YouTube captions or a local Whisper transcript to locate sentence boundaries. Ollama can rank candidates and suggest titles. Without a language model, selection uses audio and motion scores. Burn captions into a 9:16 MP4 or save separate SRT or WebVTT files.

### Requirements

Use Python 3.10–3.13 and put FFmpeg on `PATH` on Windows, macOS or Linux. CPU processing works. An NVIDIA GPU can accelerate transcription and encoding. MCP clients also need uv and a running local app.

### Limitations

Fast mode can miss quiet visual events. Deep mode downloads the entire video to analyze motion and scene cuts, increasing processing time and disk usage. CPU transcription can be slow when captions are unavailable. Cloud scoring sends candidate transcript text to the selected provider.

### Getting started

1. Download the repository. From its root, run [`./run.ps1`](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/run.ps1) on Windows or [`./run.sh`](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/run.sh) on macOS or Linux. The first launch creates a virtual environment and installs dependencies.
2. Open the local page (default `http://127.0.0.1:8770`), paste a video URL and choose **Make clips**. Review the opening words and caption timing in **My clips** before saving the MP4.
3. For agent access, configure the MCP client to run [`uv run --script /absolute/path/to/neon_mcp.py`](https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/neon_mcp.py) with the actual path. Submit the URL with `create_clips`, poll `batch_status`, then pass a clip ID from `list_clips` to `download_clip`. If the app uses a different port, set `NEONCLIPPING_PORT` to match in the client.

### Review and sources

Listed as [item 19 in @SixteeN_E16’s post](https://x.com/SixteeN_E16/status/2138155213769109722). The [GitHub API](https://api.github.com/repos/iamajmeena/neonclipping) reported 3,911 stars at 2026-12-31T01:59:11Z, meeting the 1,000-star threshold. The [commit on 2026-12-06](https://github.com/iamajmeena/neonclipping/commit/e9732583995c924378c3e64bcd3567e19e0bfdf2) falls within the three-month review window. This commit updated the website links to the English and Hindi PDF guides. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "neonclipping",
    "name": "NeonClipping",
    "repository": "iamajmeena/neonclipping",
    "repo_node_id": "R_kgDOV0JOrQ",
    "category": "media",
    "summary": {
      "zh-CN": "从长视频或直播回放中挑选高光切片，按语句调整起止点，批量导出带字幕的竖屏短视频。",
      "en": "Find highlight clips in long videos or stream recordings, trim at sentence boundaries and export captioned vertical videos in batches."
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
        "zh-CN": "智能体可通过本地 MCP 接口提交视频链接、检查切片进度并下载 MP4 成片。",
        "en": "Agents can submit a video URL through the local MCP server, check batch progress and download MP4 clips."
      },
      "source_url": "https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/neon_mcp.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/iamajmeena/neonclipping/commit/e9732583995c924378c3e64bcd3567e19e0bfdf2",
        "occurred_at": "2026-12-06T05:57:48Z",
        "reviewed_at": "2026-12-31T02:01:14Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交更新了网站上英文和印地语指南的 PDF 链接。",
          "en": "This commit updated the website links to the English and Hindi PDF guides."
        }
      }
    ],
    "sources": [
      {
        "title": "选段与导出 / Selection and export",
        "url": "https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/README.md"
      },
      {
        "title": "本地 MCP 接口 / Local MCP connector",
        "url": "https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/neon_mcp.py"
      },
      {
        "title": "Windows 启动脚本 / Windows launcher",
        "url": "https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/run.ps1"
      },
      {
        "title": "macOS 与 Linux 启动脚本 / macOS and Linux launcher",
        "url": "https://github.com/iamajmeena/neonclipping/blob/e9732583995c924378c3e64bcd3567e19e0bfdf2/run.sh"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/iamajmeena/neonclipping"
      },
      {
        "title": "发现来源 / Discovery · @SixteeN_E16 #19",
        "url": "https://x.com/SixteeN_E16/status/2138155213769109722"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "web-ui",
        "mcp-server",
        "http-api"
      ],
      "capabilities": [
        "video-clipping",
        "highlight-detection",
        "video-editing",
        "transcription",
        "auto-captioning",
        "vertical-video-export"
      ],
      "inputs": [
        "url-webpage",
        "video",
        "subtitle-srt",
        "natural-language-prompt"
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
      "callable_entrypoint": "uv run --script neon_mcp.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "iamajmeena/neonclipping",
    "stargazers_count": 3911,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/iamajmeena/neonclipping",
    "repo_node_id": "R_kgDOV0JOrQ",
    "last_success_at": "2026-12-31T01:59:11Z"
  }
}
```

</details>
