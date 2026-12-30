# Rattle

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[anthropics/rattle](https://github.com/anthropics/rattle)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 24366 |
| 评估时间 / Evaluated at | 2026-12-20T16:00:25.119846Z |

## 中文

Rattle 是一门类 Rust 的依赖类型编程语言，目标是把通用程序从源码一路验证到目标处理器上运行的字节。它以默认内存安全为基础，可扩展到大型系统的功能正确性证明，并显式声明对环境的假设。该项目由 Anthropic 开源，设计重点是让更强的 AI 模型协助补全复杂实现的数学证明，面向 LLM 编写大部分代码的场景。

它帮助 AI 完成代码生成后的正确性验证任务：人类把业务边界写成契约，AI 负责补全证明，编译器只接受通过的证明。仓库还提供两个 Agent Skills，供 AI 模型学习用 Rattle 写程序、用 AnTT 写证明，提供确定性的验证反馈。

### 主要功能

- 三个相互咬合的组件：`rattle/`（语言本体、编译器、程序逻辑、标准库与示例）、`antt/`（依赖类型论与证明助手，契约与证明用它编写）、`x86-model/`（用 Lean 与 AnTT 写成的 x86 处理器与 Linux 进程形式化模型）。
- 函数用 `requires` 与 `ensures` 契约标注，契约用 AnTT 表达。调用方证明索引在界内时，`Vec` 访问函数可省去运行时边界检查；`unsafe` 代码块也纳入验证。
- 在 MIR（编译器中间表示）上定义完整形式语义，契约被提升为 MIR 上的证明义务；已验证后端把 MIR 降低为 x86 Linux 可执行文件，每个后端都要证明保留程序语义。源码降低到 MIR 的前端目前是受信任的。
- 演示包括已验证编译器 exprc、已验证 zlib（初步基准中整文件解压约为 libdeflate 的 1.5 倍，内联 AVX-512 也纳入证明）和已验证光线追踪器（从实数域渲染方程证明到浮点、SIMD 与线程）。
- AnTT 已翻译并检查超过 23 万个 Mathlib 定理；另有一份广义黎曼猜想的 Lean 证明被翻译为 1.4 GB AnTT 证明项并通过检查，但尚未同行评审。
- x86 模型能从复位在四个处理器上把 Linux 启动到 shell，并可运行 GCC、Python、Java（含 JIT）、nginx、Doom 等用户态程序。
- 提供两个 Agent Skills（遵循 Agent Skills 格式），可复制到 AI 工具的 skills 目录供模型使用。

### 环境要求

- 目前仅支持 x86-64 Linux、无 glibc。
- 采用类似单仓库（monorepo）的 Bazel 流程，未提供包注册表。
- 编译器从 AnTT 自举，AnTT 又依赖 Rust 工具链；相关定理不严格适用于静态链接 AnTT 与 musl 的 `rattle` 可执行文件。

### 使用限制

- 研究预览版，不维护、不接受贡献；未经安全审计，不得用于部署或验证不可信、恶意代码，官方明确不建议生产使用。
- AnTT 与 Rattle 都有已知漏洞，信任基（AnTT 内核与精化器）尚未逐行审阅。
- 证明止步于 x86 与 Linux 形式化模型，与真实硬件、内核的一致性靠测试而非证明；运行环境假设在运行时不被检查（如无调试器、无进程改写自身内存）。
- 源码到 MIR 的前端未验证，属于受信任部分；检查不能防御恶意构建文件或伪造缓存，不可与不可信对象共享 AnTT 或 Bazel 缓存。
- 无证明构建的程序不提供任何保证；`tools` 与 `tests` 下脚本仅用于可信输入。
- README 中 10 倍 debug 编译、亚 100 毫秒增量、对标 LLVM O3 均为设计目标（aims），并非普遍实测结果；当前仅验证单个用户态 Linux 进程。

### 开始使用

1. 按 README 的 Building from source 构建编译器，并阅读 `rattle/docs/GUIDE.md` 编写 Rattle 程序。
2. 阅读 `antt/docs/primer.md` 了解 AnTT 与证明编写。
3. 把仓库 `skills` 目录下的两个 Agent Skills 复制到所用 AI 工具的 skills 目录，交给模型使用。
4. 按 x86-model 的构建说明运行二进制，并参考其 demo applications。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-20T16:00:25.119846Z 的快照，达到总量 ≥1,000 条件（24,366）。近期活动：[2026-12-17 · commit](https://github.com/anthropics/rattle/commit/3237c1496bb7566637d2bacf51c67d8c984d4e56)，标题 Initial release。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为本次准入条件。

- [Official README](https://github.com/anthropics/rattle/blob/main/README.md)
- [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md)
- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md)
- [AnTT primer](https://github.com/anthropics/rattle/blob/main/antt/docs/primer.md)
- [Agent Skills](https://github.com/anthropics/rattle/tree/main/skills)

## English

Rattle is a Rust-like, dependently-typed programming language that aims to verify general-purpose programs end to end, from source down to the bytes running on the target processor. It includes memory safety by default, scales to functional-correctness proofs of large systems, and states its environmental assumptions explicitly. Open-sourced by Anthropic, it is designed around stronger AI models helping mechanize proofs for increasingly complex implementations, in settings where LLMs write most of the code.

It helps AI with post-generation correctness verification: humans write business boundaries as contracts, AI fills in the proofs, and the compiler accepts only proofs that pass. The repository also ships two Agent Skills so AI models can learn to write Rattle programs and AnTT proofs, providing deterministic verification feedback.

### Features

- Three interlocking artifacts: `rattle/` (the language, compiler, program logic, standard library and examples), `antt/` (the dependent type theory and proof assistant in which contracts and proofs are written), and `x86-model/` (a formal model of x86 processors and Linux processes in Lean and AnTT).
- Functions carry `requires` and `ensures` contracts expressed in AnTT. When callers prove an index is in bounds, a `Vec` accessor can omit the runtime bounds check; `unsafe` blocks are also verified.
- Formal semantics are fully defined on MIR (the compiler's intermediate representation); contracts are lifted into proof obligations over MIR. Verified backends lower MIR to an x86 Linux executable, and each backend must prove it preserves program semantics. The source-to-MIR frontend is currently trusted.
- Demos include a verified compiler (exprc), a verified zlib (about 1.5x libdeflate in a preliminary whole-file benchmark, with inline AVX-512 also proved), and a verified ray tracer proved from real-number rendering equations down to floating point, SIMD and threads.
- AnTT has translated and checked over 230,000 Mathlib theorems; a Lean proof of the Generalized Riemann Hypothesis was translated into 1.4 GB of AnTT proof terms and checked, though it is not yet peer-reviewed.
- The x86 model boots Linux from reset to a shell on four processors and runs user-space programs such as GCC, Python, Java (with JIT), nginx and Doom.
- Two Agent Skills (in the Agent Skills format) are included and can be copied into an AI tool's skills folder.

### Requirements

- Currently supports only x86-64 Linux with no glibc.
- Uses a monorepo-like Bazel setup and provides no package registry.
- The compiler is bootstrapped from AnTT, which in turn uses the Rust toolchain; theorems do not strictly carry over to the `rattle` executable, which statically links AnTT and musl.

### Limitations

- Research preview; not maintained and not accepting contributions. It is not security audited and must not be used for deployment or verification of untrusted or malicious code; official guidance advises against production use.
- AnTT and Rattle both have known holes, and the trusted base (AnTT kernel and elaborator) has not been line-by-line reviewed.
- Proofs end at a formal model of x86 and Linux; agreement with real hardware and kernels is tested, not proved, and environmental assumptions are not checked at run time (e.g., no debugger attached, no writes to a program's own memory).
- The source-to-MIR frontend is unverified and trusted; the check does not defend against hostile build files or forged caches, and AnTT/Bazel caches should not be shared with untrusted parties.
- Programs built without proofs get no guarantees; scripts under `tools` and `tests` are for trusted input only.
- The README's 10x faster debug builds, sub-100 ms incremental mode, and LLVM O3-competitive binaries are design goals rather than generally measured results. Only a single userspace Linux process is verified today.

### Getting started

1. Follow Building from source in the README to build the compiler, and read `rattle/docs/GUIDE.md` to write Rattle programs.
2. Read `antt/docs/primer.md` to learn AnTT and proof writing.
3. Copy the two Agent Skills from the repository's `skills` folder into your AI tool's skills directory for the model to use.
4. Follow the x86-model build instructions to run binaries and consult the demo applications.

### Review and sources

The documented AI task use was reviewed against the official README. The Star snapshot at 2026-12-20T16:00:25.119846Z meets the total-Star threshold of 1,000 (24,366). Recent activity: [2026-12-17 · commit](https://github.com/anthropics/rattle/commit/3237c1496bb7566637d2bacf51c67d8c984d4e56), titled Initial release.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/anthropics/rattle/blob/main/README.md)
- [Threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md)
- [Rattle guide](https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md)
- [AnTT primer](https://github.com/anthropics/rattle/blob/main/antt/docs/primer.md)
- [Agent Skills](https://github.com/anthropics/rattle/tree/main/skills)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/anthropics/rattle/commit/3237c1496bb7566637d2bacf51c67d8c984d4e56) (2026-12-17T18:59:25Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490228&idx=1&sn=4bea87b9582a64a69ca39394a7cb4300&chksm=e8be0668dfc98f7e368d30356df170bb5a51b6724b57ab130de4ca9c4a9245aafee203f3e637)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-20T16:00:25.119846Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rattle",
    "name": "Rattle",
    "repository": "anthropics/rattle",
    "repo_node_id": "R_kgDOWXTwag",
    "category": "development",
    "summary": {
      "zh-CN": "类 Rust 依赖类型语言与端到端形式化验证工具链，面向 LLM 生成代码，提供证明助手、x86 模型与 Agent Skills。",
      "en": "Rust-like dependently-typed language and end-to-end formal verification toolchain for LLM-generated code, with a proof assistant, x86 model and Agent Skills."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-20T16:00:25.119846Z",
        "en": "2026-12-20T16:00:25.119846Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "类 Rust 依赖类型语言与端到端形式化验证工具链，面向 LLM 生成代码，提供证明助手、x86 模型与 Agent Skills。",
        "en": "Rust-like dependently-typed language and end-to-end formal verification toolchain for LLM-generated code, with a proof assistant, x86 model and Agent Skills."
      },
      "source_url": "https://github.com/anthropics/rattle/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/anthropics/rattle/commit/3237c1496bb7566637d2bacf51c67d8c984d4e56",
        "occurred_at": "2026-12-17T18:59:25Z",
        "reviewed_at": "2026-12-20T16:00:25.119846Z",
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
        "url": "https://github.com/anthropics/rattle/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490228&idx=1&sn=4bea87b9582a64a69ca39394a7cb4300&chksm=e8be0668dfc98f7e368d30356df170bb5a51b6724b57ab130de4ca9c4a9245aafee203f3e637"
      }
    ],
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "formal-program-verification",
        "dependent-type-proof-checking",
        "contract-verified-compilation",
        "x86-machine-code-proofs"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary",
        "text"
      ],
      "platforms": [
        "linux"
      ],
      "callable_entrypoint": "rattle",
      "constraints": [
        "linux-only",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "anthropics/rattle",
    "repo_node_id": "R_kgDOWXTwag",
    "stargazers_count": 24366,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-20T16:00:25.119846Z",
    "source_url": "https://api.github.com/repos/anthropics/rattle"
  }
}
```

</details>
