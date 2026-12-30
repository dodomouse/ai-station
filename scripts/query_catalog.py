#!/usr/bin/env python3
"""Zero-dependency AI Agent CLI for querying the ai-station tool knowledge graph."""

import argparse
import json
import math
from pathlib import Path
import re
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
TOKEN_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*|[\u4e00-\u9fff]{2,}|[\u4e00-\u9fff]")


def load_graph(root: Path) -> dict:
    graph_path = Path(root).resolve() / "knowledge-graph/catalog-graph.json"
    if not graph_path.is_file():
        raise FileNotFoundError(
            f"Missing {graph_path}; run `python3 scripts/build_knowledge_graph.py --write` first."
        )
    return json.loads(graph_path.read_text(encoding="utf-8"))


def parse_csv_set(value: str | None) -> set[str]:
    if not value:
        return set()
    return {item.strip().lower() for item in value.split(",") if item.strip()}


def tokenize(query: str) -> list[str]:
    q = query.strip().lower()
    if not q:
        return []
    raw_tokens = TOKEN_RE.findall(q)
    expanded = []
    for tok in raw_tokens:
        expanded.append(tok)
        if "-" in tok:
            expanded.extend(part for part in tok.split("-") if len(part) >= 2)
    # Expand multi-char CJK chunks into bigrams as well for resilient Chinese matching
    for tok in list(raw_tokens):
        if len(tok) >= 3 and all("\u4e00" <= c <= "\u9fff" for c in tok):
            for i in range(len(tok) - 1):
                expanded.append(tok[i : i + 2])
    seen = []
    for t in expanded:
        if t not in seen:
            seen.append(t)
    return seen


def score_tool(tool: dict, query: str, tokens: list[str]) -> float:
    if not tokens:
        return math.log10(max(tool["stars"], 1) + 10)

    q_low = query.strip().lower()
    tid = tool["id"].lower()
    name_low = tool["name"].lower()
    repo_low = tool["repository"].lower()
    aliases_text = " ".join(
        tool.get("aliases", {}).get("en", []) + tool.get("aliases", {}).get("zh-CN", [])
    ).lower()
    caps = [c.lower() for c in tool["capabilities"]]
    caps_text = " ".join(caps)
    sub_low = tool["subdomain"].lower()
    ifaces_text = " ".join(tool["interfaces"]).lower()
    io_text = " ".join(tool["inputs"] + tool["outputs"]).lower()
    entry_text = (tool.get("callable_entrypoint") or "").lower()
    sum_en = tool["summary"]["en"].lower()
    sum_zh = tool["summary"]["zh-CN"].lower()

    score = 0.0
    if q_low == tid or q_low == name_low or q_low == repo_low:
        score += 120.0
    elif q_low in tid or q_low in name_low or q_low in repo_low:
        score += 55.0
    if q_low in caps:
        score += 50.0
    elif q_low in sum_en or q_low in sum_zh:
        score += 25.0

    matched_tokens = 0
    for tok in tokens:
        tok_hit = False
        if tok == tid or tok == name_low:
            score += 40.0
            tok_hit = True
        elif tok in tid or tok in name_low or tok in repo_low or tok in aliases_text:
            score += 22.0
            tok_hit = True
        if any(tok == c or tok in c.split("-") for c in caps) or tok in caps_text:
            score += 18.0
            tok_hit = True
        if tok in sub_low:
            score += 12.0
            tok_hit = True
        if tok in ifaces_text or tok in io_text:
            score += 10.0
            tok_hit = True
        if entry_text and tok in entry_text:
            score += 10.0
            tok_hit = True
        if tok in sum_en or tok in sum_zh:
            score += 9.0
            tok_hit = True
        if tok_hit:
            matched_tokens += 1

    if matched_tokens == 0:
        return 0.0

    coverage_ratio = matched_tokens / len(tokens)
    score *= 0.5 + 0.5 * coverage_ratio
    score += min(math.log10(max(tool["stars"], 1) + 1), 6.0) * 1.2
    if tool.get("archived"):
        score *= 0.85
    return round(score, 3)


