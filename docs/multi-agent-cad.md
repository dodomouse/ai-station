# MAC (Multi-Agent CAD)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Pan-Chera/Multi-Agent-CAD](https://github.com/Pan-Chera/Multi-Agent-CAD)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1146 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:17.980285Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:05.567509Z |

## 中文

MAC 用多智能体把自然语言尺寸和运动要求转成可编辑的 build123d 零件与装配体，提供命令行和单件网页预览，可导出 STEP、STL、GLB 及装配体 URDF。

### 主要功能

智能体分工规划几何、生成 Python、检查尺寸并修复执行错误。设计人员可以对照生成脚本、测量结果和修复记录，追查某个零件为何偏离要求。

### 环境要求

使用 Python 3.11+。按 README 依次执行 `conda env create -f environment.yml`、`conda activate multi_agent_cad` 和 `pip install --no-deps "aider-chat==0.82.3"`，避免 Aider 覆盖 build123d 所需的 NumPy 2。默认模型服务需配置 `DASHSCOPE_API_KEY`。

### 使用限制

网页端会以当前用户权限执行生成的 Python，宜保留本机监听。装配功能仍属实验阶段，制造或仿真前需检查几何和关节。示例图库未给出提示词成功率。

### 开始使用

在 `multi_agent_cad/config.py` 中将 `USER_REQUEST` 设为 `a 30 mm cube`，运行 `python -m multi_agent_cad.graph`，核对导出的实体尺寸。若要制作固定底座和旋转夹爪组成的铰链夹具，将需求写入环境变量 `MAC_ASSEMBLY_REQUEST` 后运行 `python -m mac_assembly`，在 `assembly_jobs/job_<timestamp>/` 查看零件、装配文件、URDF 和质检报告。

### 收录与来源

[2026-11-04 · Commit fa27907](https://github.com/Pan-Chera/Multi-Agent-CAD/commit/fa279076cf412d90533144702f9b11bc953fa989) · 修改 README 标题和项目说明。 GitHub 在 2026-12-30T04:02:05.567509Z 记录了 1146 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/README.md) · [multi_agent_cad/graph.py](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/multi_agent_cad/graph.py) · [mac_assembly/__main__.py](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/__main__.py) · [pyproject.toml](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/pyproject.toml) · [README_cn.md](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/README_cn.md) · [GitHub API](https://api.github.com/repos/Pan-Chera/Multi-Agent-CAD) · [X 发现渠道 / Discovery on X](https://x.com/home)

## English

MAC turns dimensions and motion requirements in plain language into editable build123d parts and assemblies. It offers a CLI and single-part web preview, with STEP, STL and GLB exports plus URDF for assemblies.

### Features

Agents plan geometry, generate Python, check measurements and repair execution errors. Designers can trace a dimensional discrepancy through the script, measurement reports and repair history.

### Requirements

Use Python 3.11+. Run `conda env create -f environment.yml`, `conda activate multi_agent_cad` and `pip install --no-deps "aider-chat==0.82.3"` to preserve NumPy 2 for build123d. Set `DASHSCOPE_API_KEY` for the default provider.

### Limitations

The web interface runs generated Python with the current user’s permissions. Keep it on loopback. Assembly generation is experimental. Check geometry and joints before fabrication or simulation. Curated examples give no prompt success rate.

### Getting started

Set `USER_REQUEST` in `multi_agent_cad/config.py` to `a 30 mm cube`, run `python -m multi_agent_cad.graph` and check the dimensions of the exported solid. For a hinged clamp, describe a fixed base and rotating jaw in `MAC_ASSEMBLY_REQUEST` and run `python -m mac_assembly`. Inspect the parts, assembly files, URDF and QA artifacts in `assembly_jobs/job_<timestamp>/`.

### Review and sources

[2026-11-04 · Commit fa27907](https://github.com/Pan-Chera/Multi-Agent-CAD/commit/fa279076cf412d90533144702f9b11bc953fa989) · Revised the README title and description. GitHub recorded 1146 stars at 2026-12-30T04:02:05.567509Z, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X link records how the project was found.

[README.md](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/README.md) · [multi_agent_cad/graph.py](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/multi_agent_cad/graph.py) · [mac_assembly/__main__.py](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/__main__.py) · [pyproject.toml](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/pyproject.toml) · [README_cn.md](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/README_cn.md) · [GitHub API](https://api.github.com/repos/Pan-Chera/Multi-Agent-CAD) · [X 发现渠道 / Discovery on X](https://x.com/home)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:17.980285Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "multi-agent-cad",
    "name": "MAC (Multi-Agent CAD)",
    "repository": "Pan-Chera/Multi-Agent-CAD",
    "repo_node_id": "R_kgDOToewog",
    "category": "development",
    "summary": {
      "zh-CN": "MAC 用多智能体把自然语言尺寸和运动要求转成可编辑的 build123d 零件与装配体，提供命令行和单件网页预览，可导出 STEP、STL、GLB 及装配体 URDF。",
      "en": "MAC turns dimensions and motion requirements in plain language into editable build123d parts and assemblies. It offers a CLI and single-part web preview, with STEP, STL and GLB exports plus URDF for assemblies."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:17.980285Z",
        "en": "2026-12-30T04:02:17.980285Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体分工规划几何、生成 Python、检查尺寸并修复执行错误。设计人员可以对照生成脚本、测量结果和修复记录，追查某个零件为何偏离要求。",
        "en": "Agents plan geometry, generate Python, check measurements and repair execution errors. Designers can trace a dimensional discrepancy through the script, measurement reports and repair history."
      },
      "source_url": "https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Pan-Chera/Multi-Agent-CAD/commit/fa279076cf412d90533144702f9b11bc953fa989",
        "occurred_at": "2026-11-04T10:11:29Z",
        "reviewed_at": "2026-12-30T04:02:17.980285Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修改 README 标题和项目说明。",
          "en": "Revised the README title and description."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/README.md"
      },
      {
        "title": "multi_agent_cad/graph.py",
        "url": "https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/multi_agent_cad/graph.py"
      },
      {
        "title": "mac_assembly/__main__.py",
        "url": "https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/__main__.py"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/pyproject.toml"
      },
      {
        "title": "README_cn.md",
        "url": "https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/README_cn.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Pan-Chera/Multi-Agent-CAD"
      },
      {
        "title": "X 发现渠道 / Discovery on X",
        "url": "https://x.com/home"
      }
    ],
    "x_sources": [
      "https://x.com/home"
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "web-ui",
        "http-api"
      ],
      "capabilities": [
        "text-to-cad",
        "build123d-part-generation",
        "assembly-joint-planning",
        "geometry-validation",
        "step-stl-glb-export",
        "urdf-export"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml"
      ],
      "outputs": [
        "source-code",
        "cad-step-pcb",
        "3d-mesh-scene",
        "text"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "python -m multi_agent_cad.graph",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "Pan-Chera/Multi-Agent-CAD",
    "repo_node_id": "R_kgDOToewog",
    "stargazers_count": 1146,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:05.567509Z",
    "source_url": "https://api.github.com/repos/Pan-Chera/Multi-Agent-CAD"
  }
}
```

</details>
