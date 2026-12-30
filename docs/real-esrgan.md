# Real-ESRGAN

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 38382 |
| 评估时间 / Evaluated at | 2026-12-25T07:11:55Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:09:12Z |

## 中文

用预训练超分辨率模型修复和放大低清图像，提供通用照片和动漫素材模型。

智能体可按素材类型选择模型，批量放大图片。Python 脚本还可调用 GFPGAN 增强人脸。

**环境要求** Python 版依赖 PyTorch、BasicSR 和模型权重。Windows、Linux 和 macOS 也有随附模型的 NCNN Vulkan 便携包。

**使用限制** 便携版分块处理后可能出现拼接痕迹。Python 版用 `--outscale` 指定任意倍率时，会对模型输出再做一次缩放。

**开始使用** 按 README 安装 Python 依赖并准备权重，运行 `python inference_realesrgan.py -n RealESRGAN_x4plus -i inputs -o results`，对比原图与输出的边缘细节。

**近期活动** [2026-12-18 · PR #1026](https://github.com/xinntao/Real-ESRGAN/pull/1026) 提议在检查点包含指数移动平均权重时对推理权重做插值。

## English

Restore and enlarge low-resolution images with pretrained super-resolution models for photos and anime.

An agent can select a model by image type and upscale a folder of assets. The Python script can also invoke GFPGAN for face enhancement.

**Requirements** The Python version requires PyTorch, BasicSR and model weights. Portable NCNN Vulkan builds for Windows, Linux and macOS include models.

**Limitations** Tiled processing in the portable build can leave visible seams. For arbitrary scales, the Python script resizes the model output using `--outscale`.

**Getting started** Follow the README to install the Python dependencies and prepare the weights. Run `python inference_realesrgan.py -n RealESRGAN_x4plus -i inputs -o results` and compare edge detail against the originals.

**Recent activity** [2026-12-18 · PR #1026](https://github.com/xinntao/Real-ESRGAN/pull/1026) proposes interpolating inference weights for checkpoints that include exponential moving averages.

## Review evidence

2026-12-25 的 GitHub 快照记录了 38,382 Star，达到总量门槛。本次仅核对文档和仓库记录，未安装或运行上游项目。

The GitHub snapshot on 2026-12-25 recorded 38,382 stars, meeting the total-star threshold. This review covered documentation and repository records only. The software was not installed or run.

上文按 PR 创建时间记录活动，未核实合并状态。

The activity date records when the PR opened. Merge status was not checked.

- [官方说明 / Official README](https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/README.md)
- [仓库数据 / Repository metadata](https://api.github.com/repos/xinntao/Real-ESRGAN)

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
    "id": "real-esrgan",
    "name": "Real-ESRGAN",
    "repository": "xinntao/Real-ESRGAN",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODczMjY4OTA=",
    "category": "media",
    "summary": {
      "zh-CN": "提供 Python 推理脚本与跨平台 NCNN Vulkan 便携 CLI 的图像超分辨率工具，用预训练模型批量修复放大照片与动漫素材。",
      "en": "PyTorch inference script and portable NCNN Vulkan CLI for batch restoring and upscaling low-resolution photos and anime assets with pretrained super-resolution models."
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
        "zh-CN": "智能体可按素材类型选择模型，批量放大图片。Python 脚本还可调用 GFPGAN 增强人脸。",
        "en": "An agent can select a model by image type and upscale a folder of assets. The Python script can also invoke GFPGAN for face enhancement."
      },
      "source_url": "https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/xinntao/Real-ESRGAN/pull/1026",
        "occurred_at": "2026-12-18T08:08:10Z",
        "reviewed_at": "2026-12-25T07:11:55Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #1026 提议在检查点包含指数移动平均权重时对推理权重做插值。",
          "en": "PR #1026 proposes interpolating inference weights for checkpoints that include exponential moving averages."
        }
      }
    ],
    "sources": [
      {
        "title": "官方说明 / Official README",
        "url": "https://github.com/xinntao/Real-ESRGAN/blob/a4abfb2979a7bbff3f69f58f58ae324608821e27/README.md"
      },
      {
        "title": "仓库数据 / Repository metadata",
        "url": "https://api.github.com/repos/xinntao/Real-ESRGAN"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "image-super-resolution",
        "anime-asset-upscaling",
        "batch-image-restoration",
        "face-enhancement-integration"
      ],
      "inputs": [
        "image",
        "model-weights"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "cuda-gpu"
      ],
      "callable_entrypoint": "python inference_realesrgan.py",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "xinntao/Real-ESRGAN",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODczMjY4OTA=",
    "stargazers_count": 38382,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:09:12Z",
    "source_url": "https://api.github.com/repos/xinntao/Real-ESRGAN"
  }
}
```

</details>
