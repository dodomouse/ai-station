# HunyuanWorld-Mirror

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/HunyuanWorld-Mirror](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1256 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

从多视角图像恢复相机参数和场景几何，导出 COLMAP 数据或高斯表示。

### 环境要求

示例环境为 Python 3.10, PyTorch 2.4.0, gsplat。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34/README.md)。

### 使用限制

需指定输入与输出路径，使用 --save_colmap 和 --save_gs 选择导出内容。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34/README.md#L248)，按示例准备输入和参数。入口为 `python infer.py`。
2. 查看样例场景的坐标方向、比例与遮挡区域，再导入后续工具。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Mirror)于 2026-12-30T14:29:14Z 记录 1256 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/commit/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Recover camera parameters and scene geometry from multiple views and export COLMAP data or Gaussian representations.

### Requirements

The example uses Python 3.10, PyTorch 2.4.0, gsplat. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34/README.md) for setup details.

### Limitations

Set input and output paths. Select exports with --save_colmap and --save_gs.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34/README.md#L248) to prepare the inputs and arguments for `python infer.py`.
2. Inspect orientation, scale and occlusions in the sample scene before exporting to another tool.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Mirror) snapshot at 2026-12-30T14:29:14Z recorded 1256 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/commit/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hunyuanworld-mirror",
    "name": "HunyuanWorld-Mirror",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/HunyuanWorld-Mirror",
    "repo_node_id": "R_kgDOQDsT3w",
    "category": "media",
    "summary": {
      "zh-CN": "从多视角图像恢复相机参数和场景几何，导出 COLMAP 数据或高斯表示。",
      "en": "Recover camera parameters and scene geometry from multiple views and export COLMAP data or Gaussian representations."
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
        "zh-CN": "从多视角图像恢复相机参数和场景几何，导出 COLMAP 数据或高斯表示。",
        "en": "Recover camera parameters and scene geometry from multiple views and export COLMAP data or Gaussian representations."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34/README.md#L248"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/commit/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34",
        "occurred_at": "2026-12-30T07:01:29Z",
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
        "url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/blob/4bfb7ec08d852c2923ff11ed0ccdea0aaac0dd34/README.md#L248"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Mirror"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "multi-view-reconstruction",
        "camera-estimation"
      ],
      "inputs": [
        "image",
        "video"
      ],
      "outputs": [
        "point-cloud",
        "3d-mesh-scene"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python infer.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/HunyuanWorld-Mirror",
    "stargazers_count": 1256,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanWorld-Mirror",
    "repo_node_id": "R_kgDOQDsT3w",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
