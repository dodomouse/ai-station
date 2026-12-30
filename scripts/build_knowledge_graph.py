#!/usr/bin/env python3
"""Deterministically compile docs/*.md + ontology.json into an AI knowledge graph and full llms.txt."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
CAP_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

WORKFLOW_CHAINS = [
    {
        "id": "script-to-narrated-video",
        "title": {
            "en": "Script & brief -> Voiceover synthesis -> Programmatic animation & video render",
            "zh-CN": "脚本策划 -> 语音旁白合成 -> 代码化动画与视频渲染",
        },
        "stages": [
            "agent-skills-prompts",
            "tts-speech-voice",
            "video-animation-engines",
        ],
    },
    {
        "id": "codebase-map-edit-verify",
        "title": {
            "en": "AST & call-graph indexing -> Autonomous coding agent -> Review, testing & sandbox verification",
            "zh-CN": "代码图谱检索 -> 编码智能体修改 -> 代码审查与沙箱测试验证",
        },
        "stages": [
            "code-search-ast-graph",
            "coding-agents-ide",
            "code-review-testing-security",
        ],
    },
    {
        "id": "crawl-parse-index-rag-eval",
        "title": {
            "en": "Web crawling & feed ingestion -> Document/PDF parsing -> Vector/SQL indexing -> RAG & agent evaluation",
            "zh-CN": "网页抓取采集 -> 文档/PDF 解析 -> 向量与分析库索引 -> RAG 与智能体评测",
        },
        "stages": [
            "data-crawling-ingestion",
            "documents-office-publishing",
            "databases-search-analytics",
            "rag-evaluation-safety",
        ],
    },
    {
        "id": "mcp-browser-desktop-control",
        "title": {
            "en": "MCP bridge -> Browser DOM automation -> Desktop & mobile GUI execution",
            "zh-CN": "MCP 协议桥接 -> 浏览器自动化 -> 桌面与移动设备操控",
        },
        "stages": [
            "mcp-servers-bridges",
            "browser-web-automation",
            "desktop-mobile-automation",
        ],
    },
    {
        "id": "robotics-design-perception-sim-control",
        "title": {
            "en": "CAD/PCB & embedded firmware -> Vision & 3D point-cloud perception -> Physics simulation & ROS 2 control",
            "zh-CN": "机械/电路与嵌入式固件 -> 视觉与三维点云感知 -> 物理仿真与 ROS 2 运动控制",
        },
        "stages": [
            "embedded-firmware-eda",
            "image-generation-vision",
            "3d-graphics-spatial",
            "robotics-simulation-control",
        ],
    },
    {
        "id": "llm-finetune-quantize-serve",
        "title": {
            "en": "Post-training & quantization -> Local/distributed inference serving -> Agent workspace integration",
            "zh-CN": "微调与低位宽量化 -> 本地/分布式推理服务 -> 智能体工作台接入",
        },
        "stages": [
            "llm-training-quantization",
            "llm-inference-serving",
            "ai-chat-workspaces",
        ],
    },
]


def extract_review_json(text: str, path_label: str) -> dict:
    anchor_pos = text.find("## Review evidence")
    if anchor_pos == -1:
        anchor_pos = text.find('id="review-evidence"')
    search_start = anchor_pos if anchor_pos != -1 else 0
    details_pos = text.find("<details", search_start)
    if details_pos != -1:
        search_start = details_pos
    m = re.search(r"^```json\s*\n(.*?)\n```", text[search_start:], re.M | re.S)
    if not m:
        raise ValueError(f"{path_label}: missing review JSON block")
    return json.loads(m.group(1))


def validate_ontology_query_expansion(ontology: dict) -> list[str]:
    errors = []
    stopwords = ontology.get("query_stopwords", [])
    if not isinstance(stopwords, list) or any(not isinstance(s, str) or not s.strip() for s in stopwords):
        errors.append("ontology.json: query_stopwords must be a list of non-empty strings")
    aliases = ontology.get("intent_aliases", [])
    if not isinstance(aliases, list):
        errors.append("ontology.json: intent_aliases must be a list")
        return errors
    seen_ids = set()
    valid_subs = set(ontology.get("subdomains", {}))
    for item in aliases:
        if not isinstance(item, dict):
            errors.append("ontology.json: each intent_aliases item must be an object")
            continue
        iid = item.get("id")
        if not isinstance(iid, str) or not CAP_SLUG_RE.fullmatch(iid) or iid in seen_ids:
            errors.append(f"ontology.json: invalid or duplicate intent_aliases id {iid!r}")
        seen_ids.add(iid)
        for key in ("triggers", "expand_tokens", "boost_subdomains"):
            vals = item.get(key)
            if not isinstance(vals, list) or not vals or any(not isinstance(v, str) or not v.strip() for v in vals):
                errors.append(f"ontology.json: intent {iid!r} {key} must be a non-empty list of strings")
                continue
            if key == "boost_subdomains":
                bad = [s for s in vals if s not in valid_subs]
                if bad:
                    errors.append(f"ontology.json: intent {iid!r} unknown boost_subdomains {bad}")
    return errors


def validate_ai_profile(entry_id: str, prof: dict, ontology: dict) -> list[str]:
    errors = []
    if not isinstance(prof, dict):
        return [f"{entry_id}: metadata.ai_profile must be an object"]
    required_keys = {
        "subdomain",
        "interfaces",
        "capabilities",
        "inputs",
        "outputs",
        "platforms",
        "callable_entrypoint",
        "constraints",
    }
    missing = sorted(required_keys - set(prof.keys()))
    extra = sorted(set(prof.keys()) - required_keys)
    if missing:
        errors.append(f"{entry_id}: ai_profile missing keys {missing}")
    if extra:
        errors.append(f"{entry_id}: ai_profile unexpected keys {extra}")
    sub = prof.get("subdomain")
    if sub not in ontology["subdomains"]:
        errors.append(f"{entry_id}: unknown ai_profile.subdomain {sub!r}")
    for key, allowed_list, allow_empty in (
        ("interfaces", ontology["interfaces"], False),
        ("inputs", ontology["modalities"], False),
        ("outputs", ontology["modalities"], False),
        ("platforms", ontology["platforms"], False),
        ("constraints", ontology["constraints"], True),
    ):
        val = prof.get(key)
        allowed = set(allowed_list)
        if not isinstance(val, list) or (not allow_empty and not val):
            errors.append(f"{entry_id}: ai_profile.{key} must be {'a' if allow_empty else 'a non-empty'} list")
            continue
        if len(val) != len(set(val)):
            errors.append(f"{entry_id}: ai_profile.{key} has duplicate values")
        invalid = [x for x in val if x not in allowed]
        if invalid:
            errors.append(f"{entry_id}: ai_profile.{key} invalid values {invalid}")
    caps = prof.get("capabilities")
    if not isinstance(caps, list):
        errors.append(f"{entry_id}: ai_profile.capabilities must be a list")
    else:
        if not (2 <= len(caps) <= 8):
            errors.append(f"{entry_id}: ai_profile.capabilities must contain 2..8 items")
        if len(caps) != len(set(caps)):
            errors.append(f"{entry_id}: ai_profile.capabilities has duplicates")
        for c in caps:
            if not isinstance(c, str) or not CAP_SLUG_RE.fullmatch(c):
                errors.append(f"{entry_id}: invalid capability slug {c!r}")
    ce = prof.get("callable_entrypoint")
    if ce is not None and (not isinstance(ce, str) or not ce.strip()):
        errors.append(f"{entry_id}: callable_entrypoint must be non-empty string or null")
    return errors


def compile_knowledge_graph(root: Path, require_all_profiles: bool = True) -> tuple[dict, str, list[str]]:
    root = Path(root).resolve()
    ontology_path = root / "knowledge-graph/ontology.json"
    ontology = json.loads(ontology_path.read_text(encoding="utf-8"))
    docs = sorted((root / "docs").glob("*.md"))
    if not docs:
        raise ValueError("No docs/*.md entries found")

    errors: list[str] = validate_ontology_query_expansion(ontology)
    tools: list[dict] = []
    edges: set[tuple[str, str, str]] = set()

    by_category: dict[str, list[str]] = defaultdict(list)
    by_subdomain: dict[str, list[str]] = defaultdict(list)
    by_interface: dict[str, list[str]] = defaultdict(list)
    by_capability: dict[str, list[str]] = defaultdict(list)
    by_input: dict[str, list[str]] = defaultdict(list)
    by_output: dict[str, list[str]] = defaultdict(list)
    by_platform: dict[str, list[str]] = defaultdict(list)

    all_doc_ids = {p.stem for p in docs}

    for doc_file in docs:
        rel_path = doc_file.relative_to(root).as_posix()
        data = extract_review_json(doc_file.read_text(encoding="utf-8"), rel_path)
        meta = data["metadata"]
        snap = data["snapshot"]
        tid = meta["id"]
        cat = meta["category"]
        repo = meta.get("current_repository") or meta["repository"]
        historical_repo = meta["repository"] if meta.get("current_repository") else None
        stars = snap["stargazers_count"]
        archived = bool(snap.get("archived"))

        prof = meta.get("ai_profile")
        if prof is None:
            if require_all_profiles:
                errors.append(f"{rel_path}: missing metadata.ai_profile")
            continue
        prof_errors = validate_ai_profile(tid, prof, ontology)
        if prof_errors:
            errors.extend(prof_errors)
            continue

        constraints = list(prof["constraints"])
        if archived and "archived-upstream" not in constraints:
            constraints.append("archived-upstream")

        raw_aliases = meta.get("aliases") or {}
        aliases_zh = list(raw_aliases.get("zh-CN") or []) if isinstance(raw_aliases, dict) else []
        aliases_en = list(raw_aliases.get("en") or []) if isinstance(raw_aliases, dict) else []
        alternatives = [a for a in (meta.get("alternatives") or []) if a in all_doc_ids and a != tid]

        tool_node = {
            "id": tid,
            "name": meta["name"],
            "aliases": {"en": aliases_en, "zh-CN": aliases_zh},
            "repository": repo,
            **({"historical_repository": historical_repo} if historical_repo else {}),
            "repo_node_id": meta["repo_node_id"],
            "category": cat,
            "subdomain": prof["subdomain"],
            "stars": stars,
            "archived": archived,
            "doc_path": rel_path,
            "summary": {
                "en": meta["summary"]["en"],
                "zh-CN": meta["summary"]["zh-CN"],
            },
            "interfaces": sorted(prof["interfaces"]),
            "capabilities": list(prof["capabilities"]),
            "inputs": sorted(prof["inputs"]),
            "outputs": sorted(prof["outputs"]),
            "platforms": sorted(prof["platforms"]),
            "callable_entrypoint": prof["callable_entrypoint"],
            "constraints": sorted(constraints),
            "alternatives": sorted(set(alternatives)),
        }
        tools.append(tool_node)

        t_uri = f"tool:{tid}"
        edges.add((t_uri, "BELONGS_TO_CATEGORY", f"category:{cat}"))
        edges.add((t_uri, "IN_SUBDOMAIN", f"subdomain:{prof['subdomain']}"))
        by_category[cat].append(tid)
        by_subdomain[prof["subdomain"]].append(tid)

        for iface in tool_node["interfaces"]:
            edges.add((t_uri, "EXPOSES_INTERFACE", f"interface:{iface}"))
            by_interface[iface].append(tid)
        for cap in tool_node["capabilities"]:
            edges.add((t_uri, "PROVIDES_CAPABILITY", f"capability:{cap}"))
            by_capability[cap].append(tid)
        for inp in tool_node["inputs"]:
            edges.add((t_uri, "ACCEPTS_INPUT", f"modality:{inp}"))
            by_input[inp].append(tid)
        for outp in tool_node["outputs"]:
            edges.add((t_uri, "PRODUCES_OUTPUT", f"modality:{outp}"))
            by_output[outp].append(tid)
        for plat in tool_node["platforms"]:
            edges.add((t_uri, "SUPPORTS_PLATFORM", f"platform:{plat}"))
            by_platform[plat].append(tid)
        for con in tool_node["constraints"]:
            edges.add((t_uri, "HAS_CONSTRAINT", f"constraint:{con}"))
        for alt in tool_node["alternatives"]:
            edges.add((t_uri, "ALTERNATIVE_TO", f"tool:{alt}"))

    for wf in WORKFLOW_CHAINS:
        stages = wf["stages"]
        for s1, s2 in zip(stages, stages[1:]):
            edges.add((f"subdomain:{s1}", "WORKFLOW_NEXT_STAGE", f"subdomain:{s2}"))

    tools.sort(key=lambda t: t["id"])
    stars_by_id = {t["id"]: t["stars"] for t in tools}

    def sort_ids(id_list: list[str]) -> list[str]:
        return sorted(set(id_list), key=lambda x: (-stars_by_id.get(x, 0), x))

    sorted_edges = [
        {"source": s, "relation": r, "target": t}
        for s, r, t in sorted(edges)
    ]

    indexes = {
        "by_category": {k: sort_ids(by_category[k]) for k in sorted(by_category)},
        "by_subdomain": {k: sort_ids(by_subdomain[k]) for k in sorted(by_subdomain)},
        "by_interface": {k: sort_ids(by_interface[k]) for k in sorted(by_interface)},
        "by_capability": {k: sort_ids(by_capability[k]) for k in sorted(by_capability)},
        "by_input": {k: sort_ids(by_input[k]) for k in sorted(by_input)},
        "by_output": {k: sort_ids(by_output[k]) for k in sorted(by_output)},
        "by_platform": {k: sort_ids(by_platform[k]) for k in sorted(by_platform)},
    }

    graph = {
        "schema_version": "ai-station-knowledge-graph/v1",
        "ontology_version": ontology["schema_version"],
        "stats": {
            "tool_count": len(tools),
            "category_count": len(indexes["by_category"]),
            "subdomain_count": len(indexes["by_subdomain"]),
            "interface_count": len(indexes["by_interface"]),
            "capability_count": len(indexes["by_capability"]),
            "edge_count": len(sorted_edges),
            "workflow_count": len(WORKFLOW_CHAINS),
            "intent_alias_count": len(ontology.get("intent_aliases", [])),
        },
        "query_expansion": {
            "query_stopwords": ontology.get("query_stopwords", []),
            "intent_aliases": ontology.get("intent_aliases", []),
        },
        "nodes": {
            "categories": [
                {"id": cat, "tool_count": len(indexes["by_category"].get(cat, []))}
                for cat in ontology["categories"]
                if cat in indexes["by_category"]
            ],
            "subdomains": [
                {
                    "id": sub,
                    "description": desc,
                    "tool_count": len(indexes["by_subdomain"].get(sub, [])),
                }
                for sub, desc in ontology["subdomains"].items()
                if sub in indexes["by_subdomain"]
            ],
            "interfaces": [
                {"id": iface, "tool_count": len(indexes["by_interface"].get(iface, []))}
                for iface in ontology["interfaces"]
                if iface in indexes["by_interface"]
            ],
            "workflows": WORKFLOW_CHAINS,
            "tools": tools,
        },
        "edges": sorted_edges,
        "indexes": indexes,
    }

    llms_txt = render_llms_txt(graph)
    return graph, llms_txt, errors


def render_llms_txt(graph: dict) -> str:
    stats = graph["stats"]
    tools_by_id = {t["id"]: t for t in graph["nodes"]["tools"]}
    lines = [
        "# ai-station",
        "",
        f"> AI-native open-source engineering dictionary and capability knowledge graph covering all {stats['tool_count']} verified GitHub repositories across {stats['subdomain_count']} functional subdomains.",
        "",
        "## How AI Agents Should Query This Repository",
        "",
        "1. **Fast CLI Graph Query (recommended when shell execution is available, <50ms, supports colloquial Chinese & English task queries):**",
        "   - Natural-language task lookup: `python3 scripts/query_catalog.py --q \"我要画PCB板子\" --json` or `python3 scripts/query_catalog.py --q \"画电路板\" --json`",
        "   - Filter by callable interface / modality: `python3 scripts/query_catalog.py --q \"browser automation\" --interface cli,mcp-server,agent-skill --exclude-archived --json`",
        "   - Inspect one tool + 1-hop alternatives & workflow neighbors: `python3 scripts/query_catalog.py --tool kicad --json`",
        "2. **Direct File Access (when shell execution is unavailable):**",
        "   - Every single one of the catalog's tools is indexed below by functional subdomain with its ID, GitHub `owner/repo`, callable interfaces, entrypoint, and capability summary (zero Top-N truncation).",
        "   - Controlled ontology & intent aliases: [knowledge-graph/ontology.json](knowledge-graph/ontology.json)",
        "   - Full entity-relation graph & O(1) inverted indexes: [knowledge-graph/catalog-graph.json](knowledge-graph/catalog-graph.json)",
        "   - Detailed setup, version floors, limitations & verifiable sources per tool: `docs/<tool_id>.md`",
        "",
        "## Callable Interface Distribution",
        "",
    ]
    for iface_node in graph["nodes"]["interfaces"]:
        lines.append(f"- `{iface_node['id']}`: {iface_node['tool_count']} tools")

    lines.extend(["", "## Multi-Stage AI Workflow Chains", ""])
    for wf in graph["nodes"]["workflows"]:
        chain_str = " -> ".join(f"`{s}`" for s in wf["stages"])
        lines.append(f"- **{wf['id']}** ({wf['title']['en']}): {chain_str}")

    lines.extend(
        [
            "",
            f"## Complete Subdomain & Tool Capability Directory (All {stats['tool_count']} Tools)",
            "",
        ]
    )
    for sub_node in graph["nodes"]["subdomains"]:
        sid = sub_node["id"]
        tids = graph["indexes"]["by_subdomain"].get(sid, [])
        lines.append(f"### `{sid}` ({sub_node['tool_count']} tools) — {sub_node['description']}")
        lines.append("")
        for tid in tids:
            t = tools_by_id[tid]
            ifaces = ",".join(t["interfaces"])
            entry_part = f" · entry: `{t['callable_entrypoint']}`" if t["callable_entrypoint"] else ""
            arch_part = " · [ARCHIVED]" if t["archived"] else ""
            lines.append(
                f"- [{t['name']}]({t['doc_path']}) (`{tid}` · `{t['repository']}` · interfaces: `{ifaces}`{entry_part}{arch_part}): "
                f"{t['summary']['en']}"
            )
        lines.append("")

    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="Write catalog-graph.json and llms.txt")
    mode.add_argument("--check", action="store_true", help="Verify catalog-graph.json and llms.txt are up to date")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    graph, llms_txt, errors = compile_knowledge_graph(root, require_all_profiles=True)
    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        print(f"Knowledge graph build: FAIL ({len(errors)} profile errors)", file=sys.stderr)
        return 1

    graph_path = root / "knowledge-graph/catalog-graph.json"
    llms_path = root / "llms.txt"
    graph_json = json.dumps(graph, ensure_ascii=False, indent=2) + "\n"

    if args.write:
        graph_path.parent.mkdir(parents=True, exist_ok=True)
        graph_path.write_text(graph_json, encoding="utf-8")
        llms_path.write_text(llms_txt, encoding="utf-8")
        print(
            f"Knowledge graph written: {graph['stats']['tool_count']} tools, "
            f"{graph['stats']['capability_count']} capabilities, "
            f"{graph['stats']['edge_count']} edges."
        )
        return 0

    drift = []
    if not graph_path.is_file() or graph_path.read_text(encoding="utf-8") != graph_json:
        drift.append("knowledge-graph/catalog-graph.json is out of sync with docs/*.md (run scripts/build_knowledge_graph.py --write)")
    if not llms_path.is_file() or llms_path.read_text(encoding="utf-8") != llms_txt:
        drift.append("llms.txt is out of sync with docs/*.md (run scripts/build_knowledge_graph.py --write)")
    if drift:
        for msg in drift:
            print(msg, file=sys.stderr)
        return 1
    print(
        f"Knowledge graph check: PASS ({graph['stats']['tool_count']} tools, "
        f"{graph['stats']['edge_count']} edges)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
