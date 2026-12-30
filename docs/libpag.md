# libpag

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/libpag](https://github.com/Tencent/libpag)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 5850 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在浏览器实时渲染 PAG 动画，预览从动效工程导出的素材。

### 环境要求

示例环境为 JavaScript, libpag Web。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/libpag/blob/699983f936d35138ed88e776d13ed712e8e85747/README.md)。

### 使用限制

Web 示例要先完成异步初始化并加载 PAG 文件，原生平台使用各自的集成方式。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/libpag/blob/699983f936d35138ed88e776d13ed712e8e85747/README.md#L170)，按示例准备输入和参数。入口为 `window.libpag.PAGInit()`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/libpag)于 2026-12-30T14:29:14Z 记录 5850 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/Tencent/libpag/commit/699983f936d35138ed88e776d13ed712e8e85747)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Render PAG animations in a browser to preview exported motion graphics.

### Requirements

The example uses JavaScript, libpag Web. See the [project guide at the reviewed revision](https://github.com/Tencent/libpag/blob/699983f936d35138ed88e776d13ed712e8e85747/README.md) for setup details.

### Limitations

Wait for asynchronous initialization and load a PAG asset. Native targets use separate integrations.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/libpag/blob/699983f936d35138ed88e776d13ed712e8e85747/README.md#L170) to prepare the inputs and arguments for `window.libpag.PAGInit()`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/libpag) snapshot at 2026-12-30T14:29:14Z recorded 5850 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/Tencent/libpag/commit/699983f936d35138ed88e776d13ed712e8e85747) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "libpag",
    "name": "libpag",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/libpag",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTc1MzU2Nzc=",
    "category": "media",
    "summary": {
      "zh-CN": "在浏览器实时渲染 PAG 动画，预览从动效工程导出的素材。",
      "en": "Render PAG animations in a browser to preview exported motion graphics."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在浏览器实时渲染 PAG 动画，预览从动效工程导出的素材。",
        "en": "Render PAG animations in a browser to preview exported motion graphics."
      },
      "source_url": "https://github.com/Tencent/libpag/blob/699983f936d35138ed88e776d13ed712e8e85747/README.md#L170"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/libpag/commit/699983f936d35138ed88e776d13ed712e8e85747",
        "occurred_at": "2026-12-30T10:06:36Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent/libpag/blob/699983f936d35138ed88e776d13ed712e8e85747/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/libpag/blob/699983f936d35138ed88e776d13ed712e8e85747/README.md#L170"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/libpag"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "pag-rendering",
        "animation-playback"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "window.libpag.PAGInit()",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent/libpag",
    "stargazers_count": 5850,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/libpag",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTc1MzU2Nzc=",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
