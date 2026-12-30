# AnyPS5

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[boykopovar/AnyPS5](https://github.com/boykopovar/AnyPS5)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development tools |
| 状态 / Status | 已收录 / Included |
| Star | 54377 |
| 许可证 / License | GPL-2.0 |
| 评估时间 / Evaluated at | 2026-11-16T14:58:29.135174Z |
| 快照时间 / Snapshot recorded at | 2026-11-16T14:19:21.907Z |

## 中文

研究把控制台可执行文件重链接到桌面平台的兼容性工具。

### 主要功能

- 提供可执行文件重链接、系统库替代实现和着色器转换。
- 公开按游戏和接口统计的兼容性记录。

### 环境与限制

- 主要目标为 Linux 与 Windows，macOS 只支持重链接部分。
- 项目处于早期阶段，不能据此保证游戏可运行，用户需自行提供有权使用的文件。

### 开始使用

从[官方说明](https://github.com/boykopovar/AnyPS5/blob/main/README.md)选择对应平台或集成方式，核对依赖与权限后按入门步骤操作。[发行记录](https://github.com/boykopovar/AnyPS5/releases)可用于确认版本。

### 收录复核

研究把控制台可执行文件重链接到桌面平台的兼容性工具。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。

有效维护证据：[v0.1.5](https://github.com/boykopovar/AnyPS5/releases/tag/v0.1.5)，2026-11-11T15:01:01Z。修复标准流写入时的主机 errno 转换，并保留成功调用前的错误值。 2026-11-17 已读取[实现提交](https://github.com/boykopovar/AnyPS5/commit/0effa485f96a4fcf8fef433a09cdd862c65b7767)的差异；未运行上游测试。

文章来源：[逛逛GitHub署名文章](https://www.woshipm.com/ai/6482138.html)，平台日期 2026-10-22。已通过公开正文核对仓库链接与作者归属；微信正文未直接读取。

本次为文档与实现证据复核，未安装或运行上游项目。

## English

A compatibility project for relinking console executables to desktop platforms.

### Features

- Provides executable relinking, system-library implementations and shader conversion.
- Publishes compatibility records by game and interface.

### Requirements and limits

- Primarily targets Linux and Windows
- macOS supports the relinker only.
- The project is early-stage and does not guarantee game compatibility
- users must provide files they are entitled to use.

### Getting started

Choose the platform or integration in the [official documentation](https://github.com/boykopovar/AnyPS5/blob/main/README.md), review its dependencies and permissions, and follow its quickstart. Check [release records](https://github.com/boykopovar/AnyPS5/releases) for versions.

### Review and provenance

A compatibility project for relinking console executables to desktop platforms. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.

Activity: [v0.1.5](https://github.com/boykopovar/AnyPS5/releases/tag/v0.1.5), 2026-11-11T15:01:01Z. Fixes host-to-guest errno translation for stream writes and preserves prior errno on successful calls. On 2026-11-17, the [implementation diff](https://github.com/boykopovar/AnyPS5/commit/0effa485f96a4fcf8fef433a09cdd862c65b7767) was inspected; upstream tests were not run.

Discovery: [an author-attributed 逛逛GitHub article](https://www.woshipm.com/ai/6482138.html), dated 2026-10-22 on the public platform. Repository links and attribution were checked in its public body; the WeChat body was not read directly.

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
    "id": "anyps5",
    "name": "AnyPS5",
    "repository": "boykopovar/AnyPS5",
    "repo_node_id": "R_kgDOTs_xqg",
    "category": "development",
    "summary": {
      "zh-CN": "实验性主机可执行文件桌面兼容重链接工具，提供二进制重链接器、系统库替代实现、着色器转换及按游戏/接口统计的兼容性清单。",
      "en": "Experimental console-to-desktop binary compatibility toolkit providing executable relinking, system-library reimplementations, shader translation, and game compatibility tables."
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
      "zh-CN": "研究把控制台可执行文件重链接到桌面平台的兼容性工具。 已检查官方说明、使用入口、许可证和近期功能证据；用途明确，提供可检查实现。",
      "en": "A compatibility project for relinking console executables to desktop platforms. Official docs, a usage entry point, the license and recent functional evidence were reviewed; the purpose and implementation are inspectable.",
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "GPL-2.0",
      "osi_approved": true,
      "license_sha256": "de124e5a899ae4074ebf5c0f790494178ab66d310606b86203d67a6f3ef45168",
      "source_url": "https://github.com/boykopovar/AnyPS5/blob/5c251e6a73ef9d1b778d33fd2042977296d48a89/LICENSE",
      "reviewed_at": "2026-11-16T14:58:29.135174Z",
      "scope_note": "Root license reviewed. External dependencies and assets retain their individual licenses.",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "5c251e6a73ef9d1b778d33fd2042977296d48a89"
    },
    "activity_evidence": [
      {
        "type": "release",
        "occurred_at": "2026-11-11T15:01:01Z",
        "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
        "url": "https://github.com/boykopovar/AnyPS5/releases/tag/v0.1.5",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复标准流写入时的主机 errno 转换，并保留成功调用前的错误值。",
          "en": "Fixes host-to-guest errno translation for stream writes and preserves prior errno on successful calls."
        },
        "draft": false,
        "prerelease": false,
        "implementation_evidence": {
          "type": "commit",
          "url": "https://github.com/boykopovar/AnyPS5/commit/0effa485f96a4fcf8fef433a09cdd862c65b7767",
          "sha": "0effa485f96a4fcf8fef433a09cdd862c65b7767",
          "occurred_at": "2026-11-11T13:19:14Z",
          "reviewed_at": "2026-11-17T03:15:51.892548+00:00",
          "reviewed_files": [
            "core/libs/prx/libc/src/FileAndHeap.cpp",
            "core/libs/prx/libc/src/StandardStreams.cpp"
          ],
          "verification_level": "source_review",
          "upstream_tests_run": false
        }
      }
    ],
    "sources": [
      {
        "url": "https://github.com/boykopovar/AnyPS5",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/boykopovar/AnyPS5/blob/main/README.md",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/boykopovar/AnyPS5/blob/5c251e6a73ef9d1b778d33fd2042977296d48a89/LICENSE",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://github.com/boykopovar/AnyPS5/releases/tag/v0.1.5",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      },
      {
        "url": "https://www.woshipm.com/ai/6482138.html",
        "accessed_at": "2026-11-16T14:58:29.135174Z"
      }
    ],
    "article_source": {
      "article_id": "2247537903_1",
      "title": "盘点本周 11 个 Star 攀升最多的 GitHub 开源项目。",
      "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537903&idx=1&sn=69b07453177c4c06c464245954d7e217",
      "published_date": "2026-10-21",
      "account": "逛逛GitHub",
      "content_review_url": "https://www.woshipm.com/ai/6482138.html",
      "content_review_kind": "author-attributed public article",
      "wechat_direct_body_read": false
    },
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "console-executable-relinking",
        "system-library-compatibility-shims",
        "shader-binary-translation",
        "interface-compatibility-tracking"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "firmware-binary",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "windows",
        "macos"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOTs_xqg",
    "full_name": "boykopovar/AnyPS5",
    "stargazers_count": 54377,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "GPL-2.0",
    "license_sha256": "de124e5a899ae4074ebf5c0f790494178ab66d310606b86203d67a6f3ef45168",
    "last_success_at": "2026-11-16T14:19:21.907Z"
  }
}
```

</details>
