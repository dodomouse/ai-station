# SAM 2 (Segment Anything Model 2)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[facebookresearch/sam2](https://github.com/facebookresearch/sam2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 20448 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:11.278351Z |

## 中文

为视频标注移动物体时，智能体可以把首帧上的目标框和对象 ID 传给 SAM 2。视频预测器将分割结果传播到后续帧，按帧返回对象 ID 和掩码分数，供标注人员复核。

### 主要功能

`SAM2ImagePredictor` 根据点或框分割单张图片，也可用自动掩码生成器批量提取图中区域。视频预测器独立跟踪各个对象，跟踪开始后仍可添加新目标或补点修正。

### 环境要求

上游推荐 Linux，Windows 用户可用 Ubuntu on WSL。准备 Python 3.10+、PyTorch 2.5.1+ 和匹配的 torchvision 0.20.1+，在仓库根目录运行 `pip install -e .`。下例使用支持 BF16 的 CUDA GPU，需将 SAM 2.1 Large 权重放入 `checkpoints/`。

### 使用限制

编译 CUDA 扩展时需要与 PyTorch 匹配的 CUDA 工具包。跳过扩展仍可推理，但会略过清理掩码小孔和散点的后处理。返回的掩码分数是张量，保存蒙版或合成视频需另外处理。

### 开始使用

将按数字命名的 JPEG 帧（如 `00000.jpg`、`00001.jpg`）放入 `frames/`。把示例框替换为首帧中目标左上角和右下角的像素坐标。循环会打印帧序号、对象 ID 列表和该帧掩码分数张量的形状。

```python
import torch
from sam2.build_sam import build_sam2_video_predictor

predictor = build_sam2_video_predictor(
    "configs/sam2.1/sam2.1_hiera_l.yaml",
    "./checkpoints/sam2.1_hiera_large.pt",
)
with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
    state = predictor.init_state("frames")
    predictor.add_new_points_or_box(
        state, frame_idx=0, obj_id=1, box=[80, 60, 320, 240]
    )
    for frame_idx, object_ids, mask_logits in predictor.propagate_in_video(state):
        print(frame_idx, object_ids, mask_logits.shape)
```

### 收录与来源

