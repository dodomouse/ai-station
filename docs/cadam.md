# CADAM

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Adam-CAD/CADAM](https://github.com/Adam-CAD/CADAM)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5565 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:41.786615Z |

## 中文

CADAM 是开源的文本与图像转参数化 CAD Web 应用，可在浏览器端通过 OpenSCAD WebAssembly 与 Three.js 将自然语言描述和参考图转化为可实时调参的三维模型，并导出 `.STL`、`.SCAD` 与 `.DXF` 文件。

### 主要功能

- 支持自然语言描述与参考图片输入生成参数化 OpenSCAD 代码，内置 BOSL、BOSL2、MCAD 标准零件库与 Geist 字体。
- 自动提取可调尺寸参数并生成交互式滑块，修改尺寸时直接在浏览器内通过 OpenSCAD WASM 重算几何并刷新 Three.js 预览，无需重复调用大模型。
- 支持一键导出 `.STL` 网格、`.SCAD` 源码或 `.DXF` 二维轮廓文件。

### 环境要求

- 本地开发与构建需要 Node.js `^20.19.0 || >=22.12.0` 与 npm `>=10`。
- 完整自托管需按 `.env.local.template` 与 `supabase/` 配置 Supabase 后端以及对应的 AI 模型服务商密钥（如 Anthropic、Google GenAI、OpenRouter 或 fal.ai）。

### 使用限制

- 几何编译基于 OpenSCAD WebAssembly，生成的是 OpenSCAD 脚本及导出的 `.STL`/`.SCAD`/`.DXF`，原生不包含 STEP B-Rep 实体导出，制造前仍需核对尺寸与公差。
- 智能生成能力依赖外部大模型 API 与现代浏览器 WebAssembly 运行环境。

### 开始使用

克隆仓库并复制 `.env.local.template` 配置环境变量后，执行 `npm install` 与 `npm run dev` 启动本地 Vite 开发服务器，在浏览器中输入零件描述或上传参考图即可生成并调节参数化模型。

### 收录与来源

- 近期活动：[2026-12-22 · Commit b85f10f](https://github.com/Adam-CAD/CADAM/commit/b85f10fafecd52d90a1bc34e4658b6c220a68c0b)（`fix: identify purge failures without logging account data`）。
- Star 快照：[GitHub API](https://api.github.com/repos/Adam-CAD/CADAM) 于 `2026-12-30T04:00:33.931885Z` 记录 5565 Star，满足 Star 总数 ≥ 1,000 门槛。
- 本次为文档复核，未安装或运行上游项目。

[README](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/README.md) · [package.json](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/package.json) · [src/App.tsx](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/src/App.tsx) · [shared/chatAi.ts](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/shared/chatAi.ts)

## English

CADAM is an open-source text-to-CAD web application that converts natural-language descriptions and reference images into parametric OpenSCAD 3D models running directly in the browser via WebAssembly and Three.js, with `.STL`, `.SCAD`, and `.DXF` export.

### Features

- Generates parametric OpenSCAD models from plain-language prompts and reference images, bundling BOSL, BOSL2, and MCAD libraries plus Geist font support.
- Extracts adjustable dimensions into interactive sliders so geometry updates instantly in the browser without re-invoking LLM generation.
- Previews 3D geometry live with Three.js and exports `.STL`, `.SCAD`, and `.DXF` files.

### Requirements

- Local development requires Node.js `^20.19.0 || >=22.12.0` and npm `>=10`.
- Full self-hosting requires configuring Supabase (`supabase/`) and AI provider credentials (Anthropic, Google GenAI, OpenRouter, or fal.ai) using `.env.local.template`.

### Limitations

- Geometry compilation targets OpenSCAD WebAssembly (`.STL`, `.SCAD`, `.DXF`) rather than native STEP B-Rep solids, and generated parts require engineering dimension verification before fabrication.
- Prompt-to-CAD generation requires external model API keys and a WebAssembly-capable browser runtime.

### Getting started

Clone the repository, configure environment variables from `.env.local.template`, install dependencies with `npm install`, and launch the Vite web app with `npm run dev` to generate and adjust parametric CAD models in your browser.

### Review and sources

- Recent activity: [2026-12-22 · Commit b85f10f](https://github.com/Adam-CAD/CADAM/commit/b85f10fafecd52d90a1bc34e4658b6c220a68c0b) (`fix: identify purge failures without logging account data`).
- Star snapshot: [GitHub API](https://api.github.com/repos/Adam-CAD/CADAM) recorded 5565 stars at `2026-12-30T04:00:33.931885Z`, meeting the 1,000-star threshold.
- This is a documentation review; the upstream software was not installed or run.

[README](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/README.md) · [package.json](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/package.json) · [src/App.tsx](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/src/App.tsx) · [shared/chatAi.ts](https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/shared/chatAi.ts)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:41.786615Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cadam",
    "name": "CADAM",
    "repository": "Adam-CAD/CADAM",
    "repo_node_id": "R_kgDOPoBh1w",
    "category": "development",
    "summary": {
      "zh-CN": "基于 OpenSCAD WebAssembly 与 Three.js 的开源文本/参考图转参数化 CAD Web 应用，支持自动提取尺寸滑块并导出 STL/SCAD/DXF。",
      "en": "Open-source browser text-and-image-to-CAD web app powered by OpenSCAD WebAssembly and Three.js with automatic parametric sliders and STL/SCAD/DXF export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:41.786615Z",
        "en": "2026-12-30T04:00:41.786615Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将自然语言与图像需求转化为带参数滑块的可编辑 OpenSCAD 模型，并在浏览器内直接编译导出 STL/SCAD/DXF。",
        "en": "Turns natural-language descriptions and reference images into editable parametric OpenSCAD models compiled in-browser to STL, SCAD, and DXF."
      },
      "source_url": "https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Adam-CAD/CADAM/commit/b85f10fafecd52d90a1bc34e4658b6c220a68c0b",
        "occurred_at": "2026-12-22T20:19:37Z",
        "reviewed_at": "2026-12-30T04:00:41.786615Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "提交 b85f10f：修复清理失败识别逻辑并避免记录账户敏感数据。",
          "en": "Commit b85f10f: fix: identify purge failures without logging account data."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/package.json"
      },
      {
        "title": "src/App.tsx",
        "url": "https://github.com/Adam-CAD/CADAM/blob/b85f10fafecd52d90a1bc34e4658b6c220a68c0b/src/App.tsx"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "text-and-image-to-openscad-generation",
        "browser-wasm-cad-compilation",
        "interactive-parametric-dimension-sliders",
        "stl-scad-dxf-export"
      ],
      "inputs": [
        "natural-language-prompt",
        "image",
        "source-code"
      ],
      "outputs": [
        "cad-step-pcb",
        "3d-mesh-scene",
        "source-code"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "npm run dev",
      "constraints": [
        "requires-api-key",
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "Adam-CAD/CADAM",
    "repo_node_id": "R_kgDOPoBh1w",
    "stargazers_count": 5565,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:33.931885Z",
    "source_url": "https://api.github.com/repos/Adam-CAD/CADAM"
  }
}
```

</details>
