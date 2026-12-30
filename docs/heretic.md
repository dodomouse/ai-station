# Heretic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[p-e-w/heretic](https://github.com/p-e-w/heretic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 50399 |
| 许可证 / License | AGPL-3.0 |
| 评估时间 / Evaluated at | 2026-12-30T02:53:13.964566Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T02:51:20.665172Z |

## 中文

Heretic 无需重新训练即可修改语言模型权重，评估回答长度、迎合和拒答行为。上游仓库已归档，只读。

### 以缩短回答为例

Heretic 用两组对照提示找出影响回答风格的方向，再用评分插件比较候选模型。[简短回答配置](https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/config.terse.toml)同时追求更短的回答和更高的基准成绩，便于检查压缩篇幅是否影响任务表现。

1. 按[归档版 README](https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/README.md)准备 Python 3.10+、PyTorch 2.6+ 和能容纳目标模型的硬件，运行 `pip install -U heretic-llm`。
2. 将上面的配置保存为工作目录下的 `config.terse.toml`，在兼容 POSIX 的 shell 中运行 `HERETIC_CONFIG_FILE=./config.terse.toml heretic Qwen/Qwen3-4B-Instruct-2507`。请显式指定配置，默认目标是减少拒答。
3. 处理结束后可对话测试、运行基准或保存修改后的权重。上传到 Hugging Face 时可附带 `reproduce.json`，供 `heretic --reproduce path/to/reproduce.json` 复现。

### 限制

