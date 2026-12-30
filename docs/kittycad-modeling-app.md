# Zoo Design Studio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[KittyCAD/modeling-app](https://github.com/KittyCAD/modeling-app)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1390 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:29.319509Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:22.601299Z |

## 中文

Zoo Design Studio 是 KittyCAD 的桌面 CAD 应用。用鼠标绘制零件或直接编辑 KCL 源码，都能更新同一份三维模型并用版本控制追踪尺寸改动。

### 主要功能

智能体可以先用仓库内的 `kcl-parse` 检查生成的 KCL，根据首条解析错误修改源码，再交给设计人员在三维视图中核对零件。

### 环境要求

从[下载页](https://zoo.dev/design-studio/download)选择 Windows、macOS 或 Linux 安装包。Linux AppImage 需要 FUSE 2。桌面应用通过 WebSocket 向托管几何引擎发送命令，三维视图依赖网络回传的视频帧。

### 使用限制

上游把解析器列为内部工具。它只检查 UTF-8 源码，不加载导入文件，也不执行建模。`accept` 和 `reject` 的退出码都是 0，自动化流程需读取标准输出。

### 开始使用

在源码的 `rust/` 目录用 Cargo 执行 `cargo build --locked -p kcl-lib --bin kcl-parse`。将待查零件保存为 `program.kcl`，运行 `./target/debug/kcl-parse program.kcl > verdict.txt 2> diagnostics.txt`。若判定为 `reject`，查看诊断文件中的错误位置。退出码 2 表示工具调用、读写或内部错误。

### 收录与来源

[2026-12-30 · Commit 7b63fb7](https://github.com/KittyCAD/modeling-app/commit/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2) · 拖动草图时可以预览变化，无需执行 KCL（#15564）。 GitHub 在 2026-12-30T04:01:22.601299Z 记录了 1390 Star，达到 1,000 Star 门槛。

本次为文档复核，未安装或运行上游项目。X 链接仅记录发现渠道。

[README.md](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/README.md) · [rust/kcl-lib/README.md](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/rust/kcl-lib/README.md) · [rust/kcl-lib/src/bin/kcl-parse.rs](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/rust/kcl-lib/src/bin/kcl-parse.rs) · [INSTALL.md](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/INSTALL.md) · [package.json](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/package.json) · [GitHub API](https://api.github.com/repos/KittyCAD/modeling-app) · [X 发现渠道 / Discovery on X](https://x.com/home)

## English

Zoo Design Studio is KittyCAD’s desktop CAD application. Sketch a part or edit its KCL source to change the same 3D model and track dimensional revisions in version control.

### Features

An agent can check generated KCL with the repository’s internal `kcl-parse` tool, use the first parser diagnostic to revise the file and hand the part to a designer for visual inspection.

### Requirements

Choose a Windows, macOS or Linux build from the [download page](https://zoo.dev/design-studio/download). The Linux AppImage needs FUSE 2. The desktop app sends commands over WebSockets and needs a network connection for 3D frames streamed by the hosted geometry engine.

### Limitations

Upstream marks the parser as internal. It parses UTF-8 source without loading imports or executing geometry operations. Both `accept` and `reject` exit with code 0, so automation must read stdout.

### Getting started

In the source tree’s `rust/` directory, build with `cargo build --locked -p kcl-lib --bin kcl-parse`. Save the part as `program.kcl` and run `./target/debug/kcl-parse program.kcl > verdict.txt 2> diagnostics.txt`. If the verdict is `reject`, inspect the error location in the diagnostics file. Exit code 2 signals an invocation, I/O or internal failure.

### Review and sources

[2026-12-30 · Commit 7b63fb7](https://github.com/KittyCAD/modeling-app/commit/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2) · Enabled sketch drag previews without executing KCL (#15564). GitHub recorded 1390 stars at 2026-12-30T04:01:22.601299Z, meeting the 1,000-star threshold.

This is a documentation review; the upstream software was not installed or run. The X link records how the project was found.

[README.md](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/README.md) · [rust/kcl-lib/README.md](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/rust/kcl-lib/README.md) · [rust/kcl-lib/src/bin/kcl-parse.rs](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/rust/kcl-lib/src/bin/kcl-parse.rs) · [INSTALL.md](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/INSTALL.md) · [package.json](https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/package.json) · [GitHub API](https://api.github.com/repos/KittyCAD/modeling-app) · [X 发现渠道 / Discovery on X](https://x.com/home)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:29.319509Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "kittycad-modeling-app",
    "name": "Zoo Design Studio",
    "repository": "KittyCAD/modeling-app",
    "repo_node_id": "R_kgDOIws4Ng",
    "category": "development",
    "summary": {
      "zh-CN": "Zoo Design Studio 是 KittyCAD 的桌面 CAD 应用。用鼠标绘制零件或直接编辑 KCL 源码，都能更新同一份三维模型并用版本控制追踪尺寸改动。",
      "en": "Zoo Design Studio is KittyCAD’s desktop CAD application. Sketch a part or edit its KCL source to change the same 3D model and track dimensional revisions in version control."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:29.319509Z",
        "en": "2026-12-30T04:01:29.319509Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可以先用仓库内的 `kcl-parse` 检查生成的 KCL，根据首条解析错误修改源码，再交给设计人员在三维视图中核对零件。",
        "en": "An agent can check generated KCL with the repository’s internal `kcl-parse` tool, use the first parser diagnostic to revise the file and hand the part to a designer for visual inspection."
      },
      "source_url": "https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/rust/kcl-lib/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/KittyCAD/modeling-app/commit/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2",
        "occurred_at": "2026-12-30T01:22:37Z",
        "reviewed_at": "2026-12-30T04:01:29.319509Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "拖动草图时可以预览变化，无需执行 KCL（#15564）。",
          "en": "Enabled sketch drag previews without executing KCL (#15564)."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/README.md"
      },
      {
        "title": "rust/kcl-lib/README.md",
        "url": "https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/rust/kcl-lib/README.md"
      },
      {
        "title": "rust/kcl-lib/src/bin/kcl-parse.rs",
        "url": "https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/rust/kcl-lib/src/bin/kcl-parse.rs"
      },
      {
        "title": "INSTALL.md",
        "url": "https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/INSTALL.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/KittyCAD/modeling-app/blob/7b63fb7b00e9a2b5564d2b5ac64bb435a10251a2/package.json"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/KittyCAD/modeling-app"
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
        "desktop-app",
        "cli"
      ],
      "capabilities": [
        "kcl-cad-modeling",
        "sketch-editing",
        "kcl-syntax-validation",
        "cad-version-control"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code",
        "cad-step-pcb",
        "text"
      ],
      "platforms": [
        "windows",
        "macos",
        "linux"
      ],
      "callable_entrypoint": "./target/debug/kcl-parse program.kcl",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "KittyCAD/modeling-app",
    "repo_node_id": "R_kgDOIws4Ng",
    "stargazers_count": 1390,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:22.601299Z",
    "source_url": "https://api.github.com/repos/KittyCAD/modeling-app"
  }
}
```

</details>
