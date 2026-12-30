# MoGe

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/MoGe](https://github.com/microsoft/MoGe)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3331 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

视觉工作流可以用 `moge infer` 把参考照片转换为逐像素几何数据，为合成时判断遮挡关系和匹配透视提供依据。

### 主要功能

支持批量处理图片。已知水平视场角时，可用 `--fov_x` 传入角度。GLB 保存纹理，PLY 保存顶点颜色。

### 环境要求

Python 3.10 及以上、PyTorch 和对应模型权重。默认设备为 CUDA，也可指定 `--device cpu`。

### 使用限制

单图估计的视场角不能确定相机在世界坐标中的位置或运动轨迹，遮挡区域也缺少观测信息。

### 开始使用

用 `pip install git+https://github.com/microsoft/MoGe.git` 安装。运行 `moge infer -i frame.jpg --version v2 -o out --maps --glb`，在 out 目录检查深度图和带纹理的模型。

### 收录与来源

[2026-12-14 · Commit 7ff472d](https://github.com/microsoft/MoGe/commit/7ff472ddecc2f05fa2efc5396337b3e0de5f7247) · 更新 README 中的演示链接。 [GitHub API](https://api.github.com/repos/microsoft/MoGe) 在 2026-12-29T07:19:34Z 记录了 3331 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/microsoft/MoGe/blob/7ff472ddecc2f05fa2efc5396337b3e0de5f7247/README.md) · [Inference CLI](https://github.com/microsoft/MoGe/blob/7ff472ddecc2f05fa2efc5396337b3e0de5f7247/moge/scripts/infer.py)

## English

Vision pipelines can run `moge infer` on a reference photo to estimate per-pixel geometry for occlusion and perspective matching.

### Features

Process a folder of images or supply a known horizontal field of view in degrees with `--fov_x`. GLB carries a texture and PLY stores vertex colors.

### Requirements

Use Python 3.10+, PyTorch and model weights. The default device is CUDA. Select `--device cpu` for CPU inference.

### Limitations

Field of view alone cannot determine the camera’s world position or motion path. Occluded surfaces are unobserved.

### Getting started

Install with `pip install git+https://github.com/microsoft/MoGe.git`. Run `moge infer -i frame.jpg --version v2 -o out --maps --glb` and inspect the depth map and textured model under out.

### Review and sources

[2026-12-14 · Commit 7ff472d](https://github.com/microsoft/MoGe/commit/7ff472ddecc2f05fa2efc5396337b3e0de5f7247) · Updated demo links in the README. The [GitHub API](https://api.github.com/repos/microsoft/MoGe) snapshot at 2026-12-29T07:19:34Z recorded 3331 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/microsoft/MoGe/blob/7ff472ddecc2f05fa2efc5396337b3e0de5f7247/README.md) · [Inference CLI](https://github.com/microsoft/MoGe/blob/7ff472ddecc2f05fa2efc5396337b3e0de5f7247/moge/scripts/infer.py)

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
    "id": "moge",
    "name": "MoGe",
    "repository": "microsoft/MoGe",
    "repo_node_id": "R_kgDOM11vRQ",
    "category": "media",
    "summary": {
      "zh-CN": "微软开源的单目三维几何估计 CLI 与 PyTorch 库（moge infer），从单张照片预测逐像素深度图、表面法线与相机视场角并导出 GLB 或 PLY。",
      "en": "Microsoft's PyTorch monocular 3D geometry CLI and library (moge infer) estimating per-pixel depth, surface normals, and camera FOV from one photo with GLB/PLY export."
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
        "zh-CN": "视觉工作流可以用 `moge infer` 把参考照片转换为逐像素几何数据，为合成时判断遮挡关系和匹配透视提供依据。",
        "en": "Vision pipelines can run `moge infer` on a reference photo to estimate per-pixel geometry for occlusion and perspective matching."
      },
      "source_url": "https://github.com/microsoft/MoGe/blob/7ff472ddecc2f05fa2efc5396337b3e0de5f7247/moge/scripts/infer.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/MoGe/commit/7ff472ddecc2f05fa2efc5396337b3e0de5f7247",
        "occurred_at": "2026-12-14T14:24:31Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新 README 中的演示链接。",
          "en": "Updated demo links in the README."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/microsoft/MoGe/blob/7ff472ddecc2f05fa2efc5396337b3e0de5f7247/README.md"
      },
      {
        "title": "Inference CLI",
        "url": "https://github.com/microsoft/MoGe/blob/7ff472ddecc2f05fa2efc5396337b3e0de5f7247/moge/scripts/infer.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "monocular-depth-normal-estimation",
        "camera-fov-estimation",
        "single-image-to-glb-mesh",
        "point-cloud-ply-export"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "3d-mesh-scene",
        "point-cloud",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "cuda-gpu"
      ],
      "callable_entrypoint": "moge infer -i frame.jpg --version v2 -o out --maps --glb",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "microsoft/MoGe",
    "repo_node_id": "R_kgDOM11vRQ",
    "stargazers_count": 3331,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:34Z",
    "source_url": "https://api.github.com/repos/microsoft/MoGe"
  }
}
```

</details>
