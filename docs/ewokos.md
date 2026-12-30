# EwokOS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[MisaZhu/ewokos](https://github.com/MisaZhu/ewokos)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4505 |
| 评估时间 / Evaluated at | 2026-12-19T16:07:02.560064Z |

## 中文

EwokOS 是一套面向边缘计算与端侧 AI 的开源微内核操作系统，不是 Linux 或其他系统的分支：内核、用户态服务、图形/窗口系统与原生 C 库均为项目自行编写。它把内核保持精简，文件系统、显示、网络和大部分驱动放在用户态，可按目标组合或替换；并提供 GLES2/EGL、Vulkan、OpenCL 以及兼容 CUDA 驱动接口的 KUDA，在部分适配开发板上运行量化的 Llama、Qwen 模型。

### 主要功能

- 微内核设计：内核处理调度、内存管理、中断、IPC 与进程状态；文件系统、显示、网络与驱动作为用户态服务，可按服务 ID 替换并在运行时重启升级，无需重启系统。
- KUDA 计算层：兼容 `kuInit`/`kuModuleLoad`/`kuLaunchKernel` 等 CUDA 驱动 API，带 CPU 模拟回退与各板级后端；官方 README 给出在 Adreno 690 上量化 Llama-3.2-1B Q4_K_M 约 50 tok/s、Qwen3-4B Q4_K_M 约 15.6 tok/s 的板测结果。
- kudacc：自研类 nvcc 设备编译器，把 `.cu` 编译为多种后端镜像并打包成 `kfatbin`，不依赖 NVIDIA 工具链。
- 兼容子集：`projects/PyTorch` 提供推理优先的 `torch` 子集，`projects/vLLM` 提供带连续批处理、paged KV 与 OpenAI 兼容 HTTP 端点（含 `/v1/chat/completions`，SSE 流式）的服务子集。
- 图形与平台：GLES2/EGL、Vulkan 1.0、OpenCL 1.2；适配 QEMU、树莓派系列、x86、RISC-V、高通 8gen3（Adreno 690）、NVIDIA Jetson Orin Nano 与掌机等目标。

### 环境要求

- 构建按目标机中心组织：`porting.qemu/` 为推荐且最完整的开发目标；`hardwares/` 下含 raspi5、raspix、qcom/8gen3、nvidia/orin.nano、zhihe/a210 等端口。
- 工具链按架构区分：ARM32 用 `arm-none-eabi-`，AArch64 用 `aarch64-none-elf-`，RISC-V 64 用 `riscv64-unknown-elf-`，x86/x86_64 由 `hardwares/x86/` 提供。
- 大型组件在 `projects/` 子模块（浏览器、模拟器、GPU API 栈、llm、PyTorch、vLLM 等），需 `git submodule update --init projects hardwares`。QEMU 流程提供 `make && make run` 的构建—启动—测试闭环。

### 使用限制

- README 明确各目标板的硬件验证深度不同；端侧推理的数字为特定板卡与量化下的板测结果，不能外推到其他硬件。
- 项目也定位为操作系统学习、系统 bring-up 与动手实验平台，部分端口仍在开发中。
- 标准 GPU 路径与 CPU 回退并存，特定 API 子集外的图形/计算会走 CPU 回退。
- 本次为文档复核，未安装或实机运行上游系统；上述性能数字来自 README，不代表本机验证。

### 开始使用

