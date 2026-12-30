# Frontend Slides

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 35286 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:37.548739Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:02:35.686913Z |

## 中文

Frontend Slides 是编程智能体技能，可将演讲提纲或 PowerPoint 文件转成固定 16:9 的 HTML 幻灯片，内嵌 CSS 和 JavaScript。

智能体先提取 PPTX 中的文字、图片和备注，再按用户选中的风格预览生成网页，保留页序并将讲者备注写入 HTML 注释。

### 主要功能

可以从主题新建演示稿，也可用 Python 脚本将现有幻灯片拆成逐页 JSON 和图片，供智能体重新排版。

### 环境要求

可使用 Claude Code 插件，或让能读写文件、执行命令的智能体读取 `SKILL.md`。提取 PPTX 需 Python 和 `pip install python-pptx`。浏览器播放无需 npm 构建。

### 使用限制

1920×1080 画布在手机上整体缩放。分发时需带上引用的本地图片。公开前检查 HTML 源码中的讲者备注。

### 开始使用

在仓库根目录运行 `python scripts/extract-pptx.py pitch.pptx deck`，检查 `deck/extracted-slides.json` 和 `deck/assets/`。提取脚本只生成中间文件。使用已安装的 Claude Code 插件时，输入 `/frontend-slides:frontend-slides`，指定原稿并要求生成网页，选择预览后在浏览器检查成稿。

### 收录与来源

[2026-12-20 · PR #124](https://github.com/zarazhangrui/frontend-slides/pull/124) · PR #124 的更新时间落在复核窗口内。该时间仅证明有活动，无法据此判断是否合并。

GitHub API 在 2026-12-30T04:02:35.686913Z 记录了 35286 Star，达到 1,000 Star 门槛。X 链接仅记录发现渠道。本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/README.md) · [SKILL.md](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/SKILL.md) · [scripts/extract-pptx.py](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/scripts/extract-pptx.py) · [GitHub API](https://api.github.com/repos/zarazhangrui/frontend-slides) · [X 发现源 / Discovery 1](https://x.com/home)

## English

Frontend Slides is a coding agent skill that turns a talk outline or PowerPoint deck into a fixed 16:9 HTML presentation with inline CSS and JavaScript.

An agent extracts text, images and notes from a PPTX, then builds a deck in the style the user selects from previews. It keeps slide order and stores speaker notes in HTML comments.

### Features

Start with a topic or use the Python extractor to produce slide-by-slide JSON and image files for the agent to lay out.

### Requirements

Use the Claude Code plugin or give an agent with filesystem and shell access the `SKILL.md` file. PPTX extraction requires Python and `pip install python-pptx`. Browser playback needs no npm build.

### Limitations

The 1920×1080 canvas scales as a unit on phones. Distribute referenced local images with the HTML and review speaker notes in the source before sharing.

### Getting started

From the repository root, run `python scripts/extract-pptx.py pitch.pptx deck`. Inspect the intermediate files in `deck/extracted-slides.json` and `deck/assets/`. With the Claude Code plugin installed, enter `/frontend-slides:frontend-slides`, identify the source deck and request an HTML conversion. Choose a preview and inspect the finished deck in a browser.

### Review and sources

[2026-12-20 · PR #124](https://github.com/zarazhangrui/frontend-slides/pull/124) · The update timestamp for PR #124 falls within the review window. It establishes activity only and does not establish a merge.

The GitHub API snapshot at 2026-12-30T04:02:35.686913Z recorded 35286 stars, meeting the 1,000-star threshold. X links record discovery only. This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/README.md) · [SKILL.md](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/SKILL.md) · [scripts/extract-pptx.py](https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/scripts/extract-pptx.py) · [GitHub API](https://api.github.com/repos/zarazhangrui/frontend-slides) · [X 发现源 / Discovery 1](https://x.com/home)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:37.548739Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "frontend-slides",
    "name": "Frontend Slides",
    "repository": "zarazhangrui/frontend-slides",
    "repo_node_id": "R_kgDORCyC_A",
    "category": "productivity",
    "summary": {
      "zh-CN": "Frontend Slides 是编程智能体技能，可将演讲提纲或 PowerPoint 文件转成固定 16:9 的 HTML 幻灯片，内嵌 CSS 和 JavaScript。",
      "en": "Frontend Slides is a coding agent skill that turns a talk outline or PowerPoint deck into a fixed 16:9 HTML presentation with inline CSS and JavaScript."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:37.548739Z",
        "en": "2026-12-30T04:02:37.548739Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体先提取 PPTX 中的文字、图片和备注，再按用户选中的风格预览生成网页，保留页序并将讲者备注写入 HTML 注释。",
        "en": "An agent extracts text, images and notes from a PPTX, then builds a deck in the style the user selects from previews. It keeps slide order and stores speaker notes in HTML comments."
      },
      "source_url": "https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/SKILL.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/zarazhangrui/frontend-slides/pull/124",
        "occurred_at": "2026-12-20T14:20:06Z",
        "reviewed_at": "2026-12-30T04:02:37.548739Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #124 的更新时间落在复核窗口内。该时间仅证明有活动，无法据此判断是否合并。",
          "en": "The update timestamp for PR #124 falls within the review window. It establishes activity only and does not establish a merge."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/README.md"
      },
      {
        "title": "SKILL.md",
        "url": "https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/SKILL.md"
      },
      {
        "title": "scripts/extract-pptx.py",
        "url": "https://github.com/zarazhangrui/frontend-slides/blob/9906a34d640d2111f724544cbc50f7f130569ae1/scripts/extract-pptx.py"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/zarazhangrui/frontend-slides"
      },
      {
        "title": "X 发现源 / Discovery 1",
        "url": "https://x.com/home"
      }
    ],
    "x_sources": [
      "https://x.com/home"
    ],
    "ai_profile": {
      "subdomain": "documents-office-publishing",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "pptx-content-extraction",
        "visual-style-previews",
        "html-slide-generation",
        "speaker-note-preservation"
      ],
      "inputs": [
        "natural-language-prompt",
        "office-doc-ppt-xlsx",
        "image"
      ],
      "outputs": [
        "html-css",
        "json-yaml",
        "image"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "python scripts/extract-pptx.py <input.pptx> <output_dir>",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "zarazhangrui/frontend-slides",
    "repo_node_id": "R_kgDORCyC_A",
    "stargazers_count": 35286,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:35.686913Z",
    "source_url": "https://api.github.com/repos/zarazhangrui/frontend-slides"
  }
}
```

</details>
