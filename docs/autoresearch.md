# autoresearch

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[karpathy/autoresearch](https://github.com/karpathy/autoresearch)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 103363 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:29.319475Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:22.601299Z |

## 中文

autoresearch 让智能体按 Markdown 指令修改单卡 GPT 预训练脚本，用每轮五分钟的训练预算比较验证集指标和显存占用，并将实验记录写入 TSV。

研究者在 `program.md` 设定实验规则，智能体只改 `train.py`，根据验证集每字节比特数 `val_bpb` 和代码复杂度判断是否保留改动。

### 主要功能

`prepare.py` 下载数据、训练 BPE 分词器，并提供固定的加载和评估逻辑。智能体可调整模型结构、批大小或优化器，在 `results.tsv` 记录提交标识、指标、显存、状态和实验说明。

### 环境要求

需要单张 NVIDIA GPU、Python 3.10+ 和 uv。上游在 H100 上测试，清单指定 PyTorch 2.9.1 和 CUDA 12.8 软件包索引。

### 使用限制

五分钟只计算训练时间，启动和编译另计。不同硬件在同一时限内处理的 token 数不同。比较时保持硬件和评估逻辑一致，并排除标为 `crash` 的零分记录。

### 开始使用

依次运行 `uv sync` 和 `uv run prepare.py`，再用 `uv run train.py` 建立基线。让智能体阅读 `program.md`，仅调整批大小后复跑，比较两轮的 `val_bpb`（越低越好）与 `peak_vram_mb`。

### 收录与来源

[2026-12-28 · PR #329](https://github.com/karpathy/autoresearch/pull/329) · PR #329 的更新时间落在复核窗口内。该记录仅证明近期活动，无法据此判断是否合并。

[GitHub API](https://api.github.com/repos/karpathy/autoresearch) 在 2026-12-30T04:01:22.601299Z 记录了 103363 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。

[README](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/README.md) · [program.md](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md) · [train.py](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py) · [prepare.py](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py) · [pyproject.toml](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/pyproject.toml)

## English

autoresearch guides an agent with Markdown instructions to edit a single-GPU GPT pretraining script, compare validation scores and memory use across five-minute runs and log experiments in TSV.

Researchers set the rules in `program.md`. The agent edits only `train.py` and weighs validation bits per byte (`val_bpb`) against code complexity when deciding which changes to keep.

### Features

`prepare.py` downloads data, trains a BPE tokenizer and fixes the loading and evaluation logic. The agent can vary architecture, batch size or optimizer and log the commit, metric, memory, status and description in `results.tsv`.

### Requirements

Use one NVIDIA GPU, Python 3.10+ and uv. Upstream tested an H100. The manifest pins PyTorch 2.9.1 and selects the CUDA 12.8 package index.

### Limitations

The five minutes exclude startup and compilation. Token counts vary by hardware, so keep the GPU and evaluation logic fixed and exclude zero-valued rows marked `crash`.

### Getting started

Run `uv sync` and `uv run prepare.py`, then establish a baseline with `uv run train.py`. Ask the agent to read `program.md`, change only the batch size and repeat. Compare `val_bpb` (lower is better) and `peak_vram_mb` across the two runs.

### Review and sources

[2026-12-28 · PR #329](https://github.com/karpathy/autoresearch/pull/329) · PR #329 was updated within the review window. Its update timestamp establishes activity only and does not establish a merge.

The [GitHub API](https://api.github.com/repos/karpathy/autoresearch) snapshot at 2026-12-30T04:01:22.601299Z recorded 103363 stars, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/README.md) · [program.md](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md) · [train.py](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py) · [prepare.py](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py) · [pyproject.toml](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/pyproject.toml)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:29.319475Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "autoresearch",
    "name": "autoresearch",
    "repository": "karpathy/autoresearch",
    "repo_node_id": "R_kgDORgZXsw",
    "category": "ai",
    "summary": {
      "zh-CN": "autoresearch 让智能体按 Markdown 指令修改单卡 GPT 预训练脚本，用每轮五分钟的训练预算比较验证集指标和显存占用，并将实验记录写入 TSV。",
      "en": "autoresearch guides an agent with Markdown instructions to edit a single-GPU GPT pretraining script, compare validation scores and memory use across five-minute runs and log experiments in TSV."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:29.319475Z",
        "en": "2026-12-30T04:01:29.319475Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "研究者在 `program.md` 设定实验规则，智能体只改 `train.py`，根据验证集每字节比特数 `val_bpb` 和代码复杂度判断是否保留改动。",
        "en": "Researchers set the rules in `program.md`. The agent edits only `train.py` and weighs validation bits per byte (`val_bpb`) against code complexity when deciding which changes to keep."
      },
      "source_url": "https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "occurred_at": "2026-12-28T14:34:00Z",
        "url": "https://github.com/karpathy/autoresearch/pull/329",
        "detail": "updatedAt",
        "reviewed_at": "2026-12-30T04:01:29.319475Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #329 的更新时间落在复核窗口内。该记录仅证明近期活动，无法据此判断是否合并。",
          "en": "PR #329 was updated within the review window. Its update timestamp establishes activity only and does not establish a merge."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/README.md"
      },
      {
        "title": "program.md",
        "url": "https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md"
      },
      {
        "title": "train.py",
        "url": "https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py"
      },
      {
        "title": "prepare.py",
        "url": "https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/pyproject.toml"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/karpathy/autoresearch"
      },
      {
        "title": "X 发现来源 / X discovery 1",
        "url": "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28%22claude%20code%22%20OR%20%22agent%20skill%22%20OR%20%22mcp%20server%22%20OR%20%22cli%20tool%22%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "single-gpu-llm-pretraining",
        "autonomous-hyperparameter-search",
        "validation-bits-per-byte",
        "experiment-logging"
      ],
      "inputs": [
        "markdown",
        "source-code",
        "text"
      ],
      "outputs": [
        "text",
        "source-code",
        "sql-tabular-data",
        "system-metrics"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "uv run train.py",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "karpathy/autoresearch",
    "repo_node_id": "R_kgDORgZXsw",
    "stargazers_count": 103363,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:22.601299Z",
    "source_url": "https://api.github.com/repos/karpathy/autoresearch"
  }
}
```

</details>
