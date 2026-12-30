# Laya

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NandhaKishorM/laya](https://github.com/NandhaKishorM/laya)

| 项目 / Field | 内容 / Value |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 35592 |
| 许可证 / License | Apache-2.0 |
| 评估时间 / Evaluated at | 2026-11-16T14:50:50.290410+00:00 |
| 快照时间 / Snapshot fetched at | 2026-11-16T14:19:59.986Z |

## 中文

面向文本分类、选项判断、评分和路由的非自回归决策引擎，输出结构化结果与置信信息。

**环境与限制：** 需要 Python 3.10+，可在 CPU 或兼容 GPU 上运行并下载模型。附加能力可按需安装，包括服务和 MCP。它侧重决策任务，不是通用长文本生成聊天模型。宣传中的速度仍需在自己的环境测量。

**入门：** 从[官方说明](https://raw.githubusercontent.com/NandhaKishorM/laya/main/README.md)确认安装与配置步骤，再查看[发布版本](https://github.com/NandhaKishorM/laya/releases)。本次为文档、许可原文与维护证据审查，未安装运行。

**近期维护：** [v0.4.35 更新 HTTP 路由快照与服务行为。](https://github.com/NandhaKishorM/laya/releases/tag/v0.4.35)（2026-11-16）

## English

A non-autoregressive decision engine for classification, choice selection, scoring and routing, producing structured outputs and confidence information.

**Requirements and limitations:** Requires Python 3.10+ and model downloads, with CPU or supported GPU execution and optional serving/MCP extras. It targets decisions rather than general long-form chat generation; benchmark performance in your own environment.

**Getting started:** Follow the [official documentation](https://raw.githubusercontent.com/NandhaKishorM/laya/main/README.md) for setup, then check [releases](https://github.com/NandhaKishorM/laya/releases). This review examined documentation, license text and maintenance evidence; the software was not installed or run.

**Recent maintenance:** [v0.4.35 updates HTTP routing snapshots and serving behavior.](https://github.com/NandhaKishorM/laya/releases/tag/v0.4.35) (2026-11-16)

## Review evidence

发现线索来自第三方公众号文章索引，原始微信正文未完整读取；用途、环境、许可与维护状态依据仓库当前资料复核。

Discovery uses a third-party WeChat article index; the original article body was not fully read. Current repository sources were reviewed for function, requirements, licensing and maintenance.

- 公众号索引原文 / Indexed WeChat source：[一周就收割 2 万 Star，这个 GitHub 项目把近期爆火的 Jev 模型开源了。](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537349&idx=1&sn=bfedd504e5736caa5c5e3ce449cc15b7)（2026-09-26）

<details>
<summary>可核验快照 / Verifiable snapshot</summary>

```json
{
  "evaluated_at": "2026-11-16T14:50:50.290410+00:00",
  "eligibility": {
    "status": "eligible",
    "reasons": []
  },
  "metadata": {
    "schema_version": 1,
    "id": "laya",
    "name": "Laya",
    "repository": "NandhaKishorM/laya",
    "repo_node_id": "R_kgDOUfqq7Q",
    "category": "ai",
    "summary": {
      "zh-CN": "支持 CPU/GPU 的非自回归决策推理引擎（含 Python 库、HTTP 服务与 MCP 扩展），用于文本分类、选项判断、评分路由并输出置信度。",
      "en": "Non-autoregressive Python decision engine (with HTTP server and MCP extras) for text classification, choice selection, scoring, and routing with confidence outputs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-16T14:50:50.290410+00:00",
        "en": "2026-11-16T14:50:50.290410+00:00"
      },
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "Apache-2.0",
      "osi_approved": true,
      "license_sha256": "a6cba85bc92e0cff7a450b1d873c0eaa2e9fc96bf472df0247a26bec77bf3ff9",
      "source_url": "https://github.com/NandhaKishorM/laya/blob/b1d656952f0f9581ea691a70cb6f38abf3eb13a9/LICENSE",
      "reviewed_at": "2026-11-16T14:50:50.290410+00:00",
      "files": [
        {
          "path": "LICENSE",
          "source_url": "https://github.com/NandhaKishorM/laya/blob/b1d656952f0f9581ea691a70cb6f38abf3eb13a9/LICENSE",
          "fetched_at": "2026-11-16T14:23:40.275Z",
          "sha256": "a6cba85bc92e0cff7a450b1d873c0eaa2e9fc96bf472df0247a26bec77bf3ff9",
          "source_commit": "b1d656952f0f9581ea691a70cb6f38abf3eb13a9"
        }
      ],
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "b1d656952f0f9581ea691a70cb6f38abf3eb13a9"
    },
    "activity_evidence": [
      {
        "type": "release",
        "occurred_at": "2026-11-16T12:49:51Z",
        "url": "https://github.com/NandhaKishorM/laya/releases/tag/v0.4.35",
        "tag": "v0.4.35",
        "summary": "v0.4.35",
        "draft": false,
        "prerelease": false,
        "reviewed_at": "2026-11-16T14:50:50.290410+00:00",
        "qualifies": true,
        "reason": {
          "zh-CN": "v0.4.35 更新 HTTP 路由快照与服务行为。",
          "en": "v0.4.35 updates HTTP routing snapshots and serving behavior."
        }
      }
    ],
    "sources": [
      {
        "article_id": "2247537349_1",
        "title": "一周就收割 2 万 Star，这个 GitHub 项目把近期爆火的 Jev 模型开源了。",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537349&idx=1&sn=bfedd504e5736caa5c5e3ce449cc15b7",
        "published_date": "2026-09-26",
        "account": "逛逛GitHub",
        "source_strength": "third_party_index",
        "index_url": "https://www.noking.tech/github-radar/data/library.json",
        "original_article_body_read": false
      }
    ],
    "discovery": {
      "account": "逛逛GitHub",
      "window_start": "2026-08-16",
      "window_end": "2026-11-16",
      "original_article_body_read": false,
      "repository_review_sources": [
        "https://api.github.com/repos/nandhakishorm/laya",
        "https://raw.githubusercontent.com/NandhaKishorM/laya/main/README.md",
        "https://github.com/NandhaKishorM/laya/releases/tag/v0.4.35",
        "https://github.com/NandhaKishorM/laya/blob/b1d656952f0f9581ea691a70cb6f38abf3eb13a9/LICENSE"
      ]
    },
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk",
        "http-api",
        "mcp-server",
        "cli"
      ],
      "capabilities": [
        "non-autoregressive-decision-inference",
        "structured-choice-and-classification",
        "calibrated-confidence-scoring",
        "agent-and-model-request-routing"
      ],
      "inputs": [
        "text",
        "json-yaml",
        "model-weights"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "cuda-gpu"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOUfqq7Q",
    "full_name": "NandhaKishorM/laya",
    "stargazers_count": 35592,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "Apache-2.0",
    "license_sha256": "a6cba85bc92e0cff7a450b1d873c0eaa2e9fc96bf472df0247a26bec77bf3ff9",
    "last_success_at": "2026-11-16T14:19:59.986Z"
  }
}
```

</details>
