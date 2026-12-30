# OpenUSD

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 7837 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

智能体可用 `usdcat` 将生成的场景层转为可读的 USDA 文本，检查对象和属性，再转成二进制 USDC 交给下游工具。

### 主要功能

USD 支持按时间采样的属性。转换单层时可保留外部引用，也可用 `--flatten` 写出合成后的场景。

### 环境要求

Linux、macOS 或 Windows。源码构建需要 C/C++ 编译器、CMake、TBB 和 Python。可选查看器 usdview 还需要 PySide6 和 PyOpenGL。

### 使用限制

转换格式不会自动打包外部纹理。将场景交给另一台机器前，需检查资源路径。

### 开始使用

在源码目录运行 `python build_scripts/build_usd.py /path/to/install`，按脚本提示设置环境变量。运行 `usdcat extras/usd/tutorials/convertingLayerFormats/Sphere.usda -o sphere.usdc`，再用 `usdcat sphere.usdc` 查看球体定义。

### 收录与来源

[2026-12-24 · Commit c906570](https://github.com/PixarAnimationStudios/OpenUSD/commit/c90657089762f2031ee24a0f253b545c18c53840) · 更新 Hydra 文档。 [GitHub API](https://api.github.com/repos/PixarAnimationStudios/OpenUSD) 在 2026-12-29T07:19:33Z 记录了 7837 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/README.md) · [usdcat](https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/pxr/usd/bin/usdcat/usdcat.cpp) · [Sphere sample](https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/extras/usd/tutorials/convertingLayerFormats/Sphere.usda)

## English

An agent can use `usdcat` to inspect objects and attributes as USDA text and convert the layer to binary USDC for another application.

### Features

USD stores time samples for animated properties. Convert one layer to keep its references or use `--flatten` to write a composed scene.

### Requirements

Use Linux, macOS or Windows with a C/C++ compiler, CMake, TBB and Python for the source build. The optional usdview viewer also needs PySide6 and PyOpenGL.

### Limitations

Format conversion leaves external textures separate. Check asset paths before moving the scene to another machine.

### Getting started

From the source root, run `python build_scripts/build_usd.py /path/to/install` and set the environment variables printed by the script. Run `usdcat extras/usd/tutorials/convertingLayerFormats/Sphere.usda -o sphere.usdc`, then inspect the sphere with `usdcat sphere.usdc`.

### Review and sources

[2026-12-24 · Commit c906570](https://github.com/PixarAnimationStudios/OpenUSD/commit/c90657089762f2031ee24a0f253b545c18c53840) · Updated the Hydra documentation. The [GitHub API](https://api.github.com/repos/PixarAnimationStudios/OpenUSD) snapshot at 2026-12-29T07:19:33Z recorded 7837 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/README.md) · [usdcat](https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/pxr/usd/bin/usdcat/usdcat.cpp) · [Sphere sample](https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/extras/usd/tutorials/convertingLayerFormats/Sphere.usda)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T07:23:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openusd",
    "name": "OpenUSD",
    "repository": "PixarAnimationStudios/OpenUSD",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1ODE2ODE0Mw==",
    "category": "media",
    "summary": {
      "zh-CN": "皮克斯开源的通用场景描述（OpenUSD）C++/Python SDK 与 CLI 工具（usdcat），用于三维场景分层合成、动画交换与格式转换。",
      "en": "Pixar's C++/Python Universal Scene Description (OpenUSD) SDK and CLI tools (usdcat, usdview) for composing, inspecting, flattening, and exchanging 3D scenes."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T07:23:28Z",
        "en": "2026-12-29T07:23:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用 `usdcat` 将生成的场景层转为可读的 USDA 文本，检查对象和属性，再转成二进制 USDC 交给下游工具。",
        "en": "An agent can use `usdcat` to inspect objects and attributes as USDA text and convert the layer to binary USDC for another application."
      },
      "source_url": "https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/pxr/usd/bin/usdcat/usdcat.cpp"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PixarAnimationStudios/OpenUSD/commit/c90657089762f2031ee24a0f253b545c18c53840",
        "occurred_at": "2026-12-24T20:11:47Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新 Hydra 文档。",
          "en": "Updated the Hydra documentation."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/README.md"
      },
      {
        "title": "usdcat",
        "url": "https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/pxr/usd/bin/usdcat/usdcat.cpp"
      },
      {
        "title": "Sphere sample",
        "url": "https://github.com/PixarAnimationStudios/OpenUSD/blob/c90657089762f2031ee24a0f253b545c18c53840/extras/usd/tutorials/convertingLayerFormats/Sphere.usda"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk",
        "python-sdk",
        "cli",
        "desktop-app"
      ],
      "capabilities": [
        "usd-3d-scene-composition",
        "usda-usdc-layer-conversion",
        "time-sampled-animation-interchange",
        "layer-flattening-inspection"
      ],
      "inputs": [
        "3d-mesh-scene",
        "text"
      ],
      "outputs": [
        "3d-mesh-scene",
        "text"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "usdcat",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "PixarAnimationStudios/OpenUSD",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1ODE2ODE0Mw==",
    "stargazers_count": 7837,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:33Z",
    "source_url": "https://api.github.com/repos/PixarAnimationStudios/OpenUSD"
  }
}
```

</details>
