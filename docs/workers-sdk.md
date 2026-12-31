# Cloudflare Workers SDK

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[cloudflare/workers-sdk](https://github.com/cloudflare/workers-sdk)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 4868 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:11Z |

## 中文

### 主要功能

用 Wrangler 启动本地 Cloudflare Workers 开发服务，用 Miniflare 模拟请求并测试响应。

智能体可用 Miniflare 的 `dispatchFetch` 发送测试请求，检查响应状态和正文，再调用 `dispose` 关闭本地运行时。

### 环境与限制

Wrangler 需要受支持的 Node.js 版本，最低为 22.19.0。本地支持 macOS 13.5+、Windows 11 和符合 workerd 要求的 Linux 发行版。Worker 在 `workerd` 中执行，本地测试结果仍需结合实际绑定配置判断。

### 开始使用

在已有 Worker 项目中确认 `wrangler.jsonc` 指向入口文件并设置了兼容日期。运行 `npm install --save-dev wrangler` 和 `npx wrangler dev`，访问终端显示的本地地址，修改处理函数并检查热重载后的响应。

[示例与用法](https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/packages/wrangler/README.md) · [README](https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 14 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/cloudflare/workers-sdk) 在 2026-12-31T05:17:11Z 记录了 4,868 Star，达到 1,000 Star 门槛。[2026-12-29 · 提交](https://github.com/cloudflare/workers-sdk/commit/d60b13aa4ecf7a240ec745423cbc956915d152ed)在近三个日历月内。该提交为 Vite 插件添加了 WebAssembly 模块的源阶段导入支持。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Run a local Cloudflare Workers development server with Wrangler and test request handlers with Miniflare.

Agents can send test requests with Miniflare’s `dispatchFetch`, check status codes and response bodies, then call `dispose` to stop the local runtime.

### Requirements and limitations

Wrangler requires a supported Node.js release starting at 22.19.0. Local development supports macOS 13.5+, Windows 11 and Linux distributions compatible with workerd. Workers execute in `workerd`. Check that local bindings reflect the environment you intend to test.

### Getting started

In an existing Worker project, check the entry file and compatibility date in `wrangler.jsonc`. Run `npm install --save-dev wrangler` followed by `npx wrangler dev`. Open the printed local URL, edit the handler and check the response after live reload.

[Usage reference](https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/packages/wrangler/README.md) · [README](https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/README.md)

### Review and sources

Listed as [item 14 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/cloudflare/workers-sdk) reported 4,868 stars at 2026-12-31T05:17:11Z, meeting the 1,000-star threshold. The [commit on 2026-12-29](https://github.com/cloudflare/workers-sdk/commit/d60b13aa4ecf7a240ec745423cbc956915d152ed) falls within the three-month review window. This commit added support for source phase imports of WebAssembly modules to the Vite plugin. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:19:10Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "workers-sdk",
    "name": "Cloudflare Workers SDK",
    "repository": "cloudflare/workers-sdk",
    "repo_node_id": "R_kgDOGW5OAQ",
    "category": "operations",
    "summary": {
      "zh-CN": "用 Wrangler 启动本地 Cloudflare Workers 开发服务，用 Miniflare 模拟请求并测试响应。",
      "en": "Run a local Cloudflare Workers development server with Wrangler and test request handlers with Miniflare."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:19:10Z",
        "en": "2026-12-31T05:19:10Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用 Miniflare 的 `dispatchFetch` 发送测试请求，检查响应状态和正文，再调用 `dispose` 关闭本地运行时。",
        "en": "Agents can send test requests with Miniflare’s `dispatchFetch`, check status codes and response bodies, then call `dispose` to stop the local runtime."
      },
      "source_url": "https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/packages/miniflare/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/cloudflare/workers-sdk/commit/d60b13aa4ecf7a240ec745423cbc956915d152ed",
        "occurred_at": "2026-12-29T17:13:21Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交为 Vite 插件添加了 WebAssembly 模块的源阶段导入支持。",
          "en": "This commit added support for source phase imports of WebAssembly modules to the Vite plugin."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/README.md"
      },
      {
        "title": "packages/wrangler/README.md",
        "url": "https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/packages/wrangler/README.md"
      },
      {
        "title": "packages/wrangler/package.json",
        "url": "https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/packages/wrangler/package.json"
      },
      {
        "title": "packages/miniflare/README.md",
        "url": "https://github.com/cloudflare/workers-sdk/blob/d60b13aa4ecf7a240ec745423cbc956915d152ed/packages/miniflare/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/cloudflare/workers-sdk"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #14",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "workers-development",
        "local-runtime-simulation",
        "integration-testing"
      ],
      "inputs": [
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx wrangler dev",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "cloudflare/workers-sdk",
    "stargazers_count": 4868,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/cloudflare/workers-sdk",
    "repo_node_id": "R_kgDOGW5OAQ",
    "last_success_at": "2026-12-31T05:17:11Z"
  }
}
```

</details>
