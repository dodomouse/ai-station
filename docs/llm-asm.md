# llm.asm

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5732 |
| 评估时间 / Evaluated at | 2026-12-04T16:00:23.540355Z |

## 中文

llm.asm 用纯 x86-64 汇编实现大模型推理与小模型训练，零 libc、零运行时依赖。仓库包含 Qwen3-0.6B 推理程序、可启动的裸机 OS、Mini-GPT 训练器等多个阶段的实现。

它帮助 AI 项目在没有 Python、PyTorch 或动态库的环境下运行模型推理与训练，可用于探索底层推理实现和在受限环境部署。

### 主要功能

- 纯 x86-64 NASM 编写 Qwen3-0.6B 静态 ELF 推理程序，支持终端多轮对话和思考模式。
- 从零实现的 Mini-GPT 训练器，带 80x24 盲文 TUI 显示训练曲线，可保存检查点继续训练。
- 可启动的裸机 OS，将模型打入启动镜像，可在 QEMU、KVM、Proxmox 中运行。
- 提供权重转换脚本，将模型导出为 .asmbin 格式供推理程序使用。
- 另有 Ring -1 SVM hypervisor、Linux eBPF LSM、零应用临时 OS 等阶段实现。

### 环境要求

- 需要支持 AVX2、FMA、F16C 的 x86-64 CPU，以及 nasm 和 GNU binutils（ld、objcopy）。
- 裸机 OS 与 ISO 构建需要 grub-mkrescue 相关包（grub-pc-bin、grub-efi-amd64-bin、mtools、xorriso）和 qemu-system-x86_64。
- 离线权重导出可使用 Python（numpy，可选 torch/transformers）。模型权重需另行下载。

### 使用限制

- 程序体积不含模型权重；Qwen3-0.6B 转换后约 613.66 MiB，需单独获取。
- 部分阶段对 CPU 指令集有特殊要求，SSE2 或 AVX1 需按文档指定构建选项。
- Ring -1 阶段需要 AMD SVM + NPT 和内核头文件；eBPF 阶段针对 Linux 6.12。
- 文档中的性能数值为作者在当前硬件上的测量，不代表其他环境结果。

### 开始使用