- [上游已归档，只读](https://github.com/p-e-w/heretic/issues/601)。1.x 配置与 2.x 不兼容。复现环境的硬件、驱动或依赖版本不同，权重文件的哈希值可能不同。
- 代码的历史许可记录为 AGPL-3.0，模型权重另有许可。使用前需复测任务准确性和拒答行为。

### 收录复核与来源

2026-12-30 的 [GitHub 快照](https://api.github.com/repos/p-e-w/heretic)为 50,399 星，达到总星数 1,000 的门槛。[2026-11-28 的提交](https://github.com/p-e-w/heretic/commit/cd315cbceb0232755a1e4402ac42a5ffb10398e1)在 README 中加入归档公告，属于近三个日历月内的文档活动。此次核对了仓库信息、提交和示例配置，未安装或运行上游项目。

2026-11-16 初评时，公开仓库可用且尚未归档，有 40,743 星。[2026-11-08 发布的 v2.1.0](https://github.com/p-e-w/heretic/releases/tag/v2.1.0)在导出前写回插件的实际配置，避免沿用旧设置。2026-11-17 已检查[实现差异](https://github.com/p-e-w/heretic/commit/75a640b7ebc59d4e420f26a3ca6b0981bbf3fef9)，未运行上游测试。最初通过[逛逛GitHub 于 2026-09-05 发表的文章](https://www.woshipm.com/ai/6460165.html)发现，已核对公开正文的署名和链接，未直接读取微信正文。

## English

Heretic edits language model weights without retraining to study response length, sycophancy and refusals. The upstream repository is archived and read-only.

### Testing shorter answers

Heretic uses contrasting prompts to identify directions that influence response style. Scorer plugins compare candidate models. The [terse configuration](https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/config.terse.toml) rewards both shorter answers and higher benchmark scores so you can check whether brevity costs accuracy.

1. Follow the [archived README](https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/README.md) to set up Python 3.10+, PyTorch 2.6+ and hardware that can run the model. Install with `pip install -U heretic-llm`.
2. Save the linked file as `config.terse.toml` in the working directory. Run `HERETIC_CONFIG_FILE=./config.terse.toml heretic Qwen/Qwen3-4B-Instruct-2507` in a POSIX shell. Select the configuration explicitly because the default objective suppresses refusals.
3. Chat with the result, run benchmarks or save the modified weights. When uploading to Hugging Face, you can include a manifest for use with `heretic --reproduce path/to/reproduce.json`.

### Limitations

- The [upstream repository is archived and read-only](https://github.com/p-e-w/heretic/issues/601). Version 2.x cannot load 1.x configurations. Differences in hardware, drivers or dependencies can change the weight file hashes on reproduction.
- The historical code license record is AGPL-3.0. Model weights have separate terms. Retest task accuracy and refusal behavior before use.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/p-e-w/heretic) on 2026-12-30 recorded 50,399 stars, clearing the 1,000-star threshold. The [2026-11-28 commit](https://github.com/p-e-w/heretic/commit/cd315cbceb0232755a1e4402ac42a5ffb10398e1) added the archive notice to the README and counts as documentation activity within three calendar months. This review covered repository metadata, the commit and the sample configuration without installing or running the project.

The original snapshot at 2026-11-16T14:58:29.135174Z recorded a public, enabled and unarchived repository with 40,743 stars. [Version 2.1.0, released on 2026-11-08](https://github.com/p-e-w/heretic/releases/tag/v2.1.0), saved the effective plugin configuration before export to avoid stale settings. The [implementation diff](https://github.com/p-e-w/heretic/commit/75a640b7ebc59d4e420f26a3ca6b0981bbf3fef9) was inspected on 2026-11-17 without running upstream tests. The original reviewer checked attribution and links in [the public article by 逛逛GitHub dated 2026-09-05](https://www.woshipm.com/ai/6460165.html) without reading the WeChat post directly.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T02:53:13.964566Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "heretic",
    "name": "Heretic",
    "repository": "p-e-w/heretic",
    "repo_node_id": "R_kgDOPz41qA",
    "category": "ai",
    "summary": {
      "zh-CN": "Heretic 无需重新训练即可修改语言模型权重，评估回答长度、迎合和拒答行为。上游仓库已归档，只读。",
      "en": "Heretic edits language model weights without retraining to study response length, sycophancy and refusals. The upstream repository is archived and read-only."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T02:53:13.964566Z",
        "en": "2026-12-30T02:53:13.964566Z"
      },
      "verification_level": "docs"
    },
    "quality_review": {
      "zh-CN": "通过免训练的参数修改研究语言模型的回答风格、拒答与迎合行为。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。",
      "en": "A tool for studying language-model style, refusal and sycophancy through training-free parameter modification. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.",
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "AGPL-3.0",
      "osi_approved": true,
      "license_sha256": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
      "source_url": "https://github.com/p-e-w/heretic/blob/a14b8543537b50ce8db4db7eaae4eb295d5d5142/LICENSE",
      "reviewed_at": "2026-11-16T14:58:29.135174Z",
      "scope_note": "Root license reviewed. External dependencies and assets retain their individual licenses.",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "a14b8543537b50ce8db4db7eaae4eb295d5d5142"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/p-e-w/heretic/commit/cd315cbceb0232755a1e4402ac42a5ffb10398e1",
        "occurred_at": "2026-11-28T10:32:25Z",
        "reviewed_at": "2026-12-30T02:53:13.964566Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "默认分支 master 的最后一次提交在 README 顶部加入归档公告和 issue #601 链接，属于复核窗口内的文档更新。",
          "en": "The final master commit added the archive notice and a link to issue #601 at the top of the README, a documentation change within the review window."
        }
      },
      {
        "type": "release",
        "occurred_at": "2026-11-08T07:14:03Z",
        "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
        "url": "https://github.com/p-e-w/heretic/releases/tag/v2.1.0",
        "qualifies": true,
        "reason": {
          "zh-CN": "在序列化和导出前写回插件的实际运行配置，避免导出过期的评分器或修改器设置。",
          "en": "Writes effective plugin settings back before serialization and export to avoid stale scorer or modifier configuration."
        },
        "draft": false,
        "prerelease": false,
        "implementation_evidence": {
          "type": "commit",
          "url": "https://github.com/p-e-w/heretic/commit/75a640b7ebc59d4e420f26a3ca6b0981bbf3fef9",
          "sha": "75a640b7ebc59d4e420f26a3ca6b0981bbf3fef9",
          "occurred_at": "2026-11-07T16:42:32Z",
          "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
          "reviewed_files": [
            "src/heretic/evaluator.py",
            "src/heretic/main.py"
          ],
          "verification_level": "source_review",
          "upstream_tests_run": false
        }
      }
    ],
    "sources": [
      {
        "url": "https://api.github.com/repos/p-e-w/heretic",
        "accessed_at": "2026-12-30T02:51:20.665172Z",
        "supports": "Public, archived and enabled repository, stable node ID and star count."
      },
      {
        "url": "https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/README.md",
        "accessed_at": "2026-12-30T02:51:21.903878Z",
        "supports": "Pinned CLI usage, requirements, scoring, exports and reproducibility limits."
      },
      {
        "url": "https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/config.terse.toml",
        "accessed_at": "2026-12-30T02:51:37.849090Z",
        "supports": "Response length and benchmark objectives for the example."
      },
      {
        "url": "https://github.com/p-e-w/heretic/commit/cd315cbceb0232755a1e4402ac42a5ffb10398e1",
        "accessed_at": "2026-12-30T02:51:37.849090Z",
        "supports": "Documentation change on master."
      },
      {
        "url": "https://github.com/p-e-w/heretic/issues/601",
        "accessed_at": "2026-12-30T02:51:47.461909Z",
        "supports": "Maintainer announcement of the archive."
      },
      {
        "url": "https://github.com/p-e-w/heretic",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/p-e-w/heretic/blob/master/README.md",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/p-e-w/heretic/blob/a14b8543537b50ce8db4db7eaae4eb295d5d5142/LICENSE",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/p-e-w/heretic/releases/tag/v2.1.0",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://www.woshipm.com/ai/6460165.html",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      }
    ],
    "article_source": {
      "account": "逛逛GitHub",
      "content_review_url": "https://www.woshipm.com/ai/6460165.html",
      "content_review_kind": "author-attributed public article",
      "wechat_direct_body_read": false
    },
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "training-free-model-editing",
        "response-length-optimization",
        "model-export",
        "reproducible-model-edits"
      ],
      "inputs": [
        "model-weights",
        "natural-language-prompt",
        "json-yaml"
      ],
      "outputs": [
        "model-weights",
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "constraints": [
        "archived-upstream"
      ],
      "callable_entrypoint": "HERETIC_CONFIG_FILE=./config.terse.toml heretic Qwen/Qwen3-4B-Instruct-2507"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 CLI 加载模型和对照提示，用评分插件比较回答长度与基准成绩，导出修改后的模型供回归评测。",
        "en": "The CLI takes a model and contrasting prompts, scores response length and benchmark performance, and exports modified weights for regression testing."
      },
      "source_url": "https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/README.md"
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOPz41qA",
    "full_name": "p-e-w/heretic",
    "stargazers_count": 50399,
    "archived": true,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "AGPL-3.0",
    "license_sha256": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
    "last_success_at": "2026-12-30T02:51:20.665172Z",
    "source_url": "https://api.github.com/repos/p-e-w/heretic"
  }
}
```

</details>
