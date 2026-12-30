# MiniCPM

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[OpenBMB/MiniCPM](https://github.com/OpenBMB/MiniCPM)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 12127 |
| 评估时间 / Evaluated at | 2026-12-14T16:01:14.023038Z |

## 中文

MiniCPM 是面向端侧智能体的开源大模型系列；当前主模型 MiniCPM5-15B-A2.5B 是稀疏 MoE 模型，可在手机与电脑上本地推理，并兼容 Codex、Claude Code、DeepSeek Harness、WorkBuddy 等 Agent Harness，提供通用工作智能体与编码智能体能力。

它帮助 AI 完成任务的方式是作为本地运行的模型后端：把用户私有数据留在设备上，为智能体提供规划、工具调用与逐步执行的工作/编码能力。

### 主要功能

- 端侧高效推理：在 iPhone 18 Pro Max 上无内存限制时解码速度约 52 tokens/s；约 3GB 内存占用时约 30 tokens/s。基于 LES 1.0 引入原生 prefetch-routing 训练，专家预取预测准确率平均提升约 11%。
- 面向智能体：兼容 Codex、Claude Code、DeepSeek Harness、WorkBuddy 等 Harness，提供通用工作智能体与编码智能体能力，数据保留在本地设备。
- 提供多种权重与量化版本：BF16 最终版以及 Base、Midtrain、SFT 等训练阶段权重；GGUF（llama.cpp / Ollama / LM Studio）、Q3_gud 与 Q4_K_M（llama.cpp-omni）、MLX 4bit（Apple Silicon）、GPTQ 4bit、DSpark 草稿模型及 LiteRT-LM 版本。
- 配套部署与微调 Agent Skills，并给出 Quickstart、Tool Usage & Agentic Integration、API Platform、Running on iOS、GitHub Cookbooks 与 Agent Skills、其他框架支持等文档入口。
- 项目报告的能力密度：以不到 Qwen3.6-35B-A3B 一半的总参数量在综合能力上超过后者；AA-Index 得分 11，位列 20B 以下模型第一；CMO 2026 决赛 123/126 获官方金牌认定，IMO 2026 自评 32 分（金牌线 29）。

### 环境要求

- 模型权重托管在 Hugging Face 与 ModelScope，需按所选格式下载（GGUF、MLX、GPTQ 等）。
- 不同推理后端有各自运行环境：GGUF 可配合 llama.cpp、Ollama 或 LM Studio；Apple Silicon 可用 MLX 4bit 版本；另有 GPTQ 4bit 与 LiteRT-LM 版本可选。
- 端侧推理占用内存随量化格式与设备变化；官方给出的速度数据基于 iPhone 18 Pro Max 与约 3GB 内存占用场景。

### 使用限制

- 官方成绩为项目自报口径；其中 IMO 2026 为项目自行评测（self-evaluation），CMO 为官方决赛金牌认定，AA-Index 排名为榜单快照。
- 多项能力数据来自官方 README 与基准报告，本复核未安装模型或实机运行验证。
- 需要在本地准备与设备内存相匹配的量化权重；完整训练阶段权重与多种量化格式需分别下载。

### 开始使用

1. 从官方 README 的 Model Downloads 表选择 MiniCPM5-15B-A2.5B 的权重格式（如 GGUF 或 Apple Silicon 的 MLX 4bit），在 Hugging Face 或 ModelScope 下载。
2. 按所选格式用对应后端运行：GGUF 配合 llama.cpp / Ollama / LM Studio，Apple Silicon 可用 MLX 版本；具体命令见 README 的 Quickstart 与 Agent Skills。
3. 若要微调或把模型接入智能体，参考仓库提供的部署/微调 Agent Skills 与 Tool Usage & Agentic Integration 文档。

### 收录与来源

AI 任务用途已依据官方 README 核对：该模型专为端侧智能体设计并兼容多种 Agent Harness。Star 为 2026-12-14T16:01:14Z 的快照，达到总量 ≥1000 条件。近期活动：[2026-12-14 · commit](https://github.com/OpenBMB/MiniCPM/commit/29148046773a8a083a690323479c9636fbdffc4e)（Merge pull request #404 from OpenBMB/docs/vllm-stable）。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/OpenBMB/MiniCPM/blob/main/README.md)
- [MiniCPM Tech Report](https://arxiv.org/pdf/2506.07900)
- [MiniCPM Wiki](https://openbmb.cn/docs/)
- [Online Demo](https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo)

## English

MiniCPM is an open-source model family for on-device agents; its current flagship, MiniCPM5-15B-A2.5B, is a sparse MoE model that runs locally on phones and PCs and is compatible with agent harnesses such as Codex, Claude Code, DeepSeek Harness, and WorkBuddy, providing general work-agent and coding-agent capabilities.

It helps AI complete tasks as a locally running model backend: it keeps the user's private data on-device while giving agents planning, tool-calling, and step-by-step work/coding abilities.

### Features

- Efficient on-device inference: about 52 tokens/s on an iPhone 18 Pro Max with no memory constraint, and about 30 tokens/s at roughly 3 GB memory usage. Building on LES 1.0, native prefetch-routing training improves expert-prefetch prediction accuracy by about 11% on average.
- Agent-oriented: compatible with Codex, Claude Code, DeepSeek Harness, and WorkBuddy; provides general work-agent and coding-agent capabilities with data kept on-device.
- Multiple weights and quantizations: BF16 final release plus Base, Midtrain, and SFT checkpoints; GGUF (llama.cpp / Ollama / LM Studio), Q3_gud and Q4_K_M (llama.cpp-omni), MLX 4bit (Apple Silicon), GPTQ 4bit, DSpark draft model, and LiteRT-LM variants.
- Ships deployment and fine-tuning Agent Skills, with documentation entries for Quickstart, Tool Usage & Agentic Integration, API Platform, Running on iOS, GitHub Cookbooks and Agent Skills, and other supported frameworks.
- Reported capability density: outperforms Qwen3.6-35B-A3B in overall capability with less than half its total parameters; AA-Index score 11, first among models under 20B; 123/126 at the CMO 2026 finals with an official gold certification, and 32 on a self-evaluated IMO 2026 (gold cutoff 29).

### Requirements

- Model weights are hosted on Hugging Face and ModelScope; download the chosen format (GGUF, MLX, GPTQ, etc.).
- Each inference backend has its own environment: GGUF works with llama.cpp, Ollama, or LM Studio; Apple Silicon can use the MLX 4bit build; GPTQ 4bit and LiteRT-LM variants are also available.
- On-device memory use depends on the quantization format and device; the published speed figures are based on an iPhone 18 Pro Max at about 3 GB memory usage.

### Limitations

- The reported results are project-reported; the IMO 2026 figure is a self-evaluation, the CMO result is an official finals gold certification, and the AA-Index rank is a benchmark snapshot.
- Capability figures come from the official README and benchmark reports; this review did not install or run the model.
- You need local weights that match your device memory; full training-stage checkpoints and multiple quantization formats are downloaded separately.

### Getting started

1. From the official README's Model Downloads table, choose a MiniCPM5-15B-A2.5B weight format (e.g., GGUF or MLX 4bit for Apple Silicon) and download it from Hugging Face or ModelScope.
2. Run it with the matching backend: GGUF with llama.cpp / Ollama / LM Studio, or the MLX build on Apple Silicon. See the README Quickstart and Agent Skills for exact commands.
3. To fine-tune or plug the model into an agent, use the repository's deployment/fine-tuning Agent Skills and the Tool Usage & Agentic Integration docs.

### Review and sources

The documented AI task use was reviewed against the official README: the model is designed for on-device agents and compatible with multiple agent harnesses. The Star snapshot at 2026-12-14T16:01:14Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-14 · commit](https://github.com/OpenBMB/MiniCPM/commit/29148046773a8a083a690323479c9636fbdffc4e) (Merge pull request #404 from OpenBMB/docs/vllm-stable). This is a documentation review; the upstream project was not installed or run. The cited commit establishes activity within the window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/OpenBMB/MiniCPM/blob/main/README.md)
- [MiniCPM Tech Report](https://arxiv.org/pdf/2506.07900)
- [MiniCPM Wiki](https://openbmb.cn/docs/)
- [Online Demo](https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/OpenBMB/MiniCPM/commit/29148046773a8a083a690323479c9636fbdffc4e) (2026-12-14T08:50:11Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247539173&idx=1&sn=56774b0616bbc1089ebdeef5b4501f0a&chksm=f9a28a2cced5033a52e751dba8c9b8e255d25887b91271d4a811c74df26e9dabe5eaf5aa1ece)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-14T16:01:14.023038Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "minicpm",
    "name": "MiniCPM",
    "repository": "OpenBMB/MiniCPM",
    "repo_node_id": "R_kgDOLK-QqA",
    "category": "ai",
    "summary": {
      "zh-CN": "面向端侧智能体的开源稀疏 MoE 大模型系列（提供 GGUF、MLX、GPTQ 权重与部署技能），可在手机与电脑本地驱动工作与编码智能体。",
      "en": "Open-source sparse MoE LLM series (MiniCPM5-15B-A2.5B in GGUF, MLX, GPTQ, and LiteRT-LM) with deployment skills for local on-device coding and work agents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-14T16:01:14.023038Z",
        "en": "2026-12-14T16:01:14.023038Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向端侧智能体的开源稀疏 MoE 大模型，可在手机与电脑上本地推理，兼容 Codex、Claude Code 等 Agent Harness，提供工作与编码智能体能力。",
        "en": "An open-source sparse MoE model for on-device agents, running locally on phones and PCs and compatible with agent harnesses such as Codex and Claude Code for work and coding tasks."
      },
      "source_url": "https://github.com/OpenBMB/MiniCPM/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/OpenBMB/MiniCPM/commit/29148046773a8a083a690323479c9636fbdffc4e",
        "occurred_at": "2026-12-14T08:50:11Z",
        "reviewed_at": "2026-12-14T16:01:14.023038Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/OpenBMB/MiniCPM/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247539173&idx=1&sn=56774b0616bbc1089ebdeef5b4501f0a&chksm=f9a28a2cced5033a52e751dba8c9b8e255d25887b91271d4a811c74df26e9dabe5eaf5aa1ece"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "agent-skill",
        "python-sdk"
      ],
      "capabilities": [
        "on-device-sparse-moe-llm",
        "prefetch-routing-inference",
        "agent-harness-tool-calling",
        "gguf-mlx-gptq-quantized-weights"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "text"
      ],
      "outputs": [
        "text",
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "apple-silicon",
        "linux",
        "windows",
        "ios",
        "android",
        "cuda-gpu"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "OpenBMB/MiniCPM",
    "repo_node_id": "R_kgDOLK-QqA",
    "stargazers_count": 12127,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-14T16:01:14.023038Z",
    "source_url": "https://api.github.com/repos/OpenBMB/MiniCPM"
  }
}
```

</details>
