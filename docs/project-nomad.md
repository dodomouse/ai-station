# Project NOMAD

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Crosstalk-Solutions/project-nomad](https://github.com/Crosstalk-Solutions/project-nomad)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 46374 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343504Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

Project NOMAD（`Crosstalk-Solutions/project-nomad`，Apache-2.0 许可）是面向离线环境自托管的知识、教育与本地 AI 服务器。它通过基于浏览器的管理控制台（Command Center）与后端 API 统一编排 Docker 容器化工具和离线知识馆藏，无需互联网即可在自有硬件上运行。

系统整合了基于 Ollama（或 LM Studio、`llama.cpp` 等兼容 OpenAI API 推理后端）与 Qdrant 向量检索的本地 RAG 知识库问答、Kiwix 离线维基百科与医学/电子书资料库、Kolibri 可汗学院课程学习平台、ProtoMaps 离线地图、FlatNotes 笔记以及 CyberChef 数据工具。

### 主要功能

- **带本地知识库（RAG）的离线 AI 助手**：支持接入本地 Ollama 或任意兼容 OpenAI API 的本地推理服务（如 LM Studio、`llama.cpp`），配合文档上传与 Qdrant 语义检索在断网环境下进行文档问答。
- **离线百科、课程与地图馆藏**：集成 Kiwix（离线 Wikipedia、医学参考书与电子书）、Kolibri（支持学习进度跟踪的可汗学院课程）、ProtoMaps（区域离线地图）、FlatNotes 本地笔记与 CyberChef 数据处理工具。
- **Command Center 统一容器编排与 Supply Depot 应用目录**：通过管理后台（`admin/adonisrc.ts`、`admin/ace.js`）提供首次配置向导、精选内容集合（`collections/`）、一键应用商店（PDF 工具、文件浏览、电子书库等及自定义容器）、硬件基准测试与计划任务自动更新。

### 环境要求

- 原生一键安装脚本面向 **Debian 系 Linux 操作系统**（上游推荐 Ubuntu 26.04 LTS，同时支持 Ubuntu 24.04 LTS 与 Debian 12；Windows 用户可通过社区维护的 WSL2 + Docker 指南部署）。
- 需要 `sudo` / `root` 权限（用于执行 `install/install_nomad.sh`）以及 Docker / Docker Compose 运行时。
- NOMAD 核心管理端本身约占用 **5 GB 磁盘空间与不足 1 GB 内存**；后续下载的离线百科/课程包会显著增加磁盘需求，启用本地 AI 助手则会提高内存与算力需求。

### 使用限制

- 快速安装脚本（`install/install_nomad.sh`）仅支持 Debian 系发行版，非 Debian 环境需按高级安装方式使用 Docker Compose 手动配置。
- 首次下载容器镜像、精选内容包与本地模型权重时仍需联网，下载完成后方可完全离线运行。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在 Ubuntu / Debian 主机上获取并审阅安装脚本 [`install/install_nomad.sh`](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/install/install_nomad.sh)（或参考官方 [安装文档](https://www.projectnomad.us/install) 采用 Docker Compose 模板 `docker compose up -d` 部署）。
2. 安装完成后通过浏览器访问 `http://localhost:8080`（或局域网 `http://DEVICE_IP:8080`）打开 Command Center，按引导向导选择需要离线保存的百科、课程与地图集合。
3. 如需本地 AI 问答，在管理台中启用或连接 Ollama / OpenAI 兼容推理后端并上传本地文档建立 Qdrant 检索索引；后续可通过 `install/start_nomad.sh`、`install/stop_nomad.sh` 与 `install/update_nomad.sh` 管理服务生命周期。

### 收录与来源

AI 时代任务可用性已依据官方 README、`package.json`、`Dockerfile` 与 `install/`、`admin/` 源码路径核对：可在无公网或边缘教学环境中一站式编排本地 LLM + Qdrant RAG 知识库与离线百科、课程服务。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（46374），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/Crosstalk-Solutions/project-nomad/commit/703ba5e990513b77ffd1c85bac87300d879944d3)（`docs(release): finalize v1.37.0 release notes [skip ci]`，对应同日发布的 [`v1.37.0`](https://github.com/Crosstalk-Solutions/project-nomad/releases/tag/v1.37.0)）。

本次为文档复核，未安装或运行上游项目。所引提交与版本记录仅作为复核窗口内的仓库维护活动证据，不代表实机运行验证。许可不作为本次准入条件（上游采用 Apache-2.0 许可）。

- [官方 README / Official README](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/README.md)
- [包清单 / package.json](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/package.json)
- [容器构建文件 / Dockerfile](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/Dockerfile)
- [安装脚本 / install/install_nomad.sh](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/install/install_nomad.sh)
- [管理端入口 / admin/ace.js](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/admin/ace.js)
- [官方网站 / Official website](https://www.projectnomad.us)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Crosstalk-Solutions/project-nomad)

## English

Project NOMAD (`Crosstalk-Solutions/project-nomad`, Apache-2.0) is a self-contained, offline-first knowledge, education, and local AI server that runs on user-owned hardware with no internet connection required after setup.

Its browser-based management UI ("Command Center") and API orchestrate containerized applications via Docker—combining local AI chat and Qdrant-backed RAG with offline Wikipedia and e-books (Kiwix), Khan Academy courses (Kolibri), regional maps (ProtoMaps), note-taking (FlatNotes), and data analysis utilities (CyberChef).

### Features

- **Local AI chat with Qdrant RAG knowledge base**: Integrates local LLM chat powered by Ollama or OpenAI-API-compatible runtimes (such as LM Studio or `llama.cpp`) with document upload and semantic retrieval over Qdrant.
- **Bundled offline library, courses, and maps**: Orchestrates Kiwix (offline Wikipedia, medical references, and e-books), Kolibri (Khan Academy courses with progress tracking), ProtoMaps (downloadable regional maps), FlatNotes, and CyberChef.
- **Command Center, Setup Wizard, and Supply Depot**: Provides guided initial setup with curated content collections (`collections/`), a one-click Docker app catalog ("Supply Depot") with custom container support, hardware benchmarking, and opt-in scheduled updates.

### Requirements

- Native terminal installation targets **Debian-based Linux distributions** (Ubuntu 26.04 LTS recommended; Ubuntu 24.04 LTS and Debian 12 supported; Windows is supported via a community WSL2 + Docker guide).
- Requires `sudo` / `root` privileges for the quick installer (`install/install_nomad.sh`) and Docker / Docker Compose.
- Base NOMAD services require roughly **5 GB of disk and under 1 GB of RAM**, while downloaded offline content collections and the optional local AI Assistant require additional storage and memory.

### Limitations

- The automated `install/install_nomad.sh` script is restricted to Debian-based OS environments; other hosts must configure and run the Docker Compose stack manually.
- Initial downloading of Docker images, offline content packs, and local LLM weights requires internet connectivity before taking the server offline.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. On a supported Ubuntu or Debian host, inspect [`install/install_nomad.sh`](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/install/install_nomad.sh) and follow the [Installation Guide](https://www.projectnomad.us/install) (or customize the upstream Docker Compose template and run `docker compose up -d`).
2. Open `http://localhost:8080` (or `http://DEVICE_IP:8080`) in a browser to launch the Command Center setup wizard and select offline collections.
3. Configure Ollama or an OpenAI-compatible local inference server for RAG document chat, and manage the installation with `install/start_nomad.sh`, `install/stop_nomad.sh`, and `install/update_nomad.sh`.

### Review and sources

AI-era task usability was reviewed against the official README, `package.json`, `Dockerfile`, and SHA-pinned `admin/` and `install/` scripts: Project NOMAD packages local Ollama/OpenAI-compatible RAG chat (Qdrant) together with offline encyclopedias and structured K-12/self-study coursework in a single self-hosted server. The Star snapshot at 2026-12-30T05:34:14.618574Z records 46374 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/Crosstalk-Solutions/project-nomad/commit/703ba5e990513b77ffd1c85bac87300d879944d3) (`docs(release): finalize v1.37.0 release notes [skip ci]`, alongside release [`v1.37.0`](https://github.com/Crosstalk-Solutions/project-nomad/releases/tag/v1.37.0)).

This is a documentation review; the upstream software was not installed or run. The cited commit and release establish repository activity within the review window only, not runtime validation. Licensing is not an admission criterion (upstream uses Apache-2.0).

- [官方 README / Official README](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/README.md)
- [包清单 / package.json](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/package.json)
- [容器构建文件 / Dockerfile](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/Dockerfile)
- [安装脚本 / install/install_nomad.sh](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/install/install_nomad.sh)
- [管理端入口 / admin/ace.js](https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/admin/ace.js)
- [官方网站 / Official website](https://www.projectnomad.us)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Crosstalk-Solutions/project-nomad)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343504Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "project-nomad",
    "name": "Project NOMAD",
    "repository": "Crosstalk-Solutions/project-nomad",
    "repo_node_id": "R_kgDOPBI6Sw",
    "category": "knowledge",
    "summary": {
      "zh-CN": "基于 Docker 编排的离线优先知识、教育与本地 AI 服务器（Apache-2.0），在浏览器控制台中整合 Ollama/OpenAI 兼容本地大模型与 Qdrant RAG 文档问答、Kiwix 离线维基百科、Kolibri 可汗学院课程及 ProtoMaps 离线地图。",
      "en": "Apache-2.0 offline-first knowledge, education, and local AI server orchestrating Ollama/OpenAI-compatible RAG chat (Qdrant), offline Wikipedia/e-books (Kiwix), Khan Academy courses (Kolibri), and offline maps (ProtoMaps) via Docker."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343504Z",
        "en": "2026-12-30T05:34:22.343504Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供可完全离线运行的本地 LLM（Ollama 或 OpenAI 兼容后端）与 Qdrant 向量知识库 RAG 问答服务，并与离线百科和课程资料集成。",
        "en": "Provides a self-hosted offline AI chat and Qdrant vector RAG workspace powered by Ollama or OpenAI-compatible local inference alongside offline encyclopedias and educational courses."
      },
      "source_url": "https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Crosstalk-Solutions/project-nomad/commit/703ba5e990513b77ffd1c85bac87300d879944d3",
        "occurred_at": "2026-12-29T00:07:16Z",
        "reviewed_at": "2026-12-30T05:34:22.343504Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 v1.37.0 发布说明定稿提交（docs(release): finalize v1.37.0 release notes），证明近三个日历月复核窗口内存在仓库维护活动，不代表实机运行验证。",
          "en": "Recorded v1.37.0 release-notes commit establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/package.json"
      },
      {
        "title": "容器构建文件 / Dockerfile",
        "url": "https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/Dockerfile"
      },
      {
        "title": "安装脚本 / install/install_nomad.sh",
        "url": "https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/install/install_nomad.sh"
      },
      {
        "title": "管理端入口 / admin/ace.js",
        "url": "https://github.com/Crosstalk-Solutions/project-nomad/blob/703ba5e990513b77ffd1c85bac87300d879944d3/admin/ace.js"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://www.projectnomad.us"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/Crosstalk-Solutions/project-nomad"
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
        "http-api",
        "docker-service",
        "cli"
      ],
      "capabilities": [
        "offline-knowledge-and-education-server",
        "local-llm-rag-chat-with-qdrant",
        "offline-wikipedia-kiwix-and-kolibri-courses",
        "offline-regional-maps-and-notes",
        "containerized-offline-app-orchestration"
      ],
      "inputs": [
        "natural-language-prompt",
        "pdf-document",
        "markdown",
        "text"
      ],
      "outputs": [
        "text",
        "html-css",
        "vector-embedding"
      ],
      "platforms": [
        "linux",
        "docker",
        "browser"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-docker",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Crosstalk-Solutions/project-nomad",
    "repo_node_id": "R_kgDOPBI6Sw",
    "stargazers_count": 46374,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/Crosstalk-Solutions/project-nomad"
  }
}
```

</details>
