# Spectral.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[rvanwijnen/spectral.js](https://github.com/rvanwijnen/spectral.js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1394 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:15Z |

## 中文

### 主要功能

模拟颜料混色，为绘画工具生成混合色、调色板和渐变。

智能体可传入颜色与相对用量，将光谱混色结果转成可直接用于 CSS 的十六进制色值。

### 环境与限制

可在网页加载 `spectral.js`。3.x 的混色函数要求先将色值转换成 `spectral.Color` 对象。

### 开始使用

加载脚本后运行 `spectral.mix([new spectral.Color('#002185'), 1], [new spectral.Color('#FCD200'), 1]).toString()`。上游示例的等量蓝黄混合结果为 `#3D933E`。

[示例与用法](https://github.com/rvanwijnen/spectral.js/blob/bb2b05c9d1e65ae824d47e3b1cc17ea32c8ee68f/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 10 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/rvanwijnen/spectral.js) 在 2026-12-31T02:10:15Z 记录了 1,394 Star，达到 1,000 Star 门槛。[2026-10-30 · Issue 评论](https://github.com/rvanwijnen/spectral.js/issues/21#issuecomment-6511453606)在近三个日历月内。Issue #21 讨论了光谱转换方法。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Simulate pigment mixing for paint tools, palettes and gradients.

Agents can pass colors and relative amounts to the mixer and turn the result into a CSS hex value.

### Requirements and limitations

Load `spectral.js` in a web page. In 3.x, wrap color values in `spectral.Color` objects before mixing.

### Getting started

After loading the script, run `spectral.mix([new spectral.Color('#002185'), 1], [new spectral.Color('#FCD200'), 1]).toString()`. The upstream example gives `#3D933E` for equal parts blue and yellow.

[Usage reference](https://github.com/rvanwijnen/spectral.js/blob/bb2b05c9d1e65ae824d47e3b1cc17ea32c8ee68f/README.md)

### Review and sources

Listed as [item 10 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/rvanwijnen/spectral.js) reported 1,394 stars at 2026-12-31T02:10:15Z, meeting the 1,000-star threshold. The [issue comment on 2026-10-30](https://github.com/rvanwijnen/spectral.js/issues/21#issuecomment-6511453606) falls within the three-month review window. The discussion in issue #21 covered spectral conversion methods. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T02:14:48Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "spectral-js",
    "name": "Spectral.js",
    "repository": "rvanwijnen/spectral.js",
    "repo_node_id": "R_kgDOJSTTWw",
    "category": "media",
    "summary": {
      "zh-CN": "模拟颜料混色，为绘画工具生成混合色、调色板和渐变。",
      "en": "Simulate pigment mixing for paint tools, palettes and gradients."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T02:14:48Z",
        "en": "2026-12-31T02:14:48Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可传入颜色与相对用量，将光谱混色结果转成可直接用于 CSS 的十六进制色值。",
        "en": "Agents can pass colors and relative amounts to the mixer and turn the result into a CSS hex value."
      },
      "source_url": "https://github.com/rvanwijnen/spectral.js/blob/bb2b05c9d1e65ae824d47e3b1cc17ea32c8ee68f/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/rvanwijnen/spectral.js/issues/21#issuecomment-6511453606",
        "occurred_at": "2026-10-30T00:02:09Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #21 讨论了光谱转换方法。",
          "en": "The discussion in issue #21 covered spectral conversion methods."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/rvanwijnen/spectral.js/blob/bb2b05c9d1e65ae824d47e3b1cc17ea32c8ee68f/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/rvanwijnen/spectral.js"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #10",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "pigment-mixing",
        "color-palettes",
        "gradients"
      ],
      "inputs": [
        "text",
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "spectral.mix",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "rvanwijnen/spectral.js",
    "stargazers_count": 1394,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/rvanwijnen/spectral.js",
    "repo_node_id": "R_kgDOJSTTWw",
    "last_success_at": "2026-12-31T02:10:15Z"
  }
}
```

</details>
