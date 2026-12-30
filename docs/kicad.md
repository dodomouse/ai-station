# KiCad

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[KiCad/kicad-source-mirror](https://github.com/KiCad/kicad-source-mirror)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3380 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

KiCad 是通用的跨平台开源电子设计自动化（EDA）套件，涵盖原理图绘制与 PCB 布局；智能体可调用 `kicad-cli pcb drc` 对各类电路板或控制板执行无头设计规则检查，并从 JSON 报告中提取违规项供设计人员复核。

### 主要功能

支持原理图电气规则检查、PCB 设计规则检查和 Gerber 导出。命令行还可以用退出码标记违规。

### 环境要求

安装包含 kicad-cli 的 KiCad，准备板文件及其工程规则。请用 `kicad-cli pcb drc --help` 确认当前版本支持 JSON 报告。

### 使用限制

检查结果取决于配置的约束，无法据此确认控制板的实测电气性能。

### 开始使用

在工程目录将文件名换成实际板文件，运行 `kicad-cli pcb drc --format json --output drc.json --exit-code-violations controller.kicad_pcb`，检查 drc.json 中的位置和违规类型。

### 收录与来源

[2026-12-29 · Commit 4cf7cf4](https://github.com/KiCad/kicad-source-mirror/commit/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25) · 修复撤销禁布区后放置过孔引发的崩溃。 [GitHub API](https://api.github.com/repos/KiCad/kicad-source-mirror) 在 2026-12-29T08:40:51Z 记录了 3380 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/KiCad/kicad-source-mirror/blob/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25/README.md) · [PCB DRC command](https://github.com/KiCad/kicad-source-mirror/blob/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25/kicad/cli/command_pcb_drc.cpp)

## English

KiCad is a general-purpose cross-platform Electronics Design Automation (EDA) suite for schematic capture and PCB layout; an agent can run `kicad-cli pcb drc` on any board revision and extract violations from the JSON report for review.

### Features

Run electrical checks on schematics, check PCB design rules and export Gerbers. The CLI can also signal violations through its exit code.

### Requirements

Install KiCad with kicad-cli and keep the board with its project rules. Run `kicad-cli pcb drc --help` to check that your version supports JSON reports.

### Limitations

Checks use the configured constraints. They cannot establish the board’s measured electrical performance.

### Getting started

From the project directory, substitute your board filename in `kicad-cli pcb drc --format json --output drc.json --exit-code-violations controller.kicad_pcb`. Inspect locations and violation types in drc.json.

### Review and sources

[2026-12-29 · Commit 4cf7cf4](https://github.com/KiCad/kicad-source-mirror/commit/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25) · Fixed a crash when placing a via after undoing a keepout. The [GitHub API](https://api.github.com/repos/KiCad/kicad-source-mirror) snapshot at 2026-12-29T08:40:51Z recorded 3380 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/KiCad/kicad-source-mirror/blob/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25/README.md) · [PCB DRC command](https://github.com/KiCad/kicad-source-mirror/blob/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25/kicad/cli/command_pcb_drc.cpp)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T08:44:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "kicad",
    "name": "KiCad",
    "repository": "KiCad/kicad-source-mirror",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDg0OTk5Mg==",
    "category": "development",
    "summary": {
      "zh-CN": "通用跨平台开源 EDA 套件与 kicad-cli 命令行工具，支持原理图绘制、PCB 布局、DRC JSON 规则检查与 Gerber 制造文件导出。",
      "en": "Cross-platform open-source EDA suite and kicad-cli tool for electronic schematic capture, ERC, PCB layout, automated JSON DRC rule checks, and Gerber fabrication export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T08:44:51Z",
        "en": "2026-12-29T08:44:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可调用 `kicad-cli pcb drc` 检查改版后的控制板，从 JSON 报告中提取违规项交给设计人员复核。",
        "en": "An agent can run `kicad-cli pcb drc` after a controller board revision and extract violations from the JSON report for review."
      },
      "source_url": "https://github.com/KiCad/kicad-source-mirror/blob/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25/kicad/cli/command_pcb_drc.cpp"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/KiCad/kicad-source-mirror/commit/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25",
        "occurred_at": "2026-12-29T08:18:03Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复撤销禁布区后放置过孔引发的崩溃。",
          "en": "Fixed a crash when placing a via after undoing a keepout."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/KiCad/kicad-source-mirror/blob/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25/README.md"
      },
      {
        "title": "PCB DRC command",
        "url": "https://github.com/KiCad/kicad-source-mirror/blob/4cf7cf41f4a032feb8cf0d02b69f708a0ce62b25/kicad/cli/command_pcb_drc.cpp"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "desktop-app",
        "cli"
      ],
      "capabilities": [
        "schematic-capture-and-erc",
        "pcb-layout-design",
        "headless-cli-drc-json-checks",
        "gerber-fabrication-export"
      ],
      "inputs": [
        "cad-step-pcb"
      ],
      "outputs": [
        "cad-step-pcb",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "kicad-cli pcb drc",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "KiCad/kicad-source-mirror",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDg0OTk5Mg==",
    "stargazers_count": 3380,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:51Z",
    "source_url": "https://api.github.com/repos/KiCad/kicad-source-mirror"
  }
}
```

</details>
