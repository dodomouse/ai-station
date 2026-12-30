# Zephyr

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 17451 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

Zephyr 是面向资源受限微控制器的可扩展实时操作系统（RTOS），智能体可用 `west build` 为多架构硬件板卡或 QEMU 仿真目标编译固件并捕获控制台输出以验证嵌入式改动。

### 主要功能

小型实时内核支持 Arm、RISC-V 和 x86 等架构。构建时选择目标板以切换硬件配置。

### 环境要求

按入门指南准备 Python、west、CMake、Zephyr 工作区和 SDK。示例需要支持 x86 的 QEMU。

### 使用限制

仿真可验证样例启动和输出，实际传感器接口与时序仍需在相应板卡上验证。

### 开始使用

在 Zephyr 源码根目录执行 `west build -b qemu_x86 samples/hello_world`，然后运行 `west build -t run`，在控制台查找 Hello World。

### 收录与来源

[2026-12-28 · Commit 9628345](https://github.com/zephyrproject-rtos/zephyr/commit/96283452d1fb6c816892f9aef7de88a81f5e5885) · 修复 Doxygen 对含空格的需求文档目录路径的处理。 [GitHub API](https://api.github.com/repos/zephyrproject-rtos/zephyr) 在 2026-12-29T08:40:51Z 记录了 17451 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/README.rst) · [Hello World](https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/samples/hello_world/README.rst) · [Getting started](https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/doc/develop/getting_started/index.rst)

## English

Zephyr is a scalable real-time operating system (RTOS) for resource-constrained microcontrollers; agents can use `west build` to compile firmware for multi-architecture boards or QEMU targets and capture console output to verify changes.

### Features

The small real-time kernel supports Arm, RISC-V and x86 among other architectures. Select the board at build time to switch hardware configurations.

### Requirements

Follow the getting started guide to set up Python, west, CMake, a Zephyr workspace and the SDK. The example needs QEMU with x86 support.

### Limitations

Emulation checks startup and output. Sensor interfaces and timing still require verification on the intended board.

### Getting started

From the Zephyr source root, run `west build -b qemu_x86 samples/hello_world`, then `west build -t run`. Look for Hello World in the console.

### Review and sources

[2026-12-28 · Commit 9628345](https://github.com/zephyrproject-rtos/zephyr/commit/96283452d1fb6c816892f9aef7de88a81f5e5885) · Fixed Doxygen handling of requirements directory paths containing spaces. The [GitHub API](https://api.github.com/repos/zephyrproject-rtos/zephyr) snapshot at 2026-12-29T08:40:51Z recorded 17451 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/README.rst) · [Hello World](https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/samples/hello_world/README.rst) · [Getting started](https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/doc/develop/getting_started/index.rst)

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
    "id": "zephyr",
    "name": "Zephyr",
    "repository": "zephyrproject-rtos/zephyr",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTc3MTQyNQ==",
    "category": "development",
    "summary": {
      "zh-CN": "面向微控制器的可扩展嵌入式实时操作系统（RTOS）与 west 构建测试 CLI，支持 Arm、RISC-V、x86 板卡及 QEMU 仿真验证。",
      "en": "Scalable embedded real-time operating system (RTOS) and west build/run CLI supporting Arm, RISC-V, and x86 microcontrollers plus QEMU firmware emulation."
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
        "zh-CN": "智能体可以用 `west build` 为仿真目标编译应用，再捕获控制台输出，检查嵌入式代码改动。",
        "en": "An agent can use `west build` to compile an application for an emulated target and capture console output to check embedded changes."
      },
      "source_url": "https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/samples/hello_world/README.rst"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/zephyrproject-rtos/zephyr/commit/96283452d1fb6c816892f9aef7de88a81f5e5885",
        "occurred_at": "2026-12-28T20:30:42Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复 Doxygen 对含空格的需求文档目录路径的处理。",
          "en": "Fixed Doxygen handling of requirements directory paths containing spaces."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/README.rst"
      },
      {
        "title": "Hello World",
        "url": "https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/samples/hello_world/README.rst"
      },
      {
        "title": "Getting started",
        "url": "https://github.com/zephyrproject-rtos/zephyr/blob/96283452d1fb6c816892f9aef7de88a81f5e5885/doc/develop/getting_started/index.rst"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "embedded-rtos-kernel",
        "multi-arch-mcu-board-targeting",
        "west-firmware-build-system",
        "qemu-emulated-firmware-testing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary",
        "text"
      ],
      "platforms": [
        "embedded-mcu",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "west build",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "zephyrproject-rtos/zephyr",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTc3MTQyNQ==",
    "stargazers_count": 17451,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:51Z",
    "source_url": "https://api.github.com/repos/zephyrproject-rtos/zephyr"
  }
}
```

</details>
