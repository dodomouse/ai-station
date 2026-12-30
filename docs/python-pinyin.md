# python-pinyin (pypinyin)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[mozillazg/python-pinyin](https://github.com/mozillazg/python-pinyin)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 5414 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343537Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

`python-pinyin`（PyPI 包名 `pypinyin`）是 MIT 开源的 Python 汉字转拼音库与命令行工具，支持按词组上下文智能匹配多音字读音、简体与基础繁体转换、多种拼音与注音符号（Bopomofo/威妥玛拼音）风格切换、连读变调以及自定义词典扩展，广泛用于识字教学注音、中文 TTS 前端文本归一化、拼音检索与中文排序。

AI 编码智能体或语音/教学流水线在生成中文生字注音卡片、构造语音合成（G2P）发音标注、实现人名/词条首字母索引或声调转换时，可直接导入 `from pypinyin import pinyin, lazy_pinyin, Style` 或在终端调用 `pypinyin` CLI 完成离线确定性转换。

### 主要功能

- **词组级多音字匹配与多风格输出**：提供 `pinyin()`（支持 `heteronym=True` 返回多音字候选列表）与 `lazy_pinyin()`（单读音一维列表），支持带调号、数字标调（`Style.TONE2` / `Style.TONE3`）、首字母（`Style.FIRST_LETTER`）、严格声母（`Style.INITIALS`）、注音符号（`Style.BOPOMOFO`）与威妥玛拼音（`Style.WADEGILES`）。
- **变调、轻声与字符细节控制**：支持三声连读等变调规则（`tone_sandhi=True`，如 `你好` 转为 `ni2 ha3o`）、使用数字 `5` 标记轻声（`neutral_tone_with_five=True`）以及用 `ü` 替代默认 `v` 输出（`v_to_u=True`）。
- **自定义词库、外部分词接入与命令行工具**：支持 `load_phrases_dict` / `load_single_dict` 覆盖读音、直接传入 `jieba` 等外部分词后的词列表，兼容 `pypinyin-dict`（如 `cc_cedict`、`kxhc1983`）与 `pypinyin-g2pW`，并附带 `pypinyin` 及 `python -m pypinyin.tools.toneconvert` 命令行工具。

### 环境要求

- 跨平台纯 Python 运行环境，`pyproject.toml` 声明兼容 Python 2.7、CPython 3.4–3.15 及 PyPy3（`requires-python = ">=2.6, !=3.0.*, !=3.1.*, !=3.2.*, <4"`）。
- 可通过 `pip install pypinyin` 或 `uv add pypinyin` 直接安装，无需联网或 GPU。

### 使用限制

