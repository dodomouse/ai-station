# PlatformIO Core

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[platformio/platformio-core](https://github.com/platformio/platformio-core)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9747 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

编码智能体可用 `pio run -e` 按配置逐个编译多开发板嵌入式工程环境，比较固件产物和编译错误。

### 主要功能

通过 platformio.ini 指定平台、板型和框架，还可执行单元测试、静态分析并接入持续集成。

### 环境要求

所核对的源码要求 Python 3.9 及以上。首次构建通常需要联网获取工具链和依赖。

### 使用限制

环境名取自项目配置。能否离线编译取决于本地已有的软件包，硬件相关测试仍需目标设备。

### 开始使用

在虚拟环境中运行 `python -m pip install platformio`。在已有工程中选取 platformio.ini 的环境名，例如 `[env:uno]` 对应 `pio run -e uno`。检查构建摘要及生成的固件。

### 收录与来源

[2026-12-28 · Commit 51adc04](https://github.com/platformio/platformio-core/commit/51adc042f209fd76704b7870d848e895f0ea7f40) · 更新示例中的网站和文档链接。 [GitHub API](https://api.github.com/repos/platformio/platformio-core) 在 2026-12-29T08:40:51Z 记录了 9747 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/README.md) · [Run command](https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/platformio/run/cli.py) · [Python package](https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/pyproject.toml)

## English

A coding agent can use `pio run -e` to build each board environment declared in an embedded project and compare firmware artifacts and compiler errors.

### Features

Declare platforms, boards and frameworks in platformio.ini and integrate builds, unit tests and static analysis into CI.

### Requirements

The reviewed source requires Python 3.9+. Initial builds typically need network access to fetch toolchains and dependencies.

### Limitations

Environment names come from project configuration. Offline builds depend on cached packages, and hardware tests still require a device.

### Getting started

Run `python -m pip install platformio` in a virtual environment. In an existing project, select an environment from platformio.ini. For `[env:uno]`, run `pio run -e uno` and inspect the build summary and firmware.

### Review and sources

[2026-12-28 · Commit 51adc04](https://github.com/platformio/platformio-core/commit/51adc042f209fd76704b7870d848e895f0ea7f40) · Updated website and documentation links in the examples. The [GitHub API](https://api.github.com/repos/platformio/platformio-core) snapshot at 2026-12-29T08:40:51Z recorded 9747 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/README.md) · [Run command](https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/platformio/run/cli.py) · [Python package](https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/pyproject.toml)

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
    "id": "platformio-core",
    "name": "PlatformIO Core",
    "repository": "platformio/platformio-core",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTYwNjI5OQ==",
    "category": "development",
    "summary": {
      "zh-CN": "跨平台嵌入式开发命令行工具（pio），通过 platformio.ini 统一管理工具链与依赖，支持多开发板固件编译、单元测试、静态分析与持续集成。",
      "en": "Cross-platform embedded development CLI (pio) managing toolchains, library dependencies, multi-board firmware builds, unit testing, static analysis, and CI."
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
        "zh-CN": "编码智能体可用 `pio run -e` 逐个编译机器人项目中的控制板环境，比较固件产物和编译错误。",
        "en": "A coding agent can use `pio run -e` to build each controller environment in a robotics project and compare firmware artifacts and compiler errors."
      },
      "source_url": "https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/platformio/run/cli.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/platformio/platformio-core/commit/51adc042f209fd76704b7870d848e895f0ea7f40",
        "occurred_at": "2026-12-28T17:46:17Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新示例中的网站和文档链接。",
          "en": "Updated website and documentation links in the examples."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/README.md"
      },
      {
        "title": "Run command",
        "url": "https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/platformio/run/cli.py"
      },
      {
        "title": "Python package",
        "url": "https://github.com/platformio/platformio-core/blob/51adc042f209fd76704b7870d848e895f0ea7f40/pyproject.toml"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "multi-board-firmware-compilation",
        "embedded-toolchain-dependency-management",
        "embedded-unit-testing",
        "firmware-static-analysis-ci"
      ],
      "inputs": [
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "firmware-binary",
        "text"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "embedded-mcu"
      ],
      "callable_entrypoint": "pio run -e uno",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "platformio/platformio-core",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTYwNjI5OQ==",
    "stargazers_count": 9747,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:51Z",
    "source_url": "https://api.github.com/repos/platformio/platformio-core"
  }
}
```

</details>
