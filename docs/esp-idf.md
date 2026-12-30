# ESP-IDF

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[espressif/esp-idf](https://github.com/espressif/esp-idf)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 19871 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

ESP-IDF 是乐鑫面向 ESP32 系列芯片的官方物联网与嵌入式开发框架（基于 FreeRTOS）；编码智能体可用 `idf.py set-target` 与 `idf.py build` 配置并编译嵌入式、无线通信或机器人外设固件，检查引导程序、分区表与应用镜像。

### 主要功能

支持按芯片选择目标、通过 menuconfig 配置功能，并从 FreeRTOS 示例开始开发。

### 环境要求

支持 Windows、Linux 和 macOS。按对应版本指南安装工具链、拉取子模块，并在当前终端加载 ESP-IDF 环境。

### 使用限制

芯片及修订号的支持范围取决于 ESP-IDF 版本。ESP8266 和 ESP8285 使用单独的 RTOS SDK。

### 开始使用

将 `examples/get-started/hello_world` 复制到框架目录外。进入副本，运行 `idf.py set-target esp32` 和 `idf.py build`，在 build 目录检查应用、引导程序与分区表，无需烧录。

### 收录与来源

[2026-12-28 · Commit a49e553](https://github.com/espressif/esp-idf/commit/a49e5531691ca5205c2bba87236967e0823f00cd) · 合并 NAN 对端地址变化时释放旧密钥的修复。 [GitHub API](https://api.github.com/repos/espressif/esp-idf) 在 2026-12-29T08:40:53Z 记录了 19871 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/espressif/esp-idf/blob/a49e5531691ca5205c2bba87236967e0823f00cd/README.md) · [Hello World](https://github.com/espressif/esp-idf/blob/a49e5531691ca5205c2bba87236967e0823f00cd/examples/get-started/hello_world/README.md)

## English

ESP-IDF is Espressif's official FreeRTOS-based embedded development framework for ESP32-series SoCs; a coding agent can run `idf.py set-target` and `idf.py build` to configure and compile IoT, wireless, or robotics peripheral firmware and inspect the resulting images.

### Features

Select a chip target, configure features through menuconfig and start from FreeRTOS examples.

### Requirements

Use Windows, Linux or macOS. Follow the selected release guide to install tools, fetch submodules and activate the ESP-IDF environment in the current shell.

### Limitations

Chip and revision support varies by release. ESP8266 and ESP8285 use a separate RTOS SDK.

### Getting started

Copy `examples/get-started/hello_world` outside the framework tree. In the copy, run `idf.py set-target esp32` and `idf.py build`. Inspect the application, bootloader and partition table under build without flashing a board.

### Review and sources

[2026-12-28 · Commit a49e553](https://github.com/espressif/esp-idf/commit/a49e5531691ca5205c2bba87236967e0823f00cd) · Merged a fix to release stale NAN keys when a peer changes its interface address. The [GitHub API](https://api.github.com/repos/espressif/esp-idf) snapshot at 2026-12-29T08:40:53Z recorded 19871 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/espressif/esp-idf/blob/a49e5531691ca5205c2bba87236967e0823f00cd/README.md) · [Hello World](https://github.com/espressif/esp-idf/blob/a49e5531691ca5205c2bba87236967e0823f00cd/examples/get-started/hello_world/README.md)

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
    "id": "esp-idf",
    "name": "ESP-IDF",
    "repository": "espressif/esp-idf",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NTg5OTQ3Ng==",
    "category": "development",
    "summary": {
      "zh-CN": "乐鑫官方 ESP32 系列嵌入式开发框架与 idf.py CLI，基于 FreeRTOS 支持芯片目标配置、menuconfig 及固件与引导程序编译。",
      "en": "Official Espressif FreeRTOS C/C++ SDK and idf.py CLI for target selection, menuconfig, and compiling firmware, bootloaders, and partition tables for ESP32 SoCs."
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
        "zh-CN": "编码智能体可用 `idf.py build` 编译机器人外围节点的应用，检查指定芯片的构建结果和镜像文件。",
        "en": "A coding agent can run `idf.py build` to compile a robot peripheral application and inspect the resulting images for a selected chip."
      },
      "source_url": "https://github.com/espressif/esp-idf/blob/a49e5531691ca5205c2bba87236967e0823f00cd/examples/get-started/hello_world/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/espressif/esp-idf/commit/a49e5531691ca5205c2bba87236967e0823f00cd",
        "occurred_at": "2026-12-28T11:19:48Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并 NAN 对端地址变化时释放旧密钥的修复。",
          "en": "Merged a fix to release stale NAN keys when a peer changes its interface address."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/espressif/esp-idf/blob/a49e5531691ca5205c2bba87236967e0823f00cd/README.md"
      },
      {
        "title": "Hello World",
        "url": "https://github.com/espressif/esp-idf/blob/a49e5531691ca5205c2bba87236967e0823f00cd/examples/get-started/hello_world/README.md"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "esp32-firmware-compilation",
        "freertos-embedded-development",
        "chip-target-configuration",
        "menuconfig-feature-selection",
        "bootloader-partition-generation"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "embedded-mcu"
      ],
      "callable_entrypoint": "idf.py build",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "espressif/esp-idf",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NTg5OTQ3Ng==",
    "stargazers_count": 19871,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:53Z",
    "source_url": "https://api.github.com/repos/espressif/esp-idf"
  }
}
```

</details>
