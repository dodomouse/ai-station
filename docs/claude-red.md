# Claude Red

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development tools |
| 状态 / Status | 已收录 / Included |
| Star | 11091 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-11-16T14:58:29.135174Z |
| 快照时间 / Snapshot recorded at | 2026-11-16T14:19:05.908Z |

## 中文

面向授权安全研究和 CTF 的 Claude Code 技能集合。

### 主要功能

- 按测试领域组织研究步骤与参考资料。
- 让智能体按主题调用对应技能。

### 环境与限制

- 需要 Claude Code 以及任务所需的外部工具。
- 技能不提供授权或漏洞准确性保证，只适用于自有或获明确许可的环境。

### 开始使用

从[官方说明](https://github.com/SnailSploit/Claude-Red/blob/main/README.md)选择对应平台或集成方式，核对依赖与权限后按入门步骤操作。[发行记录](https://github.com/SnailSploit/Claude-Red/releases)可用于确认版本。

### 收录复核

面向授权安全研究和 CTF 的 Claude Code 技能集合。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。

有效维护证据：[v0.3.0](https://github.com/SnailSploit/Claude-Red/releases/tag/v0.3.0)，2026-08-30T11:02:25Z。新增 API 安全评估技能，包含 REST、gRPC 与 WebSocket 的授权测试流程；变更落在技能指令中。 2026-11-17 已读取[实现提交](https://github.com/SnailSploit/Claude-Red/commit/8cffe5d8b29b46c8aa052b07e95f5166125d6b54)的差异；未运行上游测试。

发现线索：[公开索引](https://www.noking.tech/github-radar/)记录的[微信文章](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538101&idx=2&sn=078856eda8d5566656a5ef45fdd0f971)，索引日期 2026-10-27。仅核对公开索引，未直接读取该篇微信全文；功能与限制以上游资料为依据。

本次为文档与实现证据复核，未安装或运行上游项目。

## English

A Claude Code skill collection for authorized security research and CTF work.

### Features

- Organizes research procedures and references by testing domain.
- Lets an agent load the relevant skill for a topic.

### Requirements and limits

- Requires Claude Code and the external tools needed for each task.
- The skills do not grant authorization or guarantee valid findings
- use owned or explicitly authorized environments.

### Getting started

Choose the platform or integration in the [official documentation](https://github.com/SnailSploit/Claude-Red/blob/main/README.md), review its dependencies and permissions, and follow its quickstart. Check [release records](https://github.com/SnailSploit/Claude-Red/releases) for versions.

### Review and provenance

A Claude Code skill collection for authorized security research and CTF work. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.

Activity: [v0.3.0](https://github.com/SnailSploit/Claude-Red/releases/tag/v0.3.0), 2026-08-30T11:02:25Z. Adds an API security assessment skill with authorized REST, gRPC and WebSocket testing workflows in the skill instructions. On 2026-11-17, the [implementation diff](https://github.com/SnailSploit/Claude-Red/commit/8cffe5d8b29b46c8aa052b07e95f5166125d6b54) was inspected; upstream tests were not run.

Discovery: [an indexed WeChat article](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538101&idx=2&sn=078856eda8d5566656a5ef45fdd0f971). This is a secondary discovery record; the WeChat article body was not read. Features and limits come from upstream documentation.

This review covers documentation and implementation evidence. The upstream project was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-11-16T14:58:29.135174Z",
  "eligibility": {
    "status": "eligible",
    "reasons": []
  },
  "metadata": {
    "schema_version": 1,
    "id": "claude-red",
    "name": "Claude Red",
    "repository": "SnailSploit/Claude-Red",
    "repo_node_id": "R_kgDORd96qw",
    "category": "development",
    "summary": {
      "zh-CN": "面向授权安全研究、REST/gRPC/WebSocket API 授权审计与 CTF 竞赛的 Claude Code 技能集合，按测试领域组织操作步骤与参考资料。",
      "en": "Claude Code agent-skill collection providing structured testing playbooks and reference procedures across web, REST/gRPC/WebSocket API security audits, and CTF challenges."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-16T14:58:29.135174Z",
        "en": "2026-11-16T14:58:29.135174Z"
      },
      "verification_level": "docs"
    },
    "quality_review": {
      "zh-CN": "面向授权安全研究和 CTF 的 Claude Code 技能集合。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。",
      "en": "A Claude Code skill collection for authorized security research and CTF work. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.",
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "MIT",
      "osi_approved": true,
      "license_sha256": "f2ebf01e609ee09215fbe0334dc8a96e7474a186f07a73e24e983fa2462e0ff9",
      "source_url": "https://github.com/SnailSploit/Claude-Red/blob/fd81441b613c7d4fab39256720a31c96859d138b/LICENSE",
      "reviewed_at": "2026-11-16T14:58:29.135174Z",
      "scope_note": "Root license reviewed. External dependencies and assets retain their individual licenses.",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "fd81441b613c7d4fab39256720a31c96859d138b"
    },
    "activity_evidence": [
      {
        "type": "release",
        "occurred_at": "2026-08-30T11:02:25Z",
        "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
        "url": "https://github.com/SnailSploit/Claude-Red/releases/tag/v0.3.0",
        "qualifies": true,
        "reason": {
          "zh-CN": "新增 API 安全评估技能，包含 REST、gRPC 与 WebSocket 的授权测试流程；变更落在技能指令中。",
          "en": "Adds an API security assessment skill with authorized REST, gRPC and WebSocket testing workflows in the skill instructions."
        },
        "draft": false,
        "prerelease": false,
        "implementation_evidence": {
          "type": "commit",
          "url": "https://github.com/SnailSploit/Claude-Red/commit/8cffe5d8b29b46c8aa052b07e95f5166125d6b54",
          "sha": "8cffe5d8b29b46c8aa052b07e95f5166125d6b54",
          "occurred_at": "2026-08-25T15:30:59Z",
          "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
          "reviewed_files": [
            "Skills/api/offensive-api-security/SKILL.md"
          ],
          "verification_level": "source_review",
          "upstream_tests_run": false
        }
      }
    ],
    "sources": [
      {
        "url": "https://github.com/SnailSploit/Claude-Red",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/SnailSploit/Claude-Red/blob/main/README.md",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/SnailSploit/Claude-Red/blob/fd81441b613c7d4fab39256720a31c96859d138b/LICENSE",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/SnailSploit/Claude-Red/releases/tag/v0.3.0",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538101&idx=2&sn=078856eda8d5566656a5ef45fdd0f971",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      }
    ],
    "article_source": {
      "article_id": "2247538101_2",
      "title": "盘点 3 个安全相关的开源 Skill，都是最近登上热榜的。",
      "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538101&idx=2&sn=078856eda8d5566656a5ef45fdd0f971",
      "published_date": "2026-10-27",
      "account": "逛逛GitHub",
      "content_review_url": null,
      "content_review_kind": "secondary article index only",
      "wechat_direct_body_read": false
    },
    "ai_profile": {
      "subdomain": "code-review-testing-security",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "authorized-security-research-playbooks",
        "rest-grpc-websocket-api-auth-testing",
        "ctf-challenge-analysis-workflows"
      ],
      "inputs": [
        "source-code",
        "url-webpage",
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": []
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDORd96qw",
    "full_name": "SnailSploit/Claude-Red",
    "stargazers_count": 11091,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "license_sha256": "f2ebf01e609ee09215fbe0334dc8a96e7474a186f07a73e24e983fa2462e0ff9",
    "last_success_at": "2026-11-16T14:19:05.908Z"
  }
}
```

</details>