1. 参考[官方 README](https://github.com/MisaZhu/ewokos/blob/master/README.md)克隆仓库，并 `git submodule update --init projects hardwares`。
2. 按[目标支持矩阵](https://github.com/MisaZhu/ewokos/blob/master/README.md)选择 `porting.qemu/`（推荐）或对应 `hardwares/` 目标，遵循该目录自带的 kernel 与 rootfs 构建配方。
3. 按 QEMU 流程执行 `make && make run`，在模拟环境中构建、启动并测试；端侧推理示例见 README 所列 wiki 与 benchmark 文档。

### 收录与来源

AI 任务用途已依据官方 README 与公众号原文核对；Star 为 2026-12-19T16:07:02.560064Z 快照，达到总量 ≥1,000 条件。近期活动：[2026-12-19 · commit](https://github.com/MisaZhu/ewokos/commit/754d3c833f535ccf1677ec21e6da905ba089d791)。本次为文档复核，未安装或运行上游项目；提交只证明窗口内活动，不代表运行验证，许可不作为准入条件。

- [Official README](https://github.com/MisaZhu/ewokos/blob/master/README.md)
- [公众号原文](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247539226&idx=1&sn=1cbcba55d4b161348169504c2f52c978)
- [KUDA wiki 32](https://github.com/MisaZhu/ewokos/blob/master/docs/wiki/32-kuda-graph.md)
- [PyTorch on KUDA (wiki 29)](https://github.com/MisaZhu/ewokos/blob/master/docs/wiki/29-pytorch.md)
- [vLLM on KUDA (wiki 30)](https://github.com/MisaZhu/ewokos/blob/master/docs/wiki/30-vllm.md)

## English

EwokOS is an open-source microkernel operating system built for edge computing and on-device AI. It is not a fork of Linux or any other OS: the kernel, user-space services, GUI/window system and native C library are written from scratch. The kernel stays minimal while filesystems, display, networking and most drivers run in user space and can be composed or replaced per target. It provides GLES2/EGL, Vulkan, OpenCL and a CUDA-driver-compatible layer called KUDA, and runs quantized Llama and Qwen models on supported boards.

### Features

- Microkernel design: the kernel handles scheduling, memory management, interrupts, IPC and process state; filesystems, display, networking and drivers are user-space services that can be re-registered by service ID and restarted at runtime without a reboot.
- KUDA compute layer: compatible with `kuInit`/`kuModuleLoad`/`kuLaunchKernel` and other CUDA driver APIs, with a CPU fallback and per-board backends. The README reports board-measured ~50 tok/s for quantized Llama-3.2-1B Q4_K_M and ~15.6 tok/s for Qwen3-4B Q4_K_M on Adreno 690.
- kudacc: an in-house nvcc-shaped device compiler that turns `.cu` into multiple backend images packed in a `kfatbin`, without an NVIDIA toolchain.
- Compatible subsets: `projects/PyTorch` offers an inference-first `torch` subset, and `projects/vLLM` offers a serving subset with continuous batching, paged KV and an OpenAI-compatible HTTP endpoint (including `/v1/chat/completions` with SSE streaming).
- Graphics and platforms: GLES2/EGL, Vulkan 1.0, OpenCL 1.2; targets include QEMU, Raspberry Pi families, x86, RISC-V, Qualcomm 8gen3 (Adreno 690), NVIDIA Jetson Orin Nano and handhelds.

### Requirements

- Builds are target-centric: `porting.qemu/` is the recommended and most complete development target; `hardwares/` holds raspi5, raspix, qcom/8gen3, nvidia/orin.nano, zhihe/a210 and other ports.
- Toolchains differ by architecture: `arm-none-eabi-` for ARM32, `aarch64-none-elf-` for AArch64, `riscv64-unknown-elf-` for RISC-V 64, with x86/x86_64 served by `hardwares/x86/`.
- Large components live in the `projects/` submodule (browser, emulators, GPU API stacks, llm, PyTorch, vLLM, etc.), requiring `git submodule update --init projects hardwares`. The QEMU flow provides a `make && make run` build–boot–test loop.

### Limitations

- The README states that hardware validation depth varies by board; the on-device inference figures are board measurements for specific boards and quantizations and do not generalize.
- The project is also positioned as a platform for OS learning, system bring-up and hands-on experimentation; some ports remain under development.
- Standard GPU paths coexist with CPU fallbacks, so APIs outside a given GPU subset fall back to CPU.
- This is a documentation review; the upstream OS was not installed or run. The cited performance numbers come from the README, not local validation.

### Getting started

1. Refer to the [official README](https://github.com/MisaZhu/ewokos/blob/master/README.md) to clone the repository and run `git submodule update --init projects hardwares`.
2. Choose `porting.qemu/` (recommended) or a `hardwares/` target from the [support matrix](https://github.com/MisaZhu/ewokos/blob/master/README.md), following that directory's own kernel and rootfs recipes.
3. Follow the QEMU flow with `make && make run` to build, boot and test in an emulator; see the README's wiki and benchmark documents for on-device inference examples.

### Review and sources

The documented AI task use was reviewed against the official README and the WeChat article. The Star snapshot at 2026-12-19T16:07:02.560064Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-19 · commit](https://github.com/MisaZhu/ewokos/commit/754d3c833f535ccf1677ec21e6da905ba089d791). This is a documentation review; the upstream software was not installed or run, and the cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/MisaZhu/ewokos/blob/master/README.md)
- [WeChat article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247539226&idx=1&sn=1cbcba55d4b161348169504c2f52c978)
- [KUDA wiki 32](https://github.com/MisaZhu/ewokos/blob/master/docs/wiki/32-kuda-graph.md)
- [PyTorch on KUDA (wiki 29)](https://github.com/MisaZhu/ewokos/blob/master/docs/wiki/29-pytorch.md)
- [vLLM on KUDA (wiki 30)](https://github.com/MisaZhu/ewokos/blob/master/docs/wiki/30-vllm.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/MisaZhu/ewokos/commit/754d3c833f535ccf1677ec21e6da905ba089d791) (2026-12-19T13:04:24Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247539226&idx=1&sn=1cbcba55d4b161348169504c2f52c978&chksm=f9a289d3ced500c5b04ce3fea18fe9373f7ea3953904730e057c998c5e3db59bba3bc6a0d0a6)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-19T16:07:02.560064Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ewokos",
    "name": "EwokOS",
    "repository": "MisaZhu/ewokos",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjE5NTM5NzI=",
    "category": "ai",
    "summary": {
      "zh-CN": "面向边缘与端侧 AI 的自研微内核操作系统，内置兼容 CUDA 驱动接口的 KUDA 计算层、kudacc 编译器与量化大模型本地推理服务。",
      "en": "Microkernel OS for edge AI with a CUDA-compatible KUDA compute layer, kudacc compiler, and on-device quantized LLM inference via an OpenAI-compatible HTTP subset."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-19T16:07:02.560064Z",
        "en": "2026-12-19T16:07:02.560064Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向边缘与端侧 AI 的开源微内核操作系统，提供 CUDA 兼容的 KUDA 计算层与端侧量化大模型推理能力。",
        "en": "Open-source microkernel operating system for edge and on-device AI, with a CUDA-compatible compute layer and quantized LLM inference."
      },
      "source_url": "https://github.com/MisaZhu/ewokos/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/MisaZhu/ewokos/commit/754d3c833f535ccf1677ec21e6da905ba089d791",
        "occurred_at": "2026-12-19T13:04:24Z",
        "reviewed_at": "2026-12-19T16:07:02.560064Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/MisaZhu/ewokos/blob/master/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247539226&idx=1&sn=1cbcba55d4b161348169504c2f52c978&chksm=f9a289d3ced500c5b04ce3fea18fe9373f7ea3953904730e057c998c5e3db59bba3bc6a0d0a6"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "c-cpp-sdk",
        "cli",
        "http-api"
      ],
      "capabilities": [
        "microkernel-edge-os",
        "cuda-compatible-kuda-runtime",
        "on-device-quantized-llm-inference",
        "openai-compatible-serving",
        "device-kernel-compilation"
      ],
      "inputs": [
        "source-code",
        "model-weights",
        "text"
      ],
      "outputs": [
        "firmware-binary",
        "text",
        "json-yaml"
      ],
      "platforms": [
        "embedded-mcu",
        "cross-platform"
      ],
      "callable_entrypoint": "make && make run",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "MisaZhu/ewokos",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjE5NTM5NzI=",
    "stargazers_count": 4505,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-19T16:07:02.560064Z",
    "source_url": "https://api.github.com/repos/MisaZhu/ewokos"
  }
}
```

</details>
