# Kronos

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 49135 |
| 评估时间 / Evaluated at | 2026-12-14T04:00:25.266928Z |

## 中文

Kronos 是面向金融市场「语言」——K 线序列——的开源基础模型家族，使用全球 45 家以上交易所的数据训练。它采用两阶段框架：先用专门的 tokenizer 把连续多维 K 线（OHLCV）量化为分层离散 token，再在其上预训练自回归 Transformer，作为多种量化任务的统一模型。

它帮助 AI 完成金融时序预测任务：给定历史 K 线，预测未来的开高低收、成交量与成交额，也可在多资产间批量推理，并提供在自己的数据上微调的流程。

### 主要功能

- 提供 Kronos-mini/small/base 等开源模型，权重可从 Hugging Face Hub 获取；另有未开源的 large 版本。
- KronosPredictor 封装预处理、归一化、预测与反归一化，几行代码即可从原始数据得到预测结果。
- 支持 predict 与 predict_batch；批量模式要求各序列历史长度与预测长度一致，按 GPU 并行处理。
- 可通过 temperature（T）、top_p、sample_count 控制采样，生成概率性预测路径。
- 提供基于 Qlib 的微调示例（A 股日频数据）：配置、数据预处理、tokenizer 与 predictor 微调、回测四个步骤。
- 提供 BTC/USDT 未来 24 小时预测的在线演示，并发表论文（AAAI 2026）。

### 环境要求

- 必需：Python 3.10 或以上；按 requirements.txt 安装依赖；预训练模型与 tokenizer 从 Hugging Face Hub 下载。
- 可选：GPU（用于多 GPU 微调的 torchrun 与 predict_batch 并行）；微调与回测示例需要 pyqlib 并按 Qlib 指引准备本地数据；若不使用 Comet.ml，设置 use_comet = False。
- 微调所需 Qlib 数据仅用于示例流程，直接预测并不需要；不同数据源或格式需自行适配加载与预处理逻辑。

### 使用限制

- Kronos-small 与 Kronos-base 的 max_context 为 512，超长输入会被自动截断；Kronos-large 未开源。
- 微调与回测管线是演示性示例，并非生产级量化交易系统；采用的 top-K 策略简单，未做组合优化与风险因子中性化，也未精细建模交易成本、滑点与冲击。
- finetune 目录中部分代码注释由 AI 生成，可能有不准确之处，应以代码本身为准。
- 模型输出是原始信号，实盘前通常还需组合优化以隔离纯 alpha。
- 本次为文档复核，未安装或运行上游项目；近期活动为一条 PR 更新记录，不证明模型效果或运行情况。

### 开始使用

1. 安装 Python 3.10+，执行 pip install -r requirements.txt。
2. 从 Hugging Face Hub 加载 tokenizer 与模型（如 NeoQuasar/Kronos-Tokenizer-base 与 NeoQuasar/Kronos-small），用 KronosPredictor(model, tokenizer, max_context=512) 初始化。
3. 准备含 open、high、low、close 列（成交量与成交额可选）的 pandas DataFrame 及历史、未来时间戳，调用 predict 或 predict_batch 得到预测。
4. 如需微调，另装 pyqlib、准备 Qlib 数据并修改 finetune/config.py，依次运行预处理、torchrun 微调与 qlib_test.py 回测。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-14 的快照（49,135），达到总量 ≥1,000 条件。

