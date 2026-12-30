# Unlimited-SVG

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 6330 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

将位图转成可编辑的 SVG 路径，用基准样例比较矢量化结果。

### 环境要求

示例环境为 Python 3.12, Transformers, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/baidu/Unlimited-SVG/blob/0ec023b0ef3e421fb431acb64d753d6d4928c1f2/README.md)。

### 使用限制

上游要求把示例另存为 infer_hf.py，生成后应重新渲染检查轮廓与文字。

### 开始使用

1. 打开[上游用法](https://github.com/baidu/Unlimited-SVG/blob/0ec023b0ef3e421fb431acb64d753d6d4928c1f2/README.md#L194)，按示例准备输入和参数。入口为 `model.infer`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/baidu/Unlimited-SVG)于 2026-12-30T14:29:13Z 记录 6330 Star，达到 1,000 Star 的收录门槛。[2026-12-16 的提交](https://github.com/baidu/Unlimited-SVG/commit/0ec023b0ef3e421fb431acb64d753d6d4928c1f2)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Trace raster images into editable SVG paths and compare vectorization results on benchmark images.

### Requirements

The example uses Python 3.12, Transformers, CUDA. See the [project guide at the reviewed revision](https://github.com/baidu/Unlimited-SVG/blob/0ec023b0ef3e421fb431acb64d753d6d4928c1f2/README.md) for setup details.

### Limitations

Save the example as infer_hf.py and render the generated SVG to check contours and lettering.

### Getting started

1. Follow the [upstream example](https://github.com/baidu/Unlimited-SVG/blob/0ec023b0ef3e421fb431acb64d753d6d4928c1f2/README.md#L194) to prepare the inputs and arguments for `model.infer`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/baidu/Unlimited-SVG) snapshot at 2026-12-30T14:29:13Z recorded 6330 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-16](https://github.com/baidu/Unlimited-SVG/commit/0ec023b0ef3e421fb431acb64d753d6d4928c1f2) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unlimited-svg",
    "name": "Unlimited-SVG",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "baidu/Unlimited-SVG",
    "repo_node_id": "R_kgDOV7A9Fg",
    "category": "media",
    "summary": {
      "zh-CN": "将位图转成可编辑的 SVG 路径，用基准样例比较矢量化结果。",
      "en": "Trace raster images into editable SVG paths and compare vectorization results on benchmark images."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将位图转成可编辑的 SVG 路径，用基准样例比较矢量化结果。",
        "en": "Trace raster images into editable SVG paths and compare vectorization results on benchmark images."
      },
      "source_url": "https://github.com/baidu/Unlimited-SVG/blob/0ec023b0ef3e421fb431acb64d753d6d4928c1f2/README.md#L194"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/baidu/Unlimited-SVG/commit/0ec023b0ef3e421fb431acb64d753d6d4928c1f2",
        "occurred_at": "2026-12-16T06:53:11Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/baidu/Unlimited-SVG/blob/0ec023b0ef3e421fb431acb64d753d6d4928c1f2/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/baidu/Unlimited-SVG/blob/0ec023b0ef3e421fb431acb64d753d6d4928c1f2/README.md#L194"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/baidu/Unlimited-SVG"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "raster-vectorization",
        "svg-generation"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "svg-diagram"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "model.infer",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "baidu/Unlimited-SVG",
    "stargazers_count": 6330,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/baidu/Unlimited-SVG",
    "repo_node_id": "R_kgDOV7A9Fg",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