def inspect_tool_neighbors(graph: dict, tool_id: str, peer_limit: int = 6) -> dict:
    tools_by_id = {t["id"]: t for t in graph["nodes"]["tools"]}
    if tool_id not in tools_by_id:
        raise KeyError(f"Unknown tool id: {tool_id}")
    target = tools_by_id[tool_id]
    target_caps = set(target["capabilities"])
    target_ifaces = set(target["interfaces"])
    target_outputs = set(target["outputs"])

    # 1. Explicit bidirectional ALTERNATIVE_TO edges
    explicit_alts = set(target.get("alternatives") or [])
    for edge in graph["edges"]:
        if edge["relation"] == "ALTERNATIVE_TO":
            if edge["source"] == f"tool:{tool_id}":
                explicit_alts.add(edge["target"].removeprefix("tool:"))
            elif edge["target"] == f"tool:{tool_id}":
                explicit_alts.add(edge["source"].removeprefix("tool:"))

    # 2. Same-subdomain capability similarity peers
    same_sub_ids = graph["indexes"]["by_subdomain"].get(target["subdomain"], [])
    peer_scores = []
    for pid in same_sub_ids:
        if pid == tool_id or pid in explicit_alts:
            continue
        cand = tools_by_id[pid]
        overlap_caps = len(target_caps & set(cand["capabilities"]))
        overlap_ifaces = len(target_ifaces & set(cand["interfaces"]))
        sim = overlap_caps * 3.0 + overlap_ifaces * 1.0 + math.log10(max(cand["stars"], 1) + 1) * 0.2
        peer_scores.append((sim, pid))
    peer_scores.sort(key=lambda x: (-x[0], x[1]))

    # 3. Workflow upstream & downstream subdomains + I/O complementary tools
    upstream_subs, downstream_subs = set(), set()
    for edge in graph["edges"]:
        if edge["relation"] == "WORKFLOW_NEXT_STAGE":
            if edge["target"] == f"subdomain:{target['subdomain']}":
                upstream_subs.add(edge["source"].removeprefix("subdomain:"))
            elif edge["source"] == f"subdomain:{target['subdomain']}":
                downstream_subs.add(edge["target"].removeprefix("subdomain:"))

    downstream_tools = []
    for dsub in sorted(downstream_subs):
        for cand_id in graph["indexes"]["by_subdomain"].get(dsub, []):
            cand = tools_by_id[cand_id]
            if target_outputs & set(cand["inputs"]):
                downstream_tools.append(cand_id)
            if len(downstream_tools) >= peer_limit:
                break

    def compact(tid: str) -> dict:
        t = tools_by_id[tid]
        return {
            "id": t["id"],
            "name": t["name"],
            "repository": t["repository"],
            "subdomain": t["subdomain"],
            "interfaces": t["interfaces"],
            "capabilities": t["capabilities"],
            "stars": t["stars"],
            "doc_path": t["doc_path"],
            "summary_en": t["summary"]["en"],
        }

    return {
        "tool": target,
        "explicit_alternatives": [compact(aid) for aid in sorted(explicit_alts) if aid in tools_by_id],
        "same_subdomain_peers": [compact(pid) for _, pid in peer_scores[:peer_limit]],
        "workflow_context": {
            "upstream_subdomains": sorted(upstream_subs),
            "downstream_subdomains": sorted(downstream_subs),
            "io_compatible_downstream_tools": [compact(did) for did in downstream_tools[:peer_limit]],
        },
    }