- 默认不标注轻声数字（需显式开启 `neutral_tone_with_five=True`），无声调风格默认将 `ü` 输出为 `v`（需 `v_to_u=True` 保留 `ü`），且无拼音字符默认原样返回。
- `Style.INITIALS` 默认遵循《汉语拼音方案》严格声母规则，`y`、`w`、`yu` 不作为声母而返回空字符串；若需首字母索引或非严格声母，应改用 `Style.FIRST_LETTER` 或设置 `strict=False`。复杂歧义句建议先用外部中文分词或加载扩展词库复核。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在 Python 环境中执行 `pip install pypinyin`（或 `uv add pypinyin`）安装包。
2. 在代码中调用 `from pypinyin import pinyin, lazy_pinyin, Style`，例如执行 `pinyin('中心', heteronym=True)` 获取多音字注音，或 `lazy_pinyin('你好', style=Style.TONE2, tone_sandhi=True)` 获取变调结果。
3. 命令行快速注音与标调转换可直接运行 `pypinyin 音乐` 或 `python -m pypinyin.tools.toneconvert to-tone 'zhong4 xin1'`，更多自定义词库与未登录字符处理参阅 [pypinyin 官方文档](https://pypinyin.readthedocs.io/)。

### 收录与来源

AI 任务用途已依据官方 `README.rst`、`pyproject.toml` 与词典生成脚本核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（5414），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-20 · Release v0.56.0](https://github.com/mozillazg/python-pinyin/releases/tag/v0.56.0) 及对应版本提交 [Commit b8b5cca](https://github.com/mozillazg/python-pinyin/commit/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5)。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [中文 README / README.rst](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/README.rst)
- [英文 README / README_en.rst](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/README_en.rst)
- [项目清单 / pyproject.toml](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/pyproject.toml)
- [词组词典生成脚本 / gen_phrases_dict.py](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/gen_phrases_dict.py)
- [官方文档 / Official documentation](https://pypinyin.readthedocs.io)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/mozillazg/python-pinyin)

## English

`python-pinyin` (published on PyPI as `pypinyin`) is an MIT-licensed Python library and CLI utility that converts Chinese characters (Hanzi) into Pinyin for phonetic reading annotation, Chinese sorting, search indexing, and speech/NLP preprocessing.

AI coding agents, educational flashcard generators, and Chinese TTS/G2P pipelines can call `from pypinyin import pinyin, lazy_pinyin, Style` or run the `pypinyin` CLI offline to disambiguate polyphonic phrases, format tone marks or Bopomofo/Wade-Giles transcriptions, and apply tone sandhi rules.

### Features

- **Phrase-aware polyphonic conversion and multiple phonetic styles**: Exposes `pinyin()` (with `heteronym=True` for multi-reading characters) and `lazy_pinyin()`, supporting diacritic tones, numeric tone styles (`Style.TONE2`, `Style.TONE3`), first letters (`Style.FIRST_LETTER`), strict initials (`Style.INITIALS`), Bopomofo/Zhuyin (`Style.BOPOMOFO`), and Wade-Giles (`Style.WADEGILES`).
- **Tone sandhi, neutral tones, and `ü` formatting**: Configurable options for tone sandhi (`tone_sandhi=True`, e.g., converting `nǐ hǎo` to `ní hǎo`), marking neutral tones with `5` (`neutral_tone_with_five=True`), and outputting `ü` instead of `v` in toneless styles (`v_to_u=True`).
- **Custom dictionaries, pre-segmented inputs, and CLI utilities**: Supports runtime overrides via `load_phrases_dict` and `load_single_dict`, pre-tokenized word lists from segmenters such as `jieba`, external dictionary packages (`pypinyin-dict`), and CLI commands (`pypinyin` and `python -m pypinyin.tools.toneconvert`).

### Requirements

- OS-independent Python runtime compatible with Python 2.7, CPython 3.4–3.15, and PyPy3 (`requires-python = ">=2.6, !=3.0.*, !=3.1.*, !=3.2.*, <4"` in `pyproject.toml`).
- Installable offline-ready from PyPI via `pip install pypinyin` or `uv add pypinyin`.

### Limitations

- By default, neutral tones carry no numeric marker unless `neutral_tone_with_five=True` is passed, `ü` is rendered as `v` in toneless styles unless `v_to_u=True` is enabled, and non-Hanzi characters are returned unchanged.
- Under `Style.INITIALS`, strict compliance with the official *汉语拼音方案* treats `y`, `w`, and `yu` as non-initials (returning empty strings) unless `strict=False` or `Style.FIRST_LETTER` is used; domain-specific names or ambiguous segmentation boundaries may require external word segmentation or custom dictionaries.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Install the package with `pip install pypinyin` or `uv add pypinyin`.
2. Import `from pypinyin import pinyin, lazy_pinyin, Style` in Python and pass a string or pre-segmented word list (for example, `pinyin('中心', heteronym=True)` or `lazy_pinyin('中心')`).
3. For quick terminal annotation or tone-format conversion, run `pypinyin 音乐` or `python -m pypinyin.tools.toneconvert to-tone 'zhong4 xin1'`, and consult [pypinyin.readthedocs.io](https://pypinyin.readthedocs.io) for custom dictionary hooks.

### Review and sources

The Python API, CLI usage, and phonetic edge-case rules were reviewed against `README.rst`, `README_en.rst`, `pyproject.toml`, and dictionary tooling in the repository. The Star snapshot at 2026-12-30T05:34:14.618574Z records 5414 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-20 · Release v0.56.0](https://github.com/mozillazg/python-pinyin/releases/tag/v0.56.0) and version bump [Commit b8b5cca](https://github.com/mozillazg/python-pinyin/commit/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5).

This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [中文 README / README.rst](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/README.rst)
- [英文 README / README_en.rst](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/README_en.rst)
- [项目清单 / pyproject.toml](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/pyproject.toml)
- [词组词典生成脚本 / gen_phrases_dict.py](https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/gen_phrases_dict.py)
- [官方文档 / Official documentation](https://pypinyin.readthedocs.io)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/mozillazg/python-pinyin)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343537Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "python-pinyin",
    "name": "python-pinyin (pypinyin)",
    "repository": "mozillazg/python-pinyin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjgzMDEyNg==",
    "category": "development",
    "summary": {
      "zh-CN": "支持词组多音字消歧、多拼音/注音/威妥玛风格、连读变调与自定义词库的 MIT 开源 Python 汉字转拼音库及 CLI 工具（`pypinyin`）。",
      "en": "MIT-licensed Python library and CLI (`pypinyin`) converting Chinese characters to Pinyin, Bopomofo, or Wade-Giles with phrase-based polyphonic disambiguation, tone sandhi, and custom dictionaries."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343537Z",
        "en": "2026-12-30T05:34:22.343537Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编程智能体生成中文识字注音材料、构建中文语音合成（TTS/G2P）文本前端以及实现拼音索引提供离线确定性的 Python SDK 与 CLI。",
        "en": "Provides a deterministic offline Python SDK and CLI used by coding agents and NLP/TTS pipelines for Chinese phonetic annotation, G2P preprocessing, and Pinyin search indexing."
      },
      "source_url": "https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/README.rst"
    },
    "activity_evidence": [
      {
        "type": "release",
        "url": "https://github.com/mozillazg/python-pinyin/releases/tag/v0.56.0",
        "occurred_at": "2026-12-20T14:29:47Z",
        "reviewed_at": "2026-12-30T05:34:22.343537Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "发布 v0.56.0 版本，证明仓库在近 3 个日历月复核窗口内持续维护。",
          "en": "Published release v0.56.0 within the three-calendar-month review window."
        }
      },
      {
        "type": "commit",
        "url": "https://github.com/mozillazg/python-pinyin/commit/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5",
        "occurred_at": "2026-12-20T11:07:36Z",
        "reviewed_at": "2026-12-30T05:34:22.343537Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "默认分支将版本从 0.55.0 升级至 0.56.0 的提交记录。",
          "en": "Default-branch commit bumping the package version from 0.55.0 to 0.56.0."
        }
      }
    ],
    "sources": [
      {
        "title": "中文 README / README.rst",
        "url": "https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/README.rst"
      },
      {
        "title": "英文 README / README_en.rst",
        "url": "https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/README_en.rst"
      },
      {
        "title": "项目清单 / pyproject.toml",
        "url": "https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/pyproject.toml"
      },
      {
        "title": "词组词典生成脚本 / gen_phrases_dict.py",
        "url": "https://github.com/mozillazg/python-pinyin/blob/b8b5ccac2da6ff32828e087db2d35ebbe9f7cbe5/gen_phrases_dict.py"
      },
      {
        "title": "官方文档 / Official documentation",
        "url": "https://pypinyin.readthedocs.io"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/mozillazg/python-pinyin"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk",
        "cli"
      ],
      "capabilities": [
        "hanzi-to-pinyin-conversion",
        "polyphonic-phrase-disambiguation",
        "bopomofo-and-wadegiles-styles",
        "tone-sandhi-and-tone-conversion",
        "custom-pinyin-dictionary-loading"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "from pypinyin import pinyin, lazy_pinyin",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "mozillazg/python-pinyin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjgzMDEyNg==",
    "stargazers_count": 5414,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/mozillazg/python-pinyin"
  }
}
```

</details>