1. 克隆仓库并运行 make all 构建推理程序、裸机 OS 和训练器。
2. 按 01-qwen3-inference/README.md 用 export_weights.py 将 Qwen3-0.6B 权重转换为 .asmbin。
3. 运行 ./build/asm-llm -m models/qwen3-0.6b-q8_0.asmbin --chat -t 16 启动对话。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-04T16:00:23Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-12-03 · commit](https://github.com/alesha-pro/llm.asm/commit/2e5203d79786854dc5388ff23b22050958cd31f4)。合并 PR #94（usb2ps2-all）。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件。

- [Official README](https://github.com/alesha-pro/llm.asm/blob/main/README.md)

## English

llm.asm implements LLM inference and small-model training in pure x86-64 assembly, with zero libc and zero runtime dependencies. The repository contains a Qwen3-0.6B inference program, a bootable bare-metal OS, a Mini-GPT trainer, and other phases.

It helps AI projects run model inference and training without Python, PyTorch, or dynamic libraries, for exploring low-level inference and deploying in constrained environments.

### Features

- Pure x86-64 NASM Qwen3-0.6B static ELF inference program with terminal chat and thinking mode.
- From-scratch Mini-GPT trainer with an 80x24 Braille TUI loss curve and checkpoint save/resume.
- Bootable bare-metal OS that bundles the model into a boot image for QEMU, KVM, and Proxmox.
- Weight export script producing .asmbin files for the inference program.
- Additional phases including a Ring -1 SVM hypervisor, Linux 6.12 eBPF LSM, and a zero-app ephemeral OS.

### Requirements

- x86-64 CPU with AVX2, FMA, and F16C, plus nasm and GNU binutils (ld, objcopy).
- Bare-metal OS and ISO builds need grub-mkrescue packages (grub-pc-bin, grub-efi-amd64-bin, mtools, xorriso) and qemu-system-x86_64.
- Offline weight export can use Python (numpy, optional torch/transformers). Model weights are downloaded separately.

### Limitations

- The program size excludes model weights; Qwen3-0.6B is about 613.66 MiB after conversion and must be fetched separately.
- Some phases require specific CPU instruction sets; SSE2 or AVX1 need the documented build options.
- The Ring -1 phase needs AMD SVM + NPT and kernel headers; the eBPF phase targets Linux 6.12.
- Performance figures are the author's measurements on specific hardware and do not represent other environments.

### Getting started

1. Clone the repository and run make all to build the inference program, bare-metal OS, and trainer.
2. Follow 01-qwen3-inference/README.md to convert Qwen3-0.6B weights to .asmbin with export_weights.py.
3. Run ./build/asm-llm -m models/qwen3-0.6b-q8_0.asmbin --chat -t 16 to start chatting.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-04T16:00:23Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-03 · commit](https://github.com/alesha-pro/llm.asm/commit/2e5203d79786854dc5388ff23b22050958cd31f4), merging PR #94 (usb2ps2-all).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/alesha-pro/llm.asm/blob/main/README.md)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/alesha-pro/llm.asm/commit/2e5203d79786854dc5388ff23b22050958cd31f4) (2026-12-03T15:43:10Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538941&idx=1&sn=6c04462ac32a533255973dcb78036af3&chksm=f9a28b34ced50222ef78da88436873f703781bbe9850faf73fb86597063f5adfbb903ef2bdf7)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-04T16:00:23.540355Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "llm-asm",
    "name": "llm.asm",
    "repository": "alesha-pro/llm.asm",
    "repo_node_id": "R_kgDOV7QhCQ",
    "category": "ai",
    "summary": {
      "zh-CN": "纯 x86-64 汇编大模型推理与 Mini-GPT 训练实现（含 asm-llm 静态 ELF 与裸机镜像），零依赖运行 Qwen3-0.6B。",
      "en": "Pure x86-64 NASM assembly LLM runtime and Mini-GPT trainer (asm-llm CLI and bootable bare-metal OS) running Qwen3-0.6B with zero libc or Python dependencies."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-04T16:00:23.540355Z",
        "en": "2026-12-04T16:00:23.540355Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用纯 x86-64 汇编实现大模型推理与小模型训练，零 libc、零运行时依赖。",
        "en": "LLM inference and small-model training in pure x86-64 assembly, with zero libc and zero runtime dependencies."
      },
      "source_url": "https://github.com/alesha-pro/llm.asm/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/alesha-pro/llm.asm/commit/2e5203d79786854dc5388ff23b22050958cd31f4",
        "occurred_at": "2026-12-03T15:43:10Z",
        "reviewed_at": "2026-12-04T16:00:23.540355Z",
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
        "url": "https://github.com/alesha-pro/llm.asm/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA==&mid=2247538941&idx=1&sn=6c04462ac32a533255973dcb78036af3&chksm=f9a28b34ced50222ef78da88436873f703781bbe9850faf73fb86597063f5adfbb903ef2bdf7"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "x86-64-assembly-llm-inference",
        "zero-dependency-static-elf",
        "bare-metal-bootable-llm",
        "mini-gpt-tui-training",
        "asmbin-weight-conversion"
      ],
      "inputs": [
        "model-weights",
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "./build/asm-llm -m models/qwen3-0.6b-q8_0.asmbin --chat -t 16",
      "constraints": [
        "linux-only",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "alesha-pro/llm.asm",
    "repo_node_id": "R_kgDOV7QhCQ",
    "stargazers_count": 5732,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-04T16:00:23.540355Z",
    "source_url": "https://api.github.com/repos/alesha-pro/llm.asm"
  }
}
```

</details>
