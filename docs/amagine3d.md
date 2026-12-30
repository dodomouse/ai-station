# Amagine3D

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[amagine-ai/Amagine3D](https://github.com/amagine-ai/Amagine3D)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5901 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:41.786677Z |

## 中文

Amagine3D 是面向智能硬件结构与外壳设计的开源三维生成系统，支持从自然语言需求、参考图像、关键尺寸与既有几何出发，通过内置 3D 智能体生成保留可编辑 `build123d` Python 源码的装配结构，并导出真实 STEP、STL 与多色 3MF 文件。

### 主要功能

- 先围绕内部元器件排布安装位与接口，再生成外壳、控制按键、散热结构以及带配合间隙与打印公差的多零件盖板、铰链或卡扣。
- 每次生成维护统一语义场景（零件、特征、接口、材料与 BRep 主体），自动校验实测尺寸、壁厚、打印朝向、底板尺寸、连通性、干涉、运动路径碰撞以及导出文件回读。
- 生成等轴测、前、侧、顶、底五视图预览供多模态视觉复核，并支持按需调用本地 `a3d search` 检索外观参考。

### 环境要求

- 需要 Node.js 22.19.0 及以上版本，以及仓库脚本配置的 Python、`build123d` 与 OCP 运行时（通过 `npm run python:setup` 初始化）。
- 需配置支持工具调用的模型 API；若启用五视图视觉审阅，所配模型与网关需具备图像感知能力，可用 `npm run doctor -- --vision` 验证。

### 使用限制

- 当前主要聚焦可打印智能硬件外壳及相关刚性机构结构，搜索摘要仅作参考线索，关键工程尺寸仍须依据元器件图纸或明确假设，生成结果需经工程与打样复核。
- 若 `npm run doctor -- --vision` 失败，说明视觉审阅链路未就绪，不应仅凭渲染成功接受外观结果。

### 开始使用

克隆仓库并安装依赖后，先运行 `npm run python:setup` 初始化 Python CAD 运行时，再执行 `npm run doctor`（或 `npm run doctor -- --vision`）检查环境，随后运行 `npm run dev` 启动本地服务与 Web 界面创建硬件外壳工程。

### 收录与来源

- 近期活动：[2026-11-15 · Issue #27](https://github.com/amagine-ai/Amagine3D/issues/27) 在评估窗口内有更新记录；另有 [2026-10-22 · Commit eca44f2](https://github.com/amagine-ai/Amagine3D/commit/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1)（`feat(agent): enforce preview resource boundaries (#37)`）。
- Star 快照：[GitHub API](https://api.github.com/repos/amagine-ai/Amagine3D) 于 `2026-12-30T04:00:33.931885Z` 记录 5901 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。

[README](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/README.md) · [package.json](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/package.json) · [requirements.txt](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/requirements.txt) · [index.html](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/index.html)

## English

Amagine3D is an open-source 3D hardware design system whose built-in 3D-native agent turns product requirements, reference images, key dimensions, and existing geometry into editable Python/`build123d` assemblies and exports genuine STEP, STL, and profile-bound 3MF files.

### Features

- Starts from internal component mounts and interfaces before building enclosures, controls, thermal structures, and multi-part covers, hinges, or latches with assembly clearances and printing tolerances.
- Tracks a semantic BRep scene and automatically checks measured dimensions, wall thickness, print orientation, build-plate fit, connectivity, interference, rigid motion-path collisions, and exported-file readback.
- Renders five-view previews (isometric, front, side, top, bottom) for multimodal visual review and supports optional `a3d search` lookups for appearance references.

### Requirements

- Node.js 22.19.0+ and the bundled Python `build123d` + OCP runtime initialized via `npm run python:setup`.
- A configured LLM/VLM provider API; five-view visual review requires model and gateway image perception, verifiable via `npm run doctor -- --vision`.

### Limitations

- Currently focused on printable intelligent-hardware enclosures and related rigid mechanisms; engineering dimensions still depend on component drawings or explicit assumptions, and generated CAD requires engineering and physical prototype review.
- If `npm run doctor -- --vision` fails, visual perception review is incomplete and CAD output should not be accepted solely on rendered PNGs.

### Getting started

Clone the repository, install npm dependencies, run `npm run python:setup` to prepare the Python CAD environment, check setup with `npm run doctor` (and `npm run doctor -- --vision` if using visual review), then start the local API and Vite UI with `npm run dev`.

### Review and sources

- Recent activity: [2026-11-15 · Issue #27](https://github.com/amagine-ai/Amagine3D/issues/27) recorded activity within the review window, alongside [2026-10-22 · Commit eca44f2](https://github.com/amagine-ai/Amagine3D/commit/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1) (`feat(agent): enforce preview resource boundaries (#37)`).
- Star snapshot: [GitHub API](https://api.github.com/repos/amagine-ai/Amagine3D) recorded 5901 stars at `2026-12-30T04:00:33.931885Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue.

[README](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/README.md) · [package.json](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/package.json) · [requirements.txt](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/requirements.txt) · [index.html](https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/index.html)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:41.786677Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "amagine3d",
    "name": "Amagine3D",
    "repository": "amagine-ai/Amagine3D",
    "repo_node_id": "R_kgDOT9rZcQ",
    "category": "development",
    "summary": {
      "zh-CN": "基于 build123d 与 OCP 的 3D 硬件外壳智能体与 Web 工作台，从自然语言、参考图和关键尺寸生成可编辑 Python CAD 源码并导出 STEP/STL/3MF。",
      "en": "3D-native hardware CAD agent and web workspace built on build123d and OCP that turns requirements, images, and dimensions into editable Python CAD and STEP/STL/3MF files."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:41.786677Z",
        "en": "2026-12-30T04:00:41.786677Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "内置 3D 智能体可将硬件需求、参考图与尺寸编译为可编辑的 build123d Python 建模代码，执行壁厚与干涉检查并导出 STEP/STL/3MF。",
        "en": "Provides a 3D-native agent workflow that compiles hardware descriptions, reference images, and dimensions into checked, editable build123d Python CAD models and STEP/STL/3MF exports."
      },
      "source_url": "https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/amagine-ai/Amagine3D/issues/27",
        "occurred_at": "2026-11-15T09:29:18Z",
        "reviewed_at": "2026-12-30T04:00:41.786677Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #27 在近三个月评估窗口内有更新活动记录；仅用于证明仓库活跃度。",
          "en": "Issue #27 recorded activity within the three-month review window; establishes repository activity only."
        }
      },
      {
        "type": "commit",
        "url": "https://github.com/amagine-ai/Amagine3D/commit/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1",
        "occurred_at": "2026-10-22T07:42:50Z",
        "reviewed_at": "2026-12-30T04:00:41.786677Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 eca44f2：限制智能体预览资源边界（#37）。",
          "en": "Commit eca44f2: feat(agent): enforce preview resource boundaries (#37)."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/package.json"
      },
      {
        "title": "requirements.txt",
        "url": "https://github.com/amagine-ai/Amagine3D/blob/eca44f28e95e3ead4d6f75a1a41d69016cbc2ae1/requirements.txt"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "web-ui",
        "cli",
        "python-sdk",
        "agent-skill"
      ],
      "capabilities": [
        "hardware-enclosure-parametric-cad",
        "editable-build123d-brep-generation",
        "wall-thickness-and-clearance-checks",
        "step-stl-3mf-manufacturing-export",
        "multimodal-five-view-cad-review"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "cad-step-pcb",
        "source-code"
      ],
      "outputs": [
        "cad-step-pcb",
        "3d-mesh-scene",
        "source-code",
        "image"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "browser"
      ],
      "callable_entrypoint": "npm run dev",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "amagine-ai/Amagine3D",
    "repo_node_id": "R_kgDOT9rZcQ",
    "stargazers_count": 5901,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:33.931885Z",
    "source_url": "https://api.github.com/repos/amagine-ai/Amagine3D"
  }
}
```

</details>
