# OpenShell

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ai-openshell/openshell](https://github.com/ai-openshell/openshell)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 22863 |
| 许可证 / License | Apache-2.0 |
| 评估时间 / Evaluated at | 2026-12-30T02:54:04Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T02:51:25.910503+00:00 |

## 中文

在沙箱中运行 AI 智能体，用策略限定文件读写、网络请求和凭据使用，并从日志排查被拒绝的访问。

### 用途与功能

- 用 [YAML 策略](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/how-it-works/policies/overview.mdx)指定进程可读写的目录、可联网的程序及目标地址。例如，允许工具读取指定 API，同时阻止写入请求。
- 由网关管理沙箱和策略。OpenShell 只向发往获准端点的请求注入所配置的凭据，并在策略变更前标出新增的敏感访问。

### 环境与限制

本地快速入门支持 Linux、Apple Silicon Mac 和实验性的 Windows WSL 2，需 Docker、Podman 或宿主机虚拟化。原生 Windows 的 MXC 方案另有分支。文件和进程规则在启动时固定，网络规则可动态调整。审计模式仅记录违规请求，需要拦截时应使用强制执行模式。

### 开始使用

1. 按[官方 README](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/README.md)安装 CLI 和本地网关，运行 `openshell sandbox create --name demo` 进入最小 Ubuntu 环境。默认镜像未预装智能体。要运行 OpenCode，可按[智能体示例](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/about/run-your-first-agent.mdx)配置提供商和镜像。
2. 若要验证网络策略，按[网络教程](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/tutorials/first-network-policy.mdx)用带有 `curl` 的自备镜像创建测试沙箱。尝试访问未授权地址，保持沙箱打开，在宿主机另一终端运行 `openshell logs demo --since 5m --source sandbox`，查看目标、程序和拒绝原因。
3. Python、TypeScript、Go 和 Rust SDK 可连接现有网关，需另装 CLI。也可用 `npx skills add ai-openshell/openshell` 为编码智能体安装操作指南。

### 收录与来源

原词条通过逛逛GitHub的第三方索引发现[2026-10-27 的文章《盘点 3 个安全相关的开源 Skill，都是最近登上热榜的。》](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538101&idx=2&sn=078856eda8d5566656a5ef45fdd0f971)，未读微信原文。 原仓 `NVIDIA/OpenShell` 与现仓的 GitHub 节点 ID 一致。

[GitHub 仓库数据](https://api.github.com/repos/ai-openshell/openshell)于 2026-12-30 记录 22,863 Star，达到1,000 Star 的总量门槛。在[2026-12-30 的提交](https://github.com/ai-openshell/openshell/commit/77cbded413c265188c4147aee37be09510d1a353)中，维护者将持续集成的端到端测试镜像集中到一个 GHCR 包，用不同标签区分工作负载，并移除了对公共 ECR 的依赖。

本次核对了官方文档和提交记录，未安装或运行上游项目。许可沿用历史记录。

## English

Run AI agents in sandboxes, restrict file access, network requests and credential use, and inspect logs for denied requests.

### Uses and features

- Set readable and writable paths, permitted binaries and network destinations in a [YAML policy](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/how-it-works/policies/overview.mdx). A rule can allow reads from one API while blocking writes.
- Manage sandboxes and policies through the gateway. OpenShell injects configured credentials into requests to approved endpoints and flags sensitive new access during policy review.

### Requirements and limits

The local quickstart supports Linux, Apple Silicon Macs and experimental Windows WSL 2 with Docker, Podman or host virtualization. Native Windows via MXC has a separate branch. File and process rules are fixed at startup. Network rules can change at runtime. Audit mode logs violations without blocking them. Use enforcement mode to block requests.

### Getting started

1. Follow the [README](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/README.md) to install the CLI and local gateway. Run `openshell sandbox create --name demo` to enter a minimal Ubuntu sandbox. It ships without an agent. The [OpenCode walkthrough](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/about/run-your-first-agent.mdx) covers the provider and workload image.
2. To test egress separately, follow the [network tutorial](https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/tutorials/first-network-policy.mdx) with your own image containing `curl`. Request an unapproved destination and leave the sandbox open. In a second host terminal, run `openshell logs demo --since 5m --source sandbox` to see the destination, executable and denial reason.
3. Python, TypeScript, Go and Rust SDKs connect to an existing gateway. Install the CLI separately. Use `npx skills add ai-openshell/openshell` to install operating instructions for coding agents.

### Review and provenance

The original entry cited a [2026-10-27 article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538101&idx=2&sn=078856eda8d5566656a5ef45fdd0f971) listed in a third-party index of 逛逛GitHub. The WeChat article itself was not read. The GitHub node ID matches the former repository `NVIDIA/OpenShell`.

The [GitHub snapshot](https://api.github.com/repos/ai-openshell/openshell) recorded 22,863 stars on 2026-12-30, meeting the 1,000-star threshold. [Commit on 2026-12-30](https://github.com/ai-openshell/openshell/commit/77cbded413c265188c4147aee37be09510d1a353) — CI now publishes end-to-end workload images under distinct tags in one GHCR package and drops the public ECR dependency.

This review covered upstream documentation and commit history. The software was not installed or run. License details come from the earlier review.

## Review evidence

<details>
<summary>可核验快照 / Verifiable snapshot</summary>

```json
{
  "evaluated_at": "2026-12-30T02:54:04Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openshell",
    "name": "OpenShell",
    "repository": "ai-openshell/openshell",
    "repo_node_id": "R_kgDORYG5fg",
    "category": "operations",
    "tags": [],
    "forms": [
      "cli",
      "service"
    ],
    "platforms": [
      "linux",
      "macos",
      "windows"
    ],
    "aliases": {
      "zh-CN": [
        "OpenShell"
      ],
      "en": [
        "OpenShell"
      ]
    },
    "summary": {
      "zh-CN": "在沙箱中运行 AI 智能体，用策略限定文件读写、网络请求和凭据使用，并从日志排查被拒绝的访问。",
      "en": "Run AI agents in sandboxes, restrict file access, network requests and credential use, and inspect logs for denied requests."
    },
    "use_cases": {
      "zh-CN": [
        "通过 CLI 创建沙箱并为智能体设置 YAML 策略，可限制工具访问的主机和 HTTP 方法，从拒绝日志定位缺少的权限。"
      ],
      "en": [
        "The CLI creates an agent sandbox. YAML policies restrict hosts and HTTP methods, and denial logs identify the permissions a tool lacks."
      ]
    },
    "alternatives": [],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T02:54:04Z",
        "en": "2026-12-30T02:54:04Z"
      },
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "Apache-2.0",
      "osi_approved": true,
      "license_sha256": "d07c0367e2861e7fe70fa1b679f879f4fa2f9138ade4457d44ecf8b2e135bb45",
      "source_url": "https://github.com/NVIDIA/OpenShell/blob/bdb8be39312fc77c9dd9c3b760fd90c59354391b/LICENSE",
      "reviewed_at": "2026-11-16T14:34:39.604Z",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "bdb8be39312fc77c9dd9c3b760fd90c59354391b"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ai-openshell/openshell/commit/77cbded413c265188c4147aee37be09510d1a353",
        "occurred_at": "2026-12-30T02:32:23Z",
        "reviewed_at": "2026-12-30T02:54:04Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "持续集成将端到端测试镜像集中到一个 GHCR 包，用不同标签区分工作负载，并移除对公共 ECR 的依赖。",
          "en": "CI now publishes end-to-end workload images under distinct tags in one GHCR package and drops the public ECR dependency."
        },
        "reviewed_files": [
          "CI.md",
          "tests/suites/conformance/README.md",
          "tests/suites/features/mcp-conformance/README.md"
        ]
      }
    ],
    "sources": [
      {
        "url": "https://api.github.com/repos/ai-openshell/openshell",
        "accessed_at": "2026-12-30T02:51:25.910503+00:00"
      },
      {
        "url": "https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/README.md",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/ai-openshell/openshell/commit/77cbded413c265188c4147aee37be09510d1a353",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/about/run-your-first-agent.mdx",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/tutorials/first-network-policy.mdx",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/docs/how-it-works/policies/overview.mdx",
        "accessed_at": "2026-12-30T02:54:04Z"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli",
        "agent-skill",
        "python-sdk",
        "js-ts-sdk",
        "go-sdk",
        "rust-crate"
      ],
      "capabilities": [
        "agent-sandboxing",
        "filesystem-access-control",
        "network-policy-enforcement",
        "credential-injection",
        "policy-analysis"
      ],
      "inputs": [
        "json-yaml",
        "text"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos",
        "apple-silicon",
        "windows",
        "docker"
      ],
      "constraints": [],
      "callable_entrypoint": "openshell sandbox create --name demo"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过 CLI 创建沙箱并为智能体设置 YAML 策略，可限制工具访问的主机和 HTTP 方法，从拒绝日志定位缺少的权限。",
        "en": "The CLI creates an agent sandbox. YAML policies restrict hosts and HTTP methods, and denial logs identify the permissions a tool lacks."
      },
      "source_url": "https://github.com/ai-openshell/openshell/blob/77cbded413c265188c4147aee37be09510d1a353/README.md"
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDORYG5fg",
    "full_name": "ai-openshell/openshell",
    "stargazers_count": 22863,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "Apache-2.0",
    "license_sha256": "d07c0367e2861e7fe70fa1b679f879f4fa2f9138ade4457d44ecf8b2e135bb45",
    "last_success_at": "2026-12-30T02:51:25.910503+00:00",
    "default_branch": "main",
    "default_branch_sha": "77cbded413c265188c4147aee37be09510d1a353",
    "source_url": "https://api.github.com/repos/ai-openshell/openshell",
    "api_license_spdx": "Apache-2.0"
  },
  "review_history": [
    {
      "evaluated_at": "2026-11-16T14:34:39.604Z",
      "snapshot": {
        "schema_version": 1,
        "repo_node_id": "R_kgDORYG5fg",
        "full_name": "NVIDIA/OpenShell",
        "stargazers_count": 21676,
        "archived": false,
        "disabled": false,
        "visibility": "public",
        "license_spdx": "Apache-2.0",
        "license_sha256": "d07c0367e2861e7fe70fa1b679f879f4fa2f9138ade4457d44ecf8b2e135bb45",
        "last_success_at": "2026-11-16T14:19:06.417Z"
      },
      "activity_evidence": [
        {
          "type": "release",
          "url": "https://github.com/NVIDIA/OpenShell/releases/tag/v0.1.8",
          "occurred_at": "2026-11-10T18:14:42Z",
          "reason": {
            "zh-CN": "正式版修复凭据放置与HTTP升级策略，明确升级顺序和配置变化。",
            "en": "The formal release fixes credential placement and HTTP upgrade policy and documents upgrade order and configuration changes."
          },
          "reviewed_at": "2026-11-16T14:34:39.604Z",
          "qualifies": true
        }
      ],
      "sources": [
        {
          "url": "https://github.com/NVIDIA/OpenShell/blob/main/README.md",
          "accessed_at": "2026-11-16T14:34:39.604Z",
          "supports": {
            "zh-CN": "用途、功能、环境、限制和入门；文档复核，未安装试用。",
            "en": "Uses, features, requirements, limits and setup; documentation review, not a hands-on test."
          }
        },
        {
          "url": "https://github.com/NVIDIA/OpenShell/blob/bdb8be39312fc77c9dd9c3b760fd90c59354391b/LICENSE",
          "accessed_at": "2026-11-16T14:34:39.604Z",
          "supports": {
            "zh-CN": "许可正文与文件摘要。",
            "en": "License text and file digest."
          }
        },
        {
          "url": "https://www.noking.tech/github-radar/data/library.json",
          "accessed_at": "2026-11-16T14:34:39.604Z",
          "supports": {
            "zh-CN": "第三方索引中的公众号文章归属、时间与项目发现线索；非原文阅读证据。",
            "en": "Third-party account attribution, article dates and discovery leads; not proof of reading the originals."
          }
        },
        {
          "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538101&idx=2&sn=078856eda8d5566656a5ef45fdd0f971",
          "accessed_at": "2026-11-16T14:34:39.604Z",
          "supports": {
            "zh-CN": "索引记录的文章链接：2026-10-27 盘点 3 个安全相关的开源 Skill，都是最近登上热榜的。；本次未直接读取。",
            "en": "Article link recorded in the index: 2026-10-27; not directly read in this review."
          }
        }
      ],
      "quality_review": {
        "basis": {
          "zh-CN": "包含隔离运行时、策略执行和凭据路由代码，并提供平台文档。",
          "en": "Includes isolation, policy enforcement and credential-routing implementation with platform documentation."
        },
        "low_star": false
      }
    }
  ]
}
```

</details>