[2026-12-21 · PR #798](https://github.com/facebookresearch/sam2/pull/798) 在近三个月内有更新，合并状态未核实。[GitHub API](https://api.github.com/repos/facebookresearch/sam2) 在 2026-12-30T04:21:06.316579Z 记录了 20448 Star，达到 1,000 Star 收录门槛。X 搜索仅用于发现项目。

本次为文档复核，未安装或运行上游项目。

[README.md](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/README.md) · [sam2/sam2_video_predictor.py](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/sam2_video_predictor.py) · [sam2/build_sam.py](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/build_sam.py) · [sam2/utils/misc.py](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/utils/misc.py) · [INSTALL.md](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/INSTALL.md) · [pyproject.toml](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/pyproject.toml) · [GitHub API](https://api.github.com/repos/facebookresearch/sam2) · [X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top)

## English

To annotate a moving object, an agent can give SAM 2 a bounding box and object ID on the first frame. The video predictor propagates the segmentation through the clip and returns object IDs and mask scores for each frame so annotators can check the result.

### Features

Use `SAM2ImagePredictor` to segment a still image with clicks or a box, or use the automatic mask generator to find regions across an image. The video predictor tracks objects independently and accepts new objects or corrective clicks after tracking starts.

### Requirements

Upstream recommends Linux or Ubuntu on WSL for Windows. Install Python 3.10+, PyTorch 2.5.1+ and a matching torchvision 0.20.1+, then run `pip install -e .` at the repository root. The example uses a BF16-capable CUDA GPU and the SAM 2.1 Large checkpoint in `checkpoints/`.

### Limitations

Building the CUDA extension requires a toolkit matching PyTorch. Inference can run without the extension, but mask cleanup for small holes and speckles is skipped. The predictor returns score tensors. Saving masks or compositing a video takes an additional step.

### Getting started

Put numerically named JPEG frames such as `00000.jpg` and `00001.jpg` in `frames/`. Replace the box with the top-left and bottom-right pixel coordinates of your target in frame zero. The loop prints each frame index, object IDs and the shape of the mask score tensor.

```python
import torch
from sam2.build_sam import build_sam2_video_predictor

predictor = build_sam2_video_predictor(
    "configs/sam2.1/sam2.1_hiera_l.yaml",
    "./checkpoints/sam2.1_hiera_large.pt",
)
with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
    state = predictor.init_state("frames")
    predictor.add_new_points_or_box(
        state, frame_idx=0, obj_id=1, box=[80, 60, 320, 240]
    )
    for frame_idx, object_ids, mask_logits in predictor.propagate_in_video(state):
        print(frame_idx, object_ids, mask_logits.shape)
```

### Review and sources

GitHub recorded an update to [2026-12-21 · PR #798](https://github.com/facebookresearch/sam2/pull/798) within the three-month review window. Merge status was not checked. The [GitHub API](https://api.github.com/repos/facebookresearch/sam2) snapshot at 2026-12-30T04:21:06.316579Z recorded 20448 stars, meeting the 1,000-star threshold. X searches served only as discovery sources.

This is a documentation review; the upstream software was not installed or run.

[README.md](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/README.md) · [sam2/sam2_video_predictor.py](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/sam2_video_predictor.py) · [sam2/build_sam.py](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/build_sam.py) · [sam2/utils/misc.py](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/utils/misc.py) · [INSTALL.md](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/INSTALL.md) · [pyproject.toml](https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/pyproject.toml) · [GitHub API](https://api.github.com/repos/facebookresearch/sam2) · [X 发现渠道 / Discovery on X 1](https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 2](https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 3](https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top) · [X 发现渠道 / Discovery on X 4](https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:11.278351Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sam2",
    "name": "SAM 2 (Segment Anything Model 2)",
    "repository": "facebookresearch/sam2",
    "repo_node_id": "R_kgDOMcv_UA",
    "category": "media",
    "summary": {
      "zh-CN": "通过 Python 在图像或视频帧上用点或框指定目标，生成分割掩码。SAM 2 支持自动图像分割、多目标跟踪和逐帧掩码传播。",
      "en": "Python library for promptable image and video segmentation. Generate masks from clicks or boxes, segment images automatically and track multiple objects with per-frame masks."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:11.278351Z",
        "en": "2026-12-30T04:21:11.278351Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为视频标注移动物体时，智能体可以把首帧上的目标框和对象 ID 传给 SAM 2。视频预测器将分割结果传播到后续帧，按帧返回对象 ID 和掩码分数，供标注人员复核。",
        "en": "To annotate a moving object, an agent can give SAM 2 a bounding box and object ID on the first frame. The video predictor propagates the segmentation through the clip and returns object IDs and mask scores for each frame so annotators can check the result."
      },
      "source_url": "https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/sam2_video_predictor.py"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "occurred_at": "2026-12-21T10:50:25Z",
        "url": "https://github.com/facebookresearch/sam2/pull/798",
        "detail": "updatedAt",
        "reviewed_at": "2026-12-30T04:21:11.278351Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 PR #798 更新时间为 2026-12-21T10:50:25Z，在评估日前三个月内。仅据此确认活动，未核实合并状态。",
          "en": "GitHub recorded an update to PR #798 at 2026-12-21T10:50:25Z, within the three-month review window. Merge status was not assessed."
        }
      }
    ],
    "sources": [
      {
        "title": "README.md",
        "url": "https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/README.md"
      },
      {
        "title": "sam2/sam2_video_predictor.py",
        "url": "https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/sam2_video_predictor.py"
      },
      {
        "title": "sam2/build_sam.py",
        "url": "https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/build_sam.py"
      },
      {
        "title": "sam2/utils/misc.py",
        "url": "https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/sam2/utils/misc.py"
      },
      {
        "title": "INSTALL.md",
        "url": "https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/INSTALL.md"
      },
      {
        "title": "pyproject.toml",
        "url": "https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/pyproject.toml"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/facebookresearch/sam2"
      },
      {
        "title": "X 发现渠道 / Discovery on X 1",
        "url": "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 2",
        "url": "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 3",
        "url": "https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top"
      },
      {
        "title": "X 发现渠道 / Discovery on X 4",
        "url": "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top"
      }
    ],
    "x_sources": [
      "https://x.com/search?q=github.com%20%28Wan2.1%20OR%20HunyuanVideo%20OR%20CogVideo%20OR%20LTX-Video%20OR%20Mochi%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22lip%20sync%22%20OR%20%22talking%20head%22%20OR%20%22portrait%20animation%22%20OR%20MuseTalk%20OR%20Hallo%20OR%20SadTalker%20OR%20EchoMimic%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28subtitle%20OR%20%22video%20translation%22%20OR%20%22video%20dubbing%22%20OR%20VideoLingo%20OR%20KrillinAI%29%20min_faves%3A3&src=typed_query&f=top",
      "https://x.com/search?q=github.com%20%28%22screen%20recorder%22%20OR%20%22screen%20recording%22%20OR%20obs%20OR%20mediapipe%20OR%20webrtc%29%20min_faves%3A15&src=typed_query&f=top"
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk",
        "web-ui"
      ],
      "capabilities": [
        "image-segmentation",
        "video-object-segmentation",
        "automatic-mask-generation",
        "multi-object-tracking",
        "mask-propagation"
      ],
      "inputs": [
        "image",
        "video",
        "model-weights"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "linux",
        "windows",
        "cuda-gpu"
      ],
      "callable_entrypoint": "from sam2.build_sam import build_sam2_video_predictor",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "facebookresearch/sam2",
    "repo_node_id": "R_kgDOMcv_UA",
    "stargazers_count": 20448,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:21:06.316579Z",
    "source_url": "https://api.github.com/repos/facebookresearch/sam2"
  }
}
```

</details>
