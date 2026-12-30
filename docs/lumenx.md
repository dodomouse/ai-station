# lumenx

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alibaba/lumenx](https://github.com/alibaba/lumenx)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1581 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

把小说文本拆成剧本、角色和镜头，生成配音与动态漫剧视频。

### 环境要求

示例环境为 Python 3.11+, Node.js 18+, DashScope。安装与配置参见[对应版本的项目说明](https://github.com/alibaba/lumenx/blob/1f61bc41dae389bfb8fa63981d0223f3800689a3/README.md)。

### 使用限制

需另启前端并配置 DASHSCOPE_API_KEY，其他生成服务可能需要独立账号。

### 开始使用

1. 打开[上游用法](https://github.com/alibaba/lumenx/blob/1f61bc41dae389bfb8fa63981d0223f3800689a3/README.md#L140)，按示例准备输入和参数。入口为 `./start_backend.sh`。
2. 用一段短对白生成分镜，先核对角色和镜头顺序，再渲染视频。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/alibaba/lumenx)于 2026-12-30T14:29:16Z 记录 1581 Star，达到 1,000 Star 的收录门槛。[2026-12-20 的提交](https://github.com/alibaba/lumenx/commit/1f61bc41dae389bfb8fa63981d0223f3800689a3)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Turn prose into scripts, characters and shots, then generate narration and motion comic videos.

### Requirements

The example uses Python 3.11+, Node.js 18+, DashScope. See the [project guide at the reviewed revision](https://github.com/alibaba/lumenx/blob/1f61bc41dae389bfb8fa63981d0223f3800689a3/README.md) for setup details.

### Limitations

Start the frontend separately and configure DASHSCOPE_API_KEY. Other generators may require their own accounts.

### Getting started

1. Follow the [upstream example](https://github.com/alibaba/lumenx/blob/1f61bc41dae389bfb8fa63981d0223f3800689a3/README.md#L140) to prepare the inputs and arguments for `./start_backend.sh`.
2. Storyboard a short exchange and check characters and shot order before rendering.

### Review and sources

The [GitHub API](https://api.github.com/repos/alibaba/lumenx) snapshot at 2026-12-30T14:29:16Z recorded 1581 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-20](https://github.com/alibaba/lumenx/commit/1f61bc41dae389bfb8fa63981d0223f3800689a3) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "lumenx",
    "name": "lumenx",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "alibaba/lumenx",
    "repo_node_id": "R_kgDORJA37A",
    "category": "media",
    "summary": {
      "zh-CN": "把小说文本拆成剧本、角色和镜头，生成配音与动态漫剧视频。",
      "en": "Turn prose into scripts, characters and shots, then generate narration and motion comic videos."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把小说文本拆成剧本、角色和镜头，生成配音与动态漫剧视频。",
        "en": "Turn prose into scripts, characters and shots, then generate narration and motion comic videos."
      },
      "source_url": "https://github.com/alibaba/lumenx/blob/1f61bc41dae389bfb8fa63981d0223f3800689a3/README.md#L140"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alibaba/lumenx/commit/1f61bc41dae389bfb8fa63981d0223f3800689a3",
        "occurred_at": "2026-12-20T11:00:48Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/alibaba/lumenx/blob/1f61bc41dae389bfb8fa63981d0223f3800689a3/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/alibaba/lumenx/blob/1f61bc41dae389bfb8fa63981d0223f3800689a3/README.md#L140"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/alibaba/lumenx"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "storyboard-generation",
        "comic-video-production"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "./start_backend.sh",
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "alibaba/lumenx",
    "stargazers_count": 1581,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/alibaba/lumenx",
    "repo_node_id": "R_kgDORJA37A",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
