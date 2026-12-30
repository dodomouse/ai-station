# LosslessCut

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[mifi/lossless-cut](https://github.com/mifi/lossless-cut)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 47770 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:44.152453Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:21:37.226266Z |

## 中文

LosslessCut 是基于 FFmpeg 的桌面音视频剪辑器，支持无损裁剪、合并片段和无转码换封装，可通过 CLI 打开剪辑工程并用本机 HTTP API 导出片段。

智能体可把外部语音识别得到的采访时间戳写入 `.llc` 工程，交给剪辑者核对片段标签和起止时间，再批量导出选中的回答。

### 主要功能

可按场景变化、黑帧或静音拆分录制内容，导入或导出 CSV、EDL 和章节标记，提取音轨或字幕轨，也可在轨道兼容时将 MKV 换封装为 MP4。

### 环境要求

安装 Linux、macOS 或 Windows 桌面版，把 `LosslessCut` 可执行文件加入 PATH。运行 `LosslessCut --http-api` 启动应用并启用实验性接口，默认监听 `127.0.0.1:8080`。

### 使用限制

无损合并整段文件要求编解码器相同。HTTP 接口没有身份验证，启用期间本机其他程序也能控制应用。默认首次请求导出会弹出确认窗口，自动化时要处理这一步。

### 开始使用

1. 在时长超过 30 秒的 `video.mp4` 旁新建 `video-proj.llc`，写入以下工程内容。时间单位为秒。

```json5
{version: 2, mediaFileName: 'video.mp4', cutSegments: [
  {start: 0, end: 10, name: 'First'},
  {start: 20, end: 30, name: 'Second'}
]}
```

2. 在已启用 API 的应用中打开 `video.mp4`，确认时间线上有两段，选择分段导出。
3. 在另一终端运行 `curl -X POST http://localhost:8080/api/action/export`，确认导出选项，检查两个输出片段。脚本可在导出前监听 `POST /api/await-event/export-complete`，成功后读取 `paths` 数组。

### 收录与来源

[2026-12-30 · Commit 9a66f96](https://github.com/mifi/lossless-cut/commit/9a66f96f729d1389999758660c51b8392e8ddbd2) · 合并了拉取请求 #3445。 [GitHub API](https://api.github.com/repos/mifi/lossless-cut) 在 2026-12-30T04:21:37.226266Z 记录了 47770 Star，达到总量 1,000 的门槛。

本次为文档复核，未安装或运行上游项目。X 搜索链接仅用于记录发现渠道。

[README.md](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/README.md) · [cli.md](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/docs/cli.md) · [api.md](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/docs/api.md) · [package.json](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/package.json) · [index.tsx](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/src/renderer/src/index.tsx)

## English

LosslessCut is a desktop FFmpeg editor for lossless audio and video trimming, merging and remuxing. Its CLI opens edit projects and its local HTTP API triggers clip export.

An agent can turn timestamps from an external speech recognizer into an `.llc` project. An editor can review the labels and time ranges before exporting the selected interview answers in a batch.

### Features

Split recordings at scene changes, black frames or silence. Exchange CSV, EDL and chapter markers, extract audio or subtitle tracks, and remux compatible streams from MKV to MP4.

### Requirements

Install the Linux, macOS or Windows desktop application and put the `LosslessCut` executable on PATH. Run `LosslessCut --http-api` to start the app with its experimental API listening on `127.0.0.1:8080` by default.

### Limitations

Lossless merging of whole files requires matching codecs. The HTTP API has no authentication, so other local programs can control the app while it is enabled. Automation must account for the export confirmation dialog that opens on the first request by default.

### Getting started

1. Save this project as `video-proj.llc` beside a `video.mp4` longer than 30 seconds. Times are in seconds.

```json5
{version: 2, mediaFileName: 'video.mp4', cutSegments: [
  {start: 0, end: 10, name: 'First'},
  {start: 20, end: 30, name: 'Second'}
]}
```

2. Open `video.mp4` in the API-enabled app. Verify the two segments on the timeline and select separate clip exports.
3. In another terminal run `curl -X POST http://localhost:8080/api/action/export`, confirm the export options and check both clips. Scripts can start waiting on `POST /api/await-event/export-complete` before export and read the `paths` array on success.

### Review and sources

[2026-12-30 · Commit 9a66f96](https://github.com/mifi/lossless-cut/commit/9a66f96f729d1389999758660c51b8392e8ddbd2) · Merged pull request #3445. The [GitHub API](https://api.github.com/repos/mifi/lossless-cut) snapshot at 2026-12-30T04:21:37.226266Z recorded 47770 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. X search links record discovery only.

[README.md](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/README.md) · [cli.md](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/docs/cli.md) · [api.md](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/docs/api.md) · [package.json](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/package.json) · [index.tsx](https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/src/renderer/src/index.tsx)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:44.152453Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "lossless-cut",
    "name": "LosslessCut",
    "repository": "mifi/lossless-cut",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MjM0MzY1Nw==",
    "category": "media",
    "summary": {
      "zh-CN": "LosslessCut 是基于 FFmpeg 的桌面音视频剪辑器，支持无损裁剪、合并片段和无转码换封装，可通过 CLI 打开剪辑工程并用本机 HTTP API 导出片段。",
      "en": "LosslessCut is a desktop FFmpeg editor for lossless audio and video trimming, merging and remuxing. Its CLI opens edit projects and its local HTTP API triggers clip export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:44.152453Z",
        "en": "2026-12-30T04:21:44.152453Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可把外部语音识别得到的采访时间戳写入 `.llc` 工程，交给剪辑者核对片段标签和起止时间，再批量导出选中的回答。",
        "en": "An agent can turn timestamps from an external speech recognizer into an `.llc` project. An editor can review the labels and time ranges before exporting the selected interview answers in a batch."
      },
      "source_url": "https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/docs/cli.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/mifi/lossless-cut/commit/9a66f96f729d1389999758660c51b8392e8ddbd2",
        "occurred_at": "2026-12-30T03:59:52Z",
        "reviewed_at": "2026-12-30T04:21:44.152453Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并了拉取请求 #3445。",
          "en": "Merged pull request #3445."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/README.md"
      },
      {
        "title": "cli.md",
        "url": "https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/docs/cli.md"
      },
      {
        "title": "api.md",
        "url": "https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/docs/api.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/package.json"
      },
      {
        "title": "index.tsx",
        "url": "https://github.com/mifi/lossless-cut/blob/9a66f96f729d1389999758660c51b8392e8ddbd2/src/renderer/src/index.tsx"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/mifi/lossless-cut"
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
        "desktop-app",
        "cli",
        "http-api"
      ],
      "capabilities": [
        "lossless-audio-video-trimming",
        "segment-merging",
        "track-extraction",
        "container-remuxing",
        "silence-and-scene-detection",
        "project-batch-export"
      ],
      "inputs": [
        "video",
        "audio",
        "json-yaml"
      ],
      "outputs": [
        "video",
        "audio",
        "image",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "LosslessCut --http-api",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "mifi/lossless-cut",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MjM0MzY1Nw==",
    "stargazers_count": 47770,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:37.226266Z",
    "source_url": "https://api.github.com/repos/mifi/lossless-cut"
  }
}
```

</details>
