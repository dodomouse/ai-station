# BlenderGIS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[domlysz/BlenderGIS](https://github.com/domlysz/BlenderGIS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 10008 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

智能体可在 Blender 中调用 `bpy.ops.importgis.osm_file` 导入本地地图，为外景预演或合成影像准备街区模型。

### 主要功能

支持 OSM XML、Shapefile 和 GeoTIFF 高程数据，可从等高线构造地形网格，并将物体放到地表。

### 环境要求

上游列出的最低版本为 Blender 2.83。安装并启用插件，准备本地地理数据或连接在线服务。

### 使用限制

在线获取 OpenTopography 高程需要 API 密钥。地图数据的范围和完整性会影响可生成的建筑与道路。

### 开始使用

用 Import OSM 选择一小块区域的 `.osm` 文件，选择道路或建筑标签。核对导入范围与场景坐标后保存为 `.blend`。

### 收录与来源

[2026-10-31 · Issue #1077](https://github.com/domlysz/BlenderGIS/issues/1077) · 用户报告在线获取 OSM 数据时查询失败。 [GitHub API](https://api.github.com/repos/domlysz/BlenderGIS) 在 2026-12-29T07:19:33Z 记录了 10008 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/domlysz/BlenderGIS/blob/2add45ffec547f419cc77563a7fe976fd6c8f0c4/README.md) · [OSM import operators](https://github.com/domlysz/BlenderGIS/blob/2add45ffec547f419cc77563a7fe976fd6c8f0c4/operators/io_import_osm.py)

## English

A Blender script can call `bpy.ops.importgis.osm_file` to import a local map and prepare a city block for shot planning or synthetic imagery.

### Features

Import OSM XML, Shapefiles and GeoTIFF elevation data, triangulate contours into terrain and place objects on the surface.

### Requirements

Upstream lists Blender 2.83 as the minimum. Enable the add-on and supply local geodata or connect to a web service.

### Limitations

OpenTopography elevation requests require an API key. Building and road coverage depends on the source map.

### Getting started

Choose a small local `.osm` file in Import OSM and select road or building tags. Check the imported extent and scene coordinates before saving the `.blend` file.

### Review and sources

[2026-10-31 · Issue #1077](https://github.com/domlysz/BlenderGIS/issues/1077) · A user reported a failed Overpass query when fetching OSM data. The [GitHub API](https://api.github.com/repos/domlysz/BlenderGIS) snapshot at 2026-12-29T07:19:33Z recorded 10008 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/domlysz/BlenderGIS/blob/2add45ffec547f419cc77563a7fe976fd6c8f0c4/README.md) · [OSM import operators](https://github.com/domlysz/BlenderGIS/blob/2add45ffec547f419cc77563a7fe976fd6c8f0c4/operators/io_import_osm.py)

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
    "id": "blendergis",
    "name": "BlenderGIS",
    "repository": "domlysz/BlenderGIS",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTU3NzEzNg==",
    "category": "media",
    "summary": {
      "zh-CN": "Blender 地理空间插件与 bpy 接口（importgis.osm_file），导入 OSM、Shapefile 与 GeoTIFF 高程数据构建三维地形街区场景。",
      "en": "Blender add-on and `bpy` operator (`bpy.ops.importgis.osm_file`) importing OpenStreetMap XML, Shapefiles, and GeoTIFF elevation data into georeferenced 3D terrain scenes."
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
        "zh-CN": "智能体可在 Blender 中调用 `bpy.ops.importgis.osm_file` 导入本地地图，为外景预演或合成影像准备街区模型。",
        "en": "A Blender script can call `bpy.ops.importgis.osm_file` to import a local map and prepare a city block for shot planning or synthetic imagery."
      },
      "source_url": "https://github.com/domlysz/BlenderGIS/blob/2add45ffec547f419cc77563a7fe976fd6c8f0c4/operators/io_import_osm.py"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/domlysz/BlenderGIS/issues/1077",
        "occurred_at": "2026-10-31T15:39:44Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "用户报告在线获取 OSM 数据时查询失败。",
          "en": "A user reported a failed Overpass query when fetching OSM data."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/domlysz/BlenderGIS/blob/2add45ffec547f419cc77563a7fe976fd6c8f0c4/README.md"
      },
      {
        "title": "OSM import operators",
        "url": "https://github.com/domlysz/BlenderGIS/blob/2add45ffec547f419cc77563a7fe976fd6c8f0c4/operators/io_import_osm.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "blender-addon",
        "python-sdk"
      ],
      "capabilities": [
        "openstreetmap-buildings-and-roads-import",
        "shapefile-and-geotiff-elevation-import",
        "contour-terrain-mesh-triangulation",
        "georeferenced-3d-scene-placement"
      ],
      "inputs": [
        "json-yaml",
        "image",
        "3d-mesh-scene"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "cross-platform"
      ],
      "callable_entrypoint": "bpy.ops.importgis.osm_file",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "domlysz/BlenderGIS",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTU3NzEzNg==",
    "stargazers_count": 10008,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:33Z",
    "source_url": "https://api.github.com/repos/domlysz/BlenderGIS"
  }
}
```

</details>
