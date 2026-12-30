# rembg

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[danielgatis/rembg](https://github.com/danielgatis/rembg)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 26376 |
| 评估时间 / Evaluated at | 2026-12-25T07:11:55Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:09:05Z |

## 中文

用分割模型批量移除图片背景，输出透明图片或前景蒙版。

智能体可调用命令行、Python 库或 HTTP 服务提取主体，供后续合成使用。目录监控模式可以自动处理新增图片。

**环境要求** 上游要求 Python 3.12 至 3.14。可选择 CPU 后端，使用 NVIDIA GPU 时需匹配 ONNX Runtime 和 CUDA 环境。

**使用限制** 本地 ONNX 模型首次使用时会下载权重。离线处理前需准备好模型，部分云端后端另需 API 密钥。

**开始使用** 运行 `pip install "rembg[cpu,cli]"`，再用 `rembg i input.png output.png` 处理单张图片。只要蒙版时改用 `rembg i -om input.png mask.png`。

**近期活动** [2026-12-24 · 18c4a90](https://github.com/danielgatis/rembg/commit/18c4a9055bb4de3b13cf233a1cc11970ebefe2c5) 目录监控模式增加了对子目录的监听。

## English

Remove backgrounds in batches with segmentation models and export transparent images or foreground masks.

Agents can extract subjects for compositing via the CLI, Python library or HTTP service. Watch mode processes new images as they arrive.

**Requirements** Upstream specifies Python 3.12 through 3.14. Use the CPU backend or match ONNX Runtime and CUDA for an NVIDIA GPU.

**Limitations** Local ONNX models download weights on first use. Cache them before working offline. Some cloud backends require API keys.

**Getting started** Run `pip install "rembg[cpu,cli]"`, then `rembg i input.png output.png` for a single image. Use `rembg i -om input.png mask.png` for the mask alone.

**Recent activity** [2026-12-24 · 18c4a90](https://github.com/danielgatis/rembg/commit/18c4a9055bb4de3b13cf233a1cc11970ebefe2c5) Watch mode now monitors subfolders.

## Review evidence

2026-12-25 的 GitHub 快照记录了 26,376 Star，达到总量门槛。本次仅核对文档和仓库记录，未安装或运行上游项目。

The GitHub snapshot on 2026-12-25 recorded 26,376 stars, meeting the total-star threshold. This review covered documentation and repository records only. The software was not installed or run.

- [官方说明 / Official README](https://github.com/danielgatis/rembg/blob/18c4a9055bb4de3b13cf233a1cc11970ebefe2c5/README.md)
- [仓库数据 / Repository metadata](https://api.github.com/repos/danielgatis/rembg)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:11:55Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rembg",
    "name": "rembg",
    "repository": "danielgatis/rembg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODY1MDAxMDE=",
    "category": "media",
    "summary": {
      "zh-CN": "提供 CLI、Python 库与 HTTP 服务的图像抠图工具，基于分割模型批量移除背景、监控目录并导出透明图或前景蒙版。",
      "en": "CLI, Python library, and HTTP service using ONNX segmentation models to batch-remove image backgrounds, watch folders, and export transparent PNGs or foreground masks."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:11:55Z",
        "en": "2026-12-25T07:11:55Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可调用命令行、Python 库或 HTTP 服务提取主体，供后续合成使用。目录监控模式可以自动处理新增图片。",
        "en": "Agents can extract subjects for compositing via the CLI, Python library or HTTP service. Watch mode processes new images as they arrive."
      },
      "source_url": "https://github.com/danielgatis/rembg/blob/18c4a9055bb4de3b13cf233a1cc11970ebefe2c5/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/danielgatis/rembg/commit/18c4a9055bb4de3b13cf233a1cc11970ebefe2c5",
        "occurred_at": "2026-12-24T23:21:08Z",
        "reviewed_at": "2026-12-25T07:11:55Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "目录监控模式增加了对子目录的监听。",
          "en": "Watch mode now monitors subfolders."
        }
      }
    ],
    "sources": [
      {
        "title": "官方说明 / Official README",
        "url": "https://github.com/danielgatis/rembg/blob/18c4a9055bb4de3b13cf233a1cc11970ebefe2c5/README.md"
      },
      {
        "title": "仓库数据 / Repository metadata",
        "url": "https://api.github.com/repos/danielgatis/rembg"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli",
        "python-sdk",
        "http-api"
      ],
      "capabilities": [
        "image-background-removal",
        "foreground-alpha-mask-export",
        "batch-folder-watch-processing",
        "local-onnx-segmentation"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cross-platform",
        "cuda-gpu"
      ],
      "callable_entrypoint": "rembg i",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "danielgatis/rembg",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODY1MDAxMDE=",
    "stargazers_count": 26376,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:09:05Z",
    "source_url": "https://api.github.com/repos/danielgatis/rembg"
  }
}
```

</details>
