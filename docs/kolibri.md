# Kolibri

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[learningequality/kolibri](https://github.com/learningequality/kolibri)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1226 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343530Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

`Kolibri` 是由 Learning Equality 开发的离线优先开源教学与学习平台（MIT 许可证），旨在无需持续互联网连接的课堂、社区或家庭环境中分发和浏览数字化教育资源、管理设备内容并开展课堂教学辅导。

在无外网或弱网教学环境，或与本地 AI 学习辅助工具配合搭建局域网教育节点时，管理员与教师可通过 `Kolibri` 在本地主机或容器中托管课程内容、阅读 EPUB 电子教材，并利用教练插件跟踪和管理学习进度。

### 主要功能

- **离线优先教学与学习工作台**：无需互联网连接即可在本地或局域网浏览器中提供课程学习与教师辅导服务。
- **模块化插件架构**：`pyproject.toml` 内置 `kolibri.plugins.app`、`kolibri.plugins.coach`（课堂教学辅导）、`kolibri.plugins.device`（设备与内容管理）、`kolibri.plugins.epub_viewer`（EPUB 阅读器）及 `kolibri.plugins.default_theme` 等插件入口。
- **多形态分发与 CLI 管理入口**：发布为 PyPI 包 `kolibri`（注册命令行入口 `kolibri = "kolibri.utils.cli:main"`），并在仓库中提供平台打包目录（`platforms/`）与容器化配置（`docker/`、`docker-compose.yml`）。

### 环境要求

- 通过 Python 包运行或参与后端开发时，`pyproject.toml` 要求 `Python >= 3.10, < 3.15`（分类器涵盖 CPython 3.10–3.14 与 PyPy）。
- 终端学习者与教师通过 Web 浏览器访问界面，也可从官方下载页获取对应系统安装包或通过 Docker 部署。
- 参与前端与源码构建需配合 Node.js / `pnpm` 工作区（仓库包含 `package.json` 与 `pnpm-workspace.yaml`）。

### 使用限制

- 平台专注于离线课程分发、电子读物浏览与教学进度管理，本身不内置大语言模型推理引擎。
- 上游仓库 `README.md` 面向贡献开发者编写，终端安装、频道导入与日常管理步骤需参阅官方 Read the Docs 用户手册。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 普通用户与学校部署可前往 [Kolibri 官方下载页](https://learningequality.org/download/) 获取安装包，或通过 `pip install kolibri` 安装 PyPI 发行包。
2. 依照 [Kolibri 用户指南](https://kolibri.readthedocs.io/) 启动本地服务、初始化设备管理员并导入所需离线学习资源或 EPUB 材料。
3. 开发者可克隆仓库并参阅 [开发者文档](http://kolibri-dev.readthedocs.org/en/develop/) 及仓库 `Makefile`、`pyproject.toml` 配置本地前后端测试环境。

### 收录与来源

AI 与数字化教学场景用途已依据官方 `README.md`、`pyproject.toml` 插件清单及顶层工程结构核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（1226），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · Commit c5c1bf9](https://github.com/learningequality/kolibri/commit/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316)（合并 PR #16444）及 [2026-12-14 · Release v0.20.0-beta1](https://github.com/learningequality/kolibri/releases/tag/v0.20.0-beta1)。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/README.md)
- [Python 项目清单 / pyproject.toml](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/pyproject.toml)
- [前端包清单 / package.json](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/package.json)
- [构建脚本 / Makefile](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/Makefile)
- [官方网站 / Official website](https://learningequality.org/kolibri/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/learningequality/kolibri)

## English

`Kolibri` (`learningequality/kolibri`) is an MIT-licensed, offline-first teaching and learning platform built by Learning Equality to deliver digital educational content, EPUB reading materials, and classroom coaching tools without requiring ongoing Internet connectivity.

Schools, community learning labs, and developers building local-first or offline AI-assisted study environments can deploy `Kolibri` on a local machine or LAN server to host educational materials, manage device content, and guide learners through a browser interface.

### Features

- **Offline-first learning and coaching environment**: Enables learners and educators to access digital lessons and classroom management workflows over local devices or LANs without Internet access.
- **Extensible plugin entry-point system**: Declares modular plugins in `pyproject.toml`, including `kolibri.plugins.app`, `kolibri.plugins.coach`, `kolibri.plugins.device`, `kolibri.plugins.epub_viewer`, and `kolibri.plugins.default_theme`.
- **PyPI package, CLI entry point, and container support**: Published on PyPI as `kolibri` (exposing the `kolibri = "kolibri.utils.cli:main"` script) alongside repository `platforms/` packaging and `docker-compose.yml` definitions.

### Requirements

- Running from the Python package requires `Python >= 3.10, < 3.15` (supporting CPython 3.10–3.14 and PyPy per `pyproject.toml`).
- Learners and coaches interact through a web browser; standalone installers are distributed on the official download page and Docker configurations are included in the repository.
- Contributing to frontend and full-stack builds uses the repository's `package.json` and `pnpm-workspace.yaml` toolchain.

### Limitations

- Focused on offline courseware delivery, EPUB viewing, and classroom coaching rather than hosting built-in LLM inference.
- The repository's `README.md` targets software contributors; installation, content configuration, and administrative commands are documented separately in the official User Guide.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Download an installer for your platform from [learningequality.org/download](https://learningequality.org/download/) or install the Python package from PyPI (`pip install kolibri`).
2. Follow the [Kolibri User Guide](https://kolibri.readthedocs.io/) to start the local server, complete initial device setup, and import offline learning channels or EPUB resources.
3. For source development, consult the [Developer Documentation](http://kolibri-dev.readthedocs.org/en/develop/) together with `pyproject.toml` and `Makefile`.

### Review and sources

Educational workflow utility and architecture were reviewed against the official `README.md`, `pyproject.toml` plugin definitions, and repository structure. The Star snapshot at 2026-12-30T05:34:14.618574Z records 1226 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · Commit c5c1bf9](https://github.com/learningequality/kolibri/commit/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316) (merged PR #16444) and [2026-12-14 · Release v0.20.0-beta1](https://github.com/learningequality/kolibri/releases/tag/v0.20.0-beta1).

This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/README.md)
- [Python 项目清单 / pyproject.toml](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/pyproject.toml)
- [前端包清单 / package.json](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/package.json)
- [构建脚本 / Makefile](https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/Makefile)
- [官方网站 / Official website](https://learningequality.org/kolibri/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/learningequality/kolibri)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343530Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "kolibri",
    "name": "Kolibri",
    "repository": "learningequality/kolibri",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0OTk3NjkzOQ==",
    "category": "knowledge",
    "summary": {
      "zh-CN": "支持完全离线运行的开源教学与学习平台（PyPI/Docker/多平台安装包），内置课堂教练辅导、设备内容管理与 EPUB 电子读物阅读插件。",
      "en": "MIT-licensed offline-first teaching and learning platform (Python/PyPI, Docker, and standalone installers) providing local courseware hosting, classroom coaching, device content management, and EPUB viewing."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343530Z",
        "en": "2026-12-30T05:34:22.343530Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为离线与局域网教育场景提供可自托管的数字化教材分发、EPUB 阅读与课堂学习管理平台，可作为本地化智能教学与学习环境的基础设施。",
        "en": "Provides a self-hosted, offline-capable digital curriculum, EPUB viewer, and classroom coaching platform that serves local-first educational deployments and AI-assisted study workflows."
      },
      "source_url": "https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/learningequality/kolibri/commit/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316",
        "occurred_at": "2026-12-29T21:42:23Z",
        "reviewed_at": "2026-12-30T05:34:22.343530Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "默认分支 develop 合并 PR #16444 的提交记录，证明仓库在近 3 个日历月复核窗口内持续维护。",
          "en": "Default-branch merge commit for PR #16444 confirming active repository maintenance within the three-calendar-month review window."
        }
      },
      {
        "type": "release",
        "url": "https://github.com/learningequality/kolibri/releases/tag/v0.20.0-beta1",
        "occurred_at": "2026-12-14T05:48:18Z",
        "reviewed_at": "2026-12-30T05:34:22.343530Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "发布 v0.20.0-beta1 预发布版本，属于复核窗口内的有效发布活动。",
          "en": "Published pre-release v0.20.0-beta1 within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/README.md"
      },
      {
        "title": "Python 项目清单 / pyproject.toml",
        "url": "https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/pyproject.toml"
      },
      {
        "title": "前端包清单 / package.json",
        "url": "https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/package.json"
      },
      {
        "title": "构建脚本 / Makefile",
        "url": "https://github.com/learningequality/kolibri/blob/c5c1bf90ad17bd826abe44e9fa2a8fa0d1375316/Makefile"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://learningequality.org/kolibri/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/learningequality/kolibri"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "web-ui",
        "cli",
        "docker-service"
      ],
      "capabilities": [
        "offline-first-learning-platform",
        "classroom-coaching-workflow",
        "device-and-plugin-management",
        "offline-epub-viewing"
      ],
      "inputs": [
        "text",
        "html-css"
      ],
      "outputs": [
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "cross-platform",
        "docker",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "learningequality/kolibri",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0OTk3NjkzOQ==",
    "stargazers_count": 1226,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/learningequality/kolibri"
  }
}
```

</details>
