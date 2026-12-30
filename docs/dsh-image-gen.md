# dsh-image-gen

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[shanliuling/dsh-image-gen](https://github.com/shanliuling/dsh-image-gen)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2136 |
| 评估时间 / Evaluated at | 2026-12-16T16:01:45.892570Z |

## 中文

dsh-image-gen 是 DeepSeek Harness（DSH）的原生图像创作插件，用 TypeScript 编写。它不在对话框旁增加生图按钮，而是让 Agent 本身具备画图这项工具能力：一句话即可在对话中规划并生成一整组图，看懂画布上的涂鸦与圈选，并从内置灵感库自动套用风格模板。

它帮助 DSH 智能体完成图像生成与编辑任务，包括批量配图、局部修改、多模型对比与 GIF 动图输出；订阅账号登录后免 API Key，本地 ComfyUI 可接入私有化绘图。

### 主要功能

- 对话批量生图：一句话指定数量与统一风格，Agent 自行规划 Prompt 逐张生成，单次最多 10 张，单张失败不影响其余，按顺序附在同一条回复中。
- AI 画布：基于 tldraw 的无限画布，Agent 可读取画布内容与当前选区，支持草图到成图、圈哪改哪、擦除与局部重绘（涂抹范围外像素与原图逐字节一致，Ctrl+Z 可还原）。
- 500+ 提示词灵感库：内置手绘风格手册与 awesome-gpt-image-2 案例集，对话中点名风格、排版或主题色即可检索并套用模板；本地缓存，浏览不消耗 Token。
- Studio 工作台与多模型对比：可调 Provider、模型、比例、质量、水印，一次出 1–4 张候选；同一 Prompt 与参考图并发调用多个云端模型在画布中比较。
- GIF 与 SVG：支持生成循环 GIF（帧数 2–16、帧时长 20–2000 毫秒，可倍速播放、按帧写评论修改）；文生图可要求 output_format: "svg" 输出可复制源码的矢量图。
- 图库与批量管理：对话与 Studio 保存的图片按工作区隔离，支持搜索、筛选、收藏、下载、继续编辑与重新生成。
- Provider 支持：Gemini、OpenAI 及兼容中转、火山方舟 Seedream、阿里 DashScope、xAI Grok Imagine、智谱 GLM-Image、本地 ComfyUI，以及 ChatGPT、Grok、Google 订阅（免 Key）。

### 环境要求

- 依赖 DeepSeek Harness 稳定版本；Node.js ^22.19.0 或 >= 24.0.0。
- 安装命令：pnpm dsh plugin --profile web add dsh-image-gen@latest；也支持全局 dsh plugin、GitHub 直装与本地克隆调试。
- 云端 Provider 需各自 API Key；ChatGPT、Grok、Google 订阅用户可浏览器授权登录，无需 Key。本地 ComfyUI 需可访问的服务地址与 API Format Workflow JSON。
- HTTPS 非 localhost 域名的无限画布需有效 tldraw License Key（可申请 100 天试用），否则画布约 5 秒后停止渲染，其他生图功能不受影响。

### 使用限制

- 绑定 DSH 生态，离开 DeepSeek Harness 无法使用。
- GIF 仅 OpenAI 官方与兼容中转支持（ChatGPT 订阅使用的 Codex 图片接口上游未开放 GIF）；SVG 仅 OpenAI 系文生图支持，图生图接口不支持。
- Studio 与多模型对比只支持云端 Provider（含订阅通道），本地 ComfyUI 未接入。
- 智谱 GLM-Image 上游不支持图生图；xAI 图生图走 OpenAI 兼容协议，部分网关可能需适配。
- 圈哪改哪时模型会重新生成整张图，圈外通常保持一致但不做保证；对话批量单次上限 10 张。
- 云端请求会把 Prompt 与本次参考图发送给所选 Provider，需遵守其服务条款；API Key 经 DSH Credentials 保存，设置页不回显明文。
- GitHub 直装可能被 pnpm 以 ERR_PNPM_GIT_DEP_PREPARE_NOT_ALLOWED 拦截，需在 profile 的 pnpm-workspace.yaml 加入 allowBuilds 项。

### 开始使用

1. 在 DSH 项目根目录执行 pnpm dsh plugin --profile web add dsh-image-gen@latest，重启后于插件面板的已安装分区进入 dsh-image-gen 配置（旧版入口为设置 → 插件 → 插件配置 → 图像生成）。
2. 选择 Provider 并填写 API Key，点击测试连接验证，或拉取模型获取支持的生图模型；订阅用户直接登录授权。本地 ComfyUI 需填服务地址并导入 API Format Workflow JSON。
3. 在聊天框直接描述需求（例如给笔记配 5 张图、统一日系手绘风、3:4）即可对话批量生图；需要精细控制时打开画廊到工作台调参，或进入无限画布用草图与圈选迭代。

### 收录与来源

AI 任务用途已依据官方 README 核对：该插件为智能体提供图像生成与编辑能力。Star 为 2026-12-16T16:01:45.892570Z 的快照，2136 ≥ 1000，满足总量条件；净增基线缺失，未以净增条件收录。

近期活动：[2026-12-15 · commit](https://github.com/shanliuling/dsh-image-gen/commit/1386e951c4b3a3cbb2aad7950470bea9107cfc4f)，提交标题为 DSH 0.3 集成（统一交付、会话面板、画布编辑）与 UI 交互打磨。

本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件；项目采用 Apache-2.0。

- [Official README](https://github.com/shanliuling/dsh-image-gen/blob/main/README.md)
- [Provider configuration reference](https://github.com/shanliuling/dsh-image-gen/blob/main/docs/providers.md)
- [Releases](https://github.com/shanliuling/dsh-image-gen/releases)

## English

dsh-image-gen is a native image creation plugin for DeepSeek Harness (DSH), written in TypeScript. Instead of adding a generate button beside the input box, it gives the Agent itself the drawing capability: one sentence in chat can plan and produce a whole set of images, the Agent can read doodles and selections on the canvas, and it can pull style templates from a built-in inspiration library.

It helps DSH agents complete image generation and editing tasks — batch illustrations, local edits, multi-model comparison and GIF output. Subscription users can log in without an API key, and local ComfyUI can be connected for private image generation.

### Features

- Chat batch generation: describe count and a unified style in one sentence; the Agent plans prompts and generates them one by one, up to 10 per call, with per-image failure isolation and ordered delivery in one reply.
- AI canvas: a tldraw-based infinite canvas the Agent can read, including your current selection; supports sketch-to-image, edit-the-circled-area, erase and inpaint (pixels outside the brush area are byte-for-byte identical to the source, with Ctrl+Z restore).
- 500+ prompt inspiration library: built-in hand-drawn style manual and awesome-gpt-image-2 cases; name a style, layout or color theme in chat and the Agent retrieves a template and applies it; cached locally, browsing costs no tokens.
- Studio workbench and multi-model comparison: choose Provider, model, aspect ratio, quality and watermark, with 1–4 candidates per run; compare multiple cloud models on one canvas with the same prompt and reference images.
- GIF and SVG: generate looping GIFs (frame_count 2–16, frame_duration_ms 20–2000 ms, with playback speed and per-frame comments); text-to-image can request output_format: "svg" for copyable vector source.
- Gallery and batch management: images saved from chat and Studio are isolated per workspace, with search, filter, favorite, download, re-edit and regenerate.
- Provider support: Gemini, OpenAI and compatible relays, ByteDance Seedream (Volcengine), Aliyun DashScope, xAI Grok Imagine, Zhipu GLM-Image, local ComfyUI, and ChatGPT, Grok, Google subscriptions (no API key).

### Requirements

- Requires a stable DeepSeek Harness version; Node.js ^22.19.0 or >= 24.0.0.
- Install with pnpm dsh plugin --profile web add dsh-image-gen@latest; global dsh plugin, GitHub direct install and local clone debugging are also supported.
- Cloud providers need their own API keys; ChatGPT, Grok and Google subscribers can authorize via browser without a key. Local ComfyUI needs a reachable server address and an API Format Workflow JSON.
- The infinite canvas over HTTPS on a non-localhost domain needs a valid tldraw License Key (a 100-day trial is available); otherwise the canvas stops rendering after about 5 seconds while other generation features still work.

### Limitations

- Bound to the DSH ecosystem; it cannot be used outside DeepSeek Harness.
- GIF is supported only by official OpenAI and compatible relays (the Codex image API used by ChatGPT subscriptions has not opened GIF upstream); SVG is supported only by OpenAI-family text-to-image, not image-to-image.
- Studio and multi-model comparison support cloud providers only (including subscriptions); local ComfyUI is not integrated.
- Zhipu GLM-Image does not support image-to-image upstream; xAI image-to-image uses the OpenAI-compatible protocol and some gateways may need adaptation.
- Edit-the-circled-area regenerates the whole image; the area outside the circle usually stays consistent but is not guaranteed; chat batch is capped at 10 images per call.
- Cloud requests send the prompt and reference images to the chosen provider; API keys are stored via DSH Credentials and are not echoed in settings.
- GitHub direct install may be blocked by pnpm with ERR_PNPM_GIT_DEP_PREPARE_NOT_ALLOWED; add the key to allowBuilds in the profile's pnpm-workspace.yaml.

### Getting started

1. Run pnpm dsh plugin --profile web add dsh-image-gen@latest in the DSH project root, restart, then open dsh-image-gen under Installed in the plugin panel (older versions use Settings → Plugins → Plugin config → Image generation).
2. Choose a Provider and enter its API key, then use Test connection to verify or Pull models to fetch supported image models; subscription users simply log in. For local ComfyUI, fill in the server address and import an API Format Workflow JSON.
3. Describe the image directly in chat (for example, 5 images for a note in a unified Japanese hand-drawn style, 3:4) for batch generation; open Gallery to Studio for fine control, or use the infinite canvas with sketches and selections to iterate.

### Review and sources

The documented AI task use was reviewed against the official README: the plugin gives agents image generation and editing capabilities. The Star snapshot at 2026-12-16T16:01:45.892570Z is 2136, meeting the 1,000 total-Star threshold; the growth baseline is missing, so no net-growth basis was used.

Recent activity: [2026-12-15 · commit](https://github.com/shanliuling/dsh-image-gen/commit/1386e951c4b3a3cbb2aad7950470bea9107cfc4f), titled DSH 0.3 integration (unified delivery, session panel, canvas editing) and UI polish.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion; the project uses Apache-2.0.

- [Official README](https://github.com/shanliuling/dsh-image-gen/blob/main/README.md)
- [Provider configuration reference](https://github.com/shanliuling/dsh-image-gen/blob/main/docs/providers.md)
- [Releases](https://github.com/shanliuling/dsh-image-gen/releases)

## Review evidence

本次依据公开文章和 GitHub 官方文档复核，未安装或运行上游项目。

Reviewed against public articles and official GitHub documentation; upstream software was not installed or run.

- [GitHub activity](https://github.com/shanliuling/dsh-image-gen/commit/1386e951c4b3a3cbb2aad7950470bea9107cfc4f) (2026-12-15T13:55:14Z)
- [Discovery article](https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490110&idx=1&sn=ca3071887a340ddb0a432c70072922f8&chksm=e8be06e2dfc98ff45f195836f90a482d5510029bc515e03a0086c6ce7c4b779ba4c780b0d79e)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-16T16:01:45.892570Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "dsh-image-gen",
    "name": "dsh-image-gen",
    "repository": "shanliuling/dsh-image-gen",
    "repo_node_id": "R_kgDOT7D7kQ",
    "category": "media",
    "summary": {
      "zh-CN": "DeepSeek Harness 的原生图像插件，让智能体在对话中生成、编辑和对比图像，内置 500+ 提示词、图库与多模型工作流。",
      "en": "Native image plugin for DeepSeek Harness that lets the agent generate, edit and compare images in chat, with 500+ prompts, gallery and multi-model workflows."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-16T16:01:45.892570Z",
        "en": "2026-12-16T16:01:45.892570Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "DeepSeek Harness 的原生图像插件，让智能体在对话中生成、编辑和对比图像，内置 500+ 提示词、图库与多模型工作流。",
        "en": "Native image plugin for DeepSeek Harness that lets the agent generate, edit and compare images in chat, with 500+ prompts, gallery and multi-model workflows."
      },
      "source_url": "https://github.com/shanliuling/dsh-image-gen/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/shanliuling/dsh-image-gen/commit/1386e951c4b3a3cbb2aad7950470bea9107cfc4f",
        "occurred_at": "2026-12-15T13:55:14Z",
        "reviewed_at": "2026-12-16T16:01:45.892570Z",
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
        "url": "https://github.com/shanliuling/dsh-image-gen/blob/main/README.md"
      },
      {
        "title": "Discovery article",
        "url": "https://mp.weixin.qq.com/s?__biz=MzIyOTY1ODAzNQ==&mid=2247490110&idx=1&sn=ca3071887a340ddb0a432c70072922f8&chksm=e8be06e2dfc98ff45f195836f90a482d5510029bc515e03a0086c6ce7c4b779ba4c780b0d79e"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "ide-plugin",
        "web-ui"
      ],
      "capabilities": [
        "in-chat-batch-image-generation",
        "tldraw-canvas-sketch-and-region-inpainting",
        "multi-provider-side-by-side-model-comparison",
        "animated-gif-and-svg-vector-generation",
        "offline-500-prompt-style-template-library"
      ],
      "inputs": [
        "natural-language-prompt",
        "image"
      ],
      "outputs": [
        "image",
        "svg-diagram"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": "pnpm dsh plugin --profile web add dsh-image-gen@latest",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "shanliuling/dsh-image-gen",
    "repo_node_id": "R_kgDOT7D7kQ",
    "stargazers_count": 2136,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-16T16:01:45.892570Z",
    "source_url": "https://api.github.com/repos/shanliuling/dsh-image-gen"
  }
}
```

</details>
