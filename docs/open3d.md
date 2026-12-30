# Open3D

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[isl-org/Open3D](https://github.com/isl-org/Open3D)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 14409 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

用 `open3d.io.read_point_cloud` 读取扫描数据，再用 `voxel_down_sample` 降低点密度，减少后续配准和三维模型推理的输入量。

### 主要功能

提供 Python 和 C++ 接口，可估计表面法线、对齐不同视角的扫描结果，并可视化点云与网格。

### 环境要求

上游列出的预编译包支持 Python 3.10–3.14，适用于 64 位 Ubuntu 20.04+、macOS 10.15+ 或 Windows 10+。

### 使用限制

体素大小使用点云自身的长度单位。过大的体素会把相邻细节合并，处理小零件前应核对数据尺度。

### 开始使用

运行 `pip install open3d`。在 Python 中依次执行 `import open3d as o3d`、`p = o3d.io.read_point_cloud("scan.ply")` 和 `q = p.voxel_down_sample(0.05)`，对比 `len(p.points)` 和 `len(q.points)`。

### 收录与来源

[2026-12-13 · Commit d40a92d](https://github.com/isl-org/Open3D/commit/d40a92d1f0631093bb624a79da2f56242b1be72b) · 加强 PCD 点云文件解析校验并更新依赖。 [GitHub API](https://api.github.com/repos/isl-org/Open3D) 在 2026-12-29T08:40:59Z 记录了 14409 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/isl-org/Open3D/blob/d40a92d1f0631093bb624a79da2f56242b1be72b/README.md) · [Point cloud tutorial](https://github.com/isl-org/Open3D/blob/d40a92d1f0631093bb624a79da2f56242b1be72b/docs/jupyter/geometry/pointcloud.ipynb)

## English

Load a scan with `open3d.io.read_point_cloud` and reduce its density with `voxel_down_sample` before registration or 3D model inference.

### Features

Python and C++ APIs support surface normal estimation, alignment of scans across views and visualization of point clouds and meshes.

### Requirements

Upstream lists prebuilt wheels for Python 3.10–3.14 on 64-bit Ubuntu 20.04+, macOS 10.15+ and Windows 10+.

### Limitations

Voxel size uses the scan’s length unit. Large voxels merge nearby features, so check the scale before processing small parts.

### Getting started

Run `pip install open3d`. In Python, run `import open3d as o3d`, `p = o3d.io.read_point_cloud("scan.ply")` and `q = p.voxel_down_sample(0.05)`. Compare `len(p.points)` with `len(q.points)`.

### Review and sources

[2026-12-13 · Commit d40a92d](https://github.com/isl-org/Open3D/commit/d40a92d1f0631093bb624a79da2f56242b1be72b) · Improved validation of PCD point cloud files and updated dependencies. The [GitHub API](https://api.github.com/repos/isl-org/Open3D) snapshot at 2026-12-29T08:40:59Z recorded 14409 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/isl-org/Open3D/blob/d40a92d1f0631093bb624a79da2f56242b1be72b/README.md) · [Point cloud tutorial](https://github.com/isl-org/Open3D/blob/d40a92d1f0631093bb624a79da2f56242b1be72b/docs/jupyter/geometry/pointcloud.ipynb)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T08:44:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "open3d",
    "name": "Open3D",
    "repository": "isl-org/Open3D",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTQxMzEzMA==",
    "category": "data",
    "summary": {
      "zh-CN": "开源 C++ 与 Python 三维数据处理库（open3d），支持点云读写、体素降采样、表面法线估计、多视角点云配准、三维表面重建与网格可视化。",
      "en": "Open-source C++ and Python 3D data processing library (open3d) for point-cloud downsampling, normal estimation, ICP registration, reconstruction, and visualization."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T08:44:51Z",
        "en": "2026-12-29T08:44:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 `open3d.io.read_point_cloud` 读取扫描数据，再用 `voxel_down_sample` 降低点密度，减少后续配准和三维模型推理的输入量。",
        "en": "Load a scan with `open3d.io.read_point_cloud` and reduce its density with `voxel_down_sample` before registration or 3D model inference."
      },
      "source_url": "https://github.com/isl-org/Open3D/blob/d40a92d1f0631093bb624a79da2f56242b1be72b/docs/jupyter/geometry/pointcloud.ipynb"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/isl-org/Open3D/commit/d40a92d1f0631093bb624a79da2f56242b1be72b",
        "occurred_at": "2026-12-13T15:18:24Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "加强 PCD 点云文件解析校验并更新依赖。",
          "en": "Improved validation of PCD point cloud files and updated dependencies."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/isl-org/Open3D/blob/d40a92d1f0631093bb624a79da2f56242b1be72b/README.md"
      },
      {
        "title": "Point cloud tutorial",
        "url": "https://github.com/isl-org/Open3D/blob/d40a92d1f0631093bb624a79da2f56242b1be72b/docs/jupyter/geometry/pointcloud.ipynb"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "point-cloud-voxel-downsampling",
        "surface-normal-estimation",
        "multi-view-point-cloud-registration",
        "3d-scene-surface-reconstruction",
        "point-cloud-mesh-visualization"
      ],
      "inputs": [
        "point-cloud",
        "3d-mesh-scene",
        "image"
      ],
      "outputs": [
        "point-cloud",
        "3d-mesh-scene"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "import open3d as o3d",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "isl-org/Open3D",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3NTQxMzEzMA==",
    "stargazers_count": 14409,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:59Z",
    "source_url": "https://api.github.com/repos/isl-org/Open3D"
  }
}
```

</details>
