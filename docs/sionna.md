# sionna

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/sionna](https://github.com/NVlabs/sionna)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1780 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用可组合信道模块模拟通信系统，为接收端学习任务生成加性高斯噪声样本。

### 环境要求

示例环境为 Python 3.11+, PyTorch 2.9+, Sionna PHY。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/sionna/blob/4470fba6d22629b9329416b96464eecf54f0bde6/README.md)。

### 使用限制

需按输入信号的形状和功率尺度设置噪声方差，射线追踪属于独立组件。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/sionna/blob/4470fba6d22629b9329416b96464eecf54f0bde6/src/sionna/phy/channel/awgn.py#L53)，按示例准备输入和参数。入口为 `AWGN()`。
2. 对同一信号改变噪声功率，对比输出误差的统计分布。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/sionna)于 2026-12-30T14:29:20Z 记录 1780 Star，达到 1,000 Star 的收录门槛。[2026-12-08 的提交](https://github.com/NVlabs/sionna/commit/4470fba6d22629b9329416b96464eecf54f0bde6)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Simulate communication channels and generate noisy signals for receiver learning with additive Gaussian noise.

### Requirements

The example uses Python 3.11+, PyTorch 2.9+, Sionna PHY. See the [project guide at the reviewed revision](https://github.com/NVlabs/sionna/blob/4470fba6d22629b9329416b96464eecf54f0bde6/README.md) for setup details.

### Limitations

Set noise variance for the input shape and power scale. Ray tracing is a separate component.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/sionna/blob/4470fba6d22629b9329416b96464eecf54f0bde6/src/sionna/phy/channel/awgn.py#L53) to prepare the inputs and arguments for `AWGN()`.
2. Vary noise power for one signal and compare the error distributions.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/sionna) snapshot at 2026-12-30T14:29:20Z recorded 1780 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-08](https://github.com/NVlabs/sionna/commit/4470fba6d22629b9329416b96464eecf54f0bde6) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sionna",
    "name": "sionna",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/sionna",
    "repo_node_id": "R_kgDOG2bo2A",
    "category": "development",
    "summary": {
      "zh-CN": "用可组合信道模块模拟通信系统，为接收端学习任务生成加性高斯噪声样本。",
      "en": "Simulate communication channels and generate noisy signals for receiver learning with additive Gaussian noise."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用可组合信道模块模拟通信系统，为接收端学习任务生成加性高斯噪声样本。",
        "en": "Simulate communication channels and generate noisy signals for receiver learning with additive Gaussian noise."
      },
      "source_url": "https://github.com/NVlabs/sionna/blob/4470fba6d22629b9329416b96464eecf54f0bde6/src/sionna/phy/channel/awgn.py#L53"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/sionna/commit/4470fba6d22629b9329416b96464eecf54f0bde6",
        "occurred_at": "2026-12-08T12:30:40Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVlabs/sionna/blob/4470fba6d22629b9329416b96464eecf54f0bde6/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/sionna/blob/4470fba6d22629b9329416b96464eecf54f0bde6/src/sionna/phy/channel/awgn.py#L53"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/sionna"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "channel-simulation",
        "noise-modeling"
      ],
      "inputs": [
        "sensor-telemetry"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "AWGN()",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/sionna",
    "stargazers_count": 1780,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/sionna",
    "repo_node_id": "R_kgDOG2bo2A",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
