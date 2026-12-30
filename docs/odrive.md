# ODrive

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[odriverobotics/ODrive](https://github.com/odriverobotics/ODrive)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 3909 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

维护旧机器人时，编码智能体可在 `Firmware` 目录运行 `make`，检查指定板型的固件能否编译，并核对生成的接口。

### 主要功能

构建流程调用 Tup 编译固件，并从接口定义生成 Python 和 Arduino 枚举以及 CAN 数据库。

### 环境要求

准备 Make、Tup、Arm GNU 交叉编译器、Python 3 和开发指南列出的依赖。

### 使用限制

上游已停止积极开发此处的 v3.x 固件，且不推荐新设计采用该系列。Pro、S1 和 Micro 的固件源码未在此公开。

### 开始使用

进入 `Firmware`，复制 `tup.config.default` 为 `tup.config`，按目标板修订号和电压版本配置 `CONFIG_BOARD_VERSION`。运行 `make`，检查 `build/ODriveFirmware.elf`。本步无需连接电机或烧录。

### 收录与来源

[2026-10-23 · PR #772](https://github.com/odriverobotics/ODrive/pull/772) · 社区提交了关于应用固件和编码器校准的 PR，现已关闭。 [GitHub API](https://api.github.com/repos/odriverobotics/ODrive) 在 2026-12-29T08:40:51Z 记录了 3909 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/README.md) · [Firmware build](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Makefile) · [Developer guide](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/docs/developer-guide.rst)

## English

For legacy robots, a coding agent can run `make` in `Firmware` to check the build for a specific board and review generated interfaces.

### Features

The build invokes Tup to compile firmware and generates Python and Arduino enums and a CAN database from interface definitions.

### Requirements

Install Make, Tup, the Arm GNU cross-compiler, Python 3 and the dependencies listed in the developer guide.

### Limitations

Upstream has stopped active development of this v3.x firmware and discourages new designs using those boards. Pro, S1 and Micro firmware sources are unavailable here.

### Getting started

In `Firmware`, copy `tup.config.default` to `tup.config` and set `CONFIG_BOARD_VERSION` for the intended revision and voltage variant. Run `make` and inspect `build/ODriveFirmware.elf`. No motor or flashing is needed.

### Review and sources

[2026-10-23 · PR #772](https://github.com/odriverobotics/ODrive/pull/772) · A community PR proposed changes to application firmware and encoder calibration. It has since closed. The [GitHub API](https://api.github.com/repos/odriverobotics/ODrive) snapshot at 2026-12-29T08:40:51Z recorded 3909 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/README.md) · [Firmware build](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Makefile) · [Developer guide](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/docs/developer-guide.rst)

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
    "id": "odrive",
    "name": "ODrive",
    "repository": "odriverobotics/ODrive",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NzA2MTYxOQ==",
    "category": "automation",
    "summary": {
      "zh-CN": "面向旧款 ODrive v3.x 无刷电机控制器的开源固件与接口生成工程，支持交叉编译 Arm 固件并导出 Python/Arduino 枚举与 CAN 定义。",
      "en": "Open-source firmware build tree and host interface generator for legacy ODrive v3.x brushless motor controllers, compiling Arm ELF binaries and Python/CAN definitions."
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
        "zh-CN": "维护旧机器人时，编码智能体可在 `Firmware` 目录运行 `make`，检查指定板型的固件能否编译，并核对生成的接口。",
        "en": "For legacy robots, a coding agent can run `make` in `Firmware` to check the build for a specific board and review generated interfaces."
      },
      "source_url": "https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Makefile"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/odriverobotics/ODrive/pull/772",
        "occurred_at": "2026-10-23T03:59:17Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "社区提交了关于应用固件和编码器校准的 PR，现已关闭。",
          "en": "A community PR proposed changes to application firmware and encoder calibration. It has since closed."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/README.md"
      },
      {
        "title": "Firmware build",
        "url": "https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Makefile"
      },
      {
        "title": "Developer guide",
        "url": "https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/docs/developer-guide.rst"
      }
    ],
    "ai_profile": {
      "subdomain": "embedded-firmware-eda",
      "interfaces": [
        "cli",
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "bldc-motor-controller-firmware",
        "arm-cortex-cross-compilation",
        "can-dbc-interface-generation",
        "python-arduino-host-bindings"
      ],
      "inputs": [
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "firmware-binary",
        "source-code"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "embedded-mcu"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-hardware-device",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "odriverobotics/ODrive",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NzA2MTYxOQ==",
    "stargazers_count": 3909,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:51Z",
    "source_url": "https://api.github.com/repos/odriverobotics/ODrive"
  }
}
```

</details>