def query_tools(
    graph: dict,
    *,
    query: str = "",
    categories: set[str] | None = None,
    subdomains: set[str] | None = None,
    interfaces: set[str] | None = None,
    capabilities: set[str] | None = None,
    inputs: set[str] | None = None,
    outputs: set[str] | None = None,
    platforms: set[str] | None = None,
    exclude_archived: bool = False,
    min_stars: int = 0,
    limit: int = 15,
) -> list[dict]:
    tokens = tokenize(query)
    matched = []
    for tool in graph["nodes"]["tools"]:
        if exclude_archived and tool.get("archived"):
            continue
        if tool["stars"] < min_stars:
            continue
        if categories and tool["category"].lower() not in categories:
            continue
        if subdomains and tool["subdomain"].lower() not in subdomains:
            continue
        if interfaces and not (interfaces & {x.lower() for x in tool["interfaces"]}):
            continue
        if capabilities and not (capabilities & {x.lower() for x in tool["capabilities"]}):
            continue
        if inputs and not (inputs & {x.lower() for x in tool["inputs"]}):
            continue
        if outputs and not (outputs & {x.lower() for x in tool["outputs"]}):
            continue
        if platforms:
            t_plats = {x.lower() for x in tool["platforms"]}
            if "cross-platform" not in t_plats and not (platforms & t_plats):
                continue

        sc = score_tool(tool, query, tokens)
        if tokens and sc <= 0:
            continue
        matched.append((sc, tool))

    matched.sort(key=lambda pair: (-pair[0], -pair[1]["stars"], pair[1]["id"]))
    results = []
    for sc, t in matched[:limit]:
        results.append(
            {
                "score": sc,
                "id": t["id"],
                "name": t["name"],
                "repository": t["repository"],
                "category": t["category"],
                "subdomain": t["subdomain"],
                "interfaces": t["interfaces"],
                "capabilities": t["capabilities"],
                "inputs": t["inputs"],
                "outputs": t["outputs"],
                "platforms": t["platforms"],
                "callable_entrypoint": t["callable_entrypoint"],
                "constraints": t["constraints"],
                "stars": t["stars"],
                "archived": t["archived"],
                "doc_path": t["doc_path"],
                "summary": t["summary"],
            }
        )
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    parser.add_argument("--q", default="", help="Keyword / capability / task query (English or Chinese)")
    parser.add_argument("--category", help="Comma-separated category filter")
    parser.add_argument("--subdomain", help="Comma-separated subdomain filter")
    parser.add_argument("--interface", help="Comma-separated callable interface filter (e.g. cli,mcp-server,agent-skill)")
    parser.add_argument("--capability", help="Comma-separated capability slug filter")
    parser.add_argument("--input", dest="input_mod", help="Comma-separated input modality filter")
    parser.add_argument("--output", dest="output_mod", help="Comma-separated output modality filter")
    parser.add_argument("--platform", help="Comma-separated runtime platform filter")
    parser.add_argument("--exclude-archived", action="store_true")
    parser.add_argument("--min-stars", type=int, default=0)
    parser.add_argument("--tool", help="Inspect a single tool ID and its 1-hop knowledge-graph neighbors")
    parser.add_argument("--workflow", help="Inspect tools grouped by stages of a workflow chain ID")
    parser.add_argument("--list-subdomains", action="store_true")
    parser.add_argument("--list-interfaces", action="store_true")
    parser.add_argument("--list-workflows", action="store_true")
    parser.add_argument("--limit", type=int, default=15)
    parser.add_argument("--json", action="store_true", help="Output structured JSON for AI agents")
    args = parser.parse_args(argv)

    graph = load_graph(args.root)

    if args.list_subdomains:
        payload = graph["nodes"]["subdomains"]
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            for s in payload:
                print(f"{s['id']} ({s['tool_count']}): {s['description']}")
        return 0

    if args.list_interfaces:
        payload = graph["nodes"]["interfaces"]
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            for i in payload:
                print(f"{i['id']}: {i['tool_count']} tools")
        return 0

    if args.list_workflows:
        payload = graph["nodes"]["workflows"]
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            for wf in payload:
                print(f"{wf['id']}: {' -> '.join(wf['stages'])} | {wf['title']['en']}")
        return 0

    if args.workflow:
        wfs = {w["id"]: w for w in graph["nodes"]["workflows"]}
        if args.workflow not in wfs:
            print(f"Unknown workflow: {args.workflow}", file=sys.stderr)
            return 1
        wf = wfs[args.workflow]
        tools_by_id = {t["id"]: t for t in graph["nodes"]["tools"]}
        stages_out = []
        for st in wf["stages"]:
            tids = graph["indexes"]["by_subdomain"].get(st, [])[: args.limit]
            stages_out.append(
                {
                    "subdomain": st,
                    "tools": [
                        {
                            "id": tid,
                            "name": tools_by_id[tid]["name"],
                            "repository": tools_by_id[tid]["repository"],
                            "interfaces": tools_by_id[tid]["interfaces"],
                            "callable_entrypoint": tools_by_id[tid]["callable_entrypoint"],
                            "doc_path": tools_by_id[tid]["doc_path"],
                            "summary_en": tools_by_id[tid]["summary"]["en"],
                        }
                        for tid in tids
                    ],
                }
            )
        out = {"workflow": wf, "stages": stages_out}
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if args.tool:
        try:
            payload = inspect_tool_neighbors(graph, args.tool, peer_limit=args.limit)
        except KeyError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    results = query_tools(
        graph,
        query=args.q,
        categories=parse_csv_set(args.category),
        subdomains=parse_csv_set(args.subdomain),
        interfaces=parse_csv_set(args.interface),
        capabilities=parse_csv_set(args.capability),
        inputs=parse_csv_set(args.input_mod),
        outputs=parse_csv_set(args.output_mod),
        platforms=parse_csv_set(args.platform),
        exclude_archived=args.exclude_archived,
        min_stars=args.min_stars,
        limit=args.limit,
    )

    if args.json:
        print(json.dumps({"count": len(results), "results": results}, ensure_ascii=False, indent=2))
    else:
        for r in results:
            ifaces = ",".join(r["interfaces"])
            caps = ",".join(r["capabilities"][:4])
            print(
                f"[{r['id']}] {r['name']} ({r['repository']}, ★{r['stars']}) "
                f"| subdomain={r['subdomain']} | interfaces={ifaces} | caps={caps}\n"
                f"  EN: {r['summary']['en']}\n"
                f"  ZH: {r['summary']['zh-CN']}\n"
                f"  Doc: {r['doc_path']}"
                + (f" | Entry: {r['callable_entrypoint']}" if r["callable_entrypoint"] else "")
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