近期活动：[2026-12-13 · PR](https://github.com/shiyu-coder/Kronos/pull/437)。

本次为文档复核，未安装或运行上游项目。许可不作为准入条件。

- [Official README](https://github.com/shiyu-coder/Kronos/blob/master/README.md)
- [Paper (arXiv)](https://arxiv.org/abs/2508.02739)

## English

Kronos is a family of open-source foundation models for the language of financial markets: K-line sequences. It is trained on data from more than 45 global exchanges and uses a two-stage framework: a specialized tokenizer quantizes continuous multi-dimensional K-lines (OHLCV) into hierarchical discrete tokens, and a large autoregressive Transformer is pre-trained on those tokens as a unified model for diverse quantitative tasks.

It helps AI complete financial time-series forecasting tasks: given historical K-lines, it predicts future OHLCV values, supports batched inference across multiple assets, and provides a pipeline for finetuning on your own data.

### Features

- Ships open models including Kronos-mini, Kronos-small, and Kronos-base, with weights on Hugging Face Hub; a large version is not open-source.
- KronosPredictor wraps preprocessing, normalization, prediction, and inverse normalization, so a few lines turn raw data into forecasts.
- Supports predict and predict_batch; batch mode requires the same lookback and prediction length across series and runs in parallel on GPU.
- Controls sampling with temperature (T), top_p, and sample_count to produce probabilistic forecast paths.
- Provides a Qlib-based finetuning example (A-share daily data): configuration, data preprocessing, tokenizer and predictor finetuning, and backtesting.
- Offers a live demo forecasting BTC/USDT over the next 24 hours, and a published paper (AAAI 2026).

### Requirements

- Required: Python 3.10 or later; dependencies from requirements.txt; pretrained models and tokenizers downloaded from Hugging Face Hub.
- Optional: GPU (for torchrun multi-GPU finetuning and predict_batch parallelism); the finetuning and backtesting example needs pyqlib and local data prepared per the Qlib guide; set use_comet = False if not using Comet.ml.
- Qlib data is only for the example pipeline and is not needed for direct forecasting; adapt loading and preprocessing logic for other data sources or formats.

### Limitations

- Kronos-small and Kronos-base have a max_context of 512 and truncate longer inputs; Kronos-large is not open-source.
- The finetuning and backtesting pipeline is a demonstration, not a production-ready quantitative trading system; its top-K strategy is simple, with no portfolio optimization, risk-factor neutralization, or detailed modeling of transaction costs, slippage, and market impact.
- Some code comments in the finetune directory were AI-generated and may be inaccurate; treat the code itself as authoritative.
- Model outputs are raw signals; a live strategy typically needs portfolio optimization to isolate pure alpha.

### Getting started

1. Install Python 3.10+ and run pip install -r requirements.txt.
2. Load a tokenizer and model from Hugging Face Hub (for example NeoQuasar/Kronos-Tokenizer-base and NeoQuasar/Kronos-small), and initialize with KronosPredictor(model, tokenizer, max_context=512).
3. Prepare a pandas DataFrame with open, high, low, close columns (volume and amount optional) plus historical and future timestamps, then call predict or predict_batch.
4. To finetune, also install pyqlib, prepare Qlib data, edit finetune/config.py, then run preprocessing, torchrun finetuning, and qlib_test.py backtesting.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-14 is 49,135, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-13 · PR](https://github.com/shiyu-coder/Kronos/pull/437).

This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/shiyu-coder/Kronos/blob/master/README.md)
- [Paper (arXiv)](https://arxiv.org/abs/2508.02739)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/shiyu-coder/Kronos/pull/437) (2026-12-13T22:05:28Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-14T04:00:25.266928Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "kronos",
    "name": "Kronos",
    "repository": "shiyu-coder/Kronos",
    "repo_node_id": "R_kgDOPEtKuQ",
    "category": "ai",
    "summary": {
      "zh-CN": "面向金融 K 线序列的开源基础模型与 KronosPredictor Python 接口，支持 OHLCV 概率时序预测及 Qlib 微调与回测流程。",
      "en": "Financial candlestick foundation model and Python KronosPredictor SDK for probabilistic single- or batch-asset OHLCV forecasting with Qlib fine-tuning and backtesting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-14T04:00:25.266928Z",
        "en": "2026-12-14T04:00:25.266928Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向金融 K 线序列的开源基础模型，用于 OHLCV 时序预测，并提供微调与回测流程。",
        "en": "Open-source foundation model for financial candlestick sequences, used for OHLCV forecasting with finetuning and backtesting pipelines."
      },
      "source_url": "https://github.com/shiyu-coder/Kronos/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/shiyu-coder/Kronos/pull/437",
        "occurred_at": "2026-12-13T22:05:28Z",
        "reviewed_at": "2026-12-14T04:00:25.266928Z",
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
        "url": "https://github.com/shiyu-coder/Kronos/blob/master/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "finance-quant-research",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "candlestick-ohlcv-forecasting",
        "hierarchical-kline-tokenization",
        "probabilistic-trajectory-sampling",
        "multi-asset-batch-gpu-inference",
        "qlib-finetuning-and-backtesting"
      ],
      "inputs": [
        "sql-tabular-data",
        "model-weights"
      ],
      "outputs": [
        "sql-tabular-data",
        "model-weights"
      ],
      "platforms": [
        "cross-platform",
        "cuda-gpu"
      ],
      "callable_entrypoint": "KronosPredictor",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "shiyu-coder/Kronos",
    "repo_node_id": "R_kgDOPEtKuQ",
    "stargazers_count": 49135,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-14T04:00:25.266928Z",
    "source_url": "https://api.github.com/repos/shiyu-coder/Kronos"
  }
}
```

</details>
