#!/usr/bin/env python3
"""Zero-dependency AI Agent CLI for querying the ai-station tool knowledge graph."""

import argparse
import json
import math
from pathlib import Path
import re
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
TOKEN_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*|[\u4e00-\u9fff]{2,}")
# Only split on pure grammatical particles; never strip characters like 向/用/对/去/上/中/按 that form technical words
CJK_PARTICLE_RE = re.compile(r"[的了把将和与或及呢吧吗呀、，。！？；：]")
EN_STOPWORDS = {
    "a", "an", "the", "to", "of", "in", "on", "for", "and", "or", "so", "it",
    "is", "are", "be", "by", "my", "me", "we", "our", "from", "into", "with",
    "without", "can", "cannot", "out", "up", "as", "at", "that", "this", "what",
    "where", "which", "who", "how", "make", "turn", "use", "using", "get",
    "find", "build", "run", "during", "inside", "figure",
}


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


def _trigger_matches(trig: str, q_low: str) -> bool:
    if all(ord(c) < 128 for c in trig):
        return re.search(r"(?<![a-z0-9])" + re.escape(trig) + r"(?![a-z0-9])", q_low) is not None
    return trig in q_low


def analyze_query(query: str, graph: dict) -> dict:
    q_low = query.strip().lower()
    if not q_low:
        return {
            "primary_tokens": [],
            "expanded_tokens": [],
            "boosted_subdomains": set(),
            "matched_intents": [],
        }

    expansion = graph.get("query_expansion") or {}
    stopwords = sorted(
        (s.strip().lower() for s in expansion.get("query_stopwords", []) if s.strip()),
        key=len,
        reverse=True,
    )
    intent_aliases = expansion.get("intent_aliases", [])

    matched_intents = []
    expanded_tokens = []
    boosted_subdomains = set()

    for rule in intent_aliases:
        triggers = [t.lower() for t in rule.get("triggers", [])]
        if any(_trigger_matches(trig, q_low) for trig in triggers):
            matched_intents.append(rule["id"])
            for et in rule.get("expand_tokens", []):
                et_low = et.lower()
                if et_low not in expanded_tokens:
                    expanded_tokens.append(et_low)
            for sub in rule.get("boost_subdomains", []):
                boosted_subdomains.add(sub.lower())

    cleaned = q_low
    for sw in stopwords:
        if all(ord(c) < 128 for c in sw):
            cleaned = re.sub(r"(?<![a-z0-9])" + re.escape(sw) + r"(?![a-z0-9])", " ", cleaned)
        else:
            cleaned = cleaned.replace(sw, " ")
    cleaned = CJK_PARTICLE_RE.sub(" ", cleaned)

    raw_tokens = TOKEN_RE.findall(cleaned)
    primary_tokens = []
    for tok in raw_tokens:
        if tok in EN_STOPWORDS:
            continue
        if all(ord(c) < 128 for c in tok) and len(tok) < 2:
            continue
        if tok not in primary_tokens:
            primary_tokens.append(tok)
        if "-" in tok:
            for part in tok.split("-"):
                if len(part) >= 2 and part not in EN_STOPWORDS and part not in primary_tokens:
                    primary_tokens.append(part)
        elif len(tok) >= 3 and all("\u4e00" <= c <= "\u9fff" for c in tok):
            for i in range(len(tok) - 1):
                bg = tok[i : i + 2]
                if bg not in primary_tokens:
                    primary_tokens.append(bg)

    if not primary_tokens and not expanded_tokens:
        for tok in TOKEN_RE.findall(q_low):
            if tok not in EN_STOPWORDS and tok not in primary_tokens:
                primary_tokens.append(tok)

    expanded_only = [t for t in expanded_tokens if t not in primary_tokens]
    return {
        "primary_tokens": primary_tokens,
        "expanded_tokens": expanded_only,
        "boosted_subdomains": boosted_subdomains,
        "matched_intents": matched_intents,
    }


def _text_has_tok(tok: str, text: str, is_short_ascii: bool) -> bool:
    if not text:
        return False
    if is_short_ascii:
        return re.search(r"(?<![a-z0-9])" + re.escape(tok) + r"(?![a-z0-9])", text) is not None
    return tok in text


def _match_token_on_tool(tok: str, fields: dict) -> float:
    is_short_ascii = len(tok) <= 3 and all(ord(c) < 128 for c in tok)
    score = 0.0
    if tok == fields["tid"] or tok == fields["name_low"]:
        score += 42.0
    elif (
        _text_has_tok(tok, fields["tid"], is_short_ascii)
        or _text_has_tok(tok, fields["name_low"], is_short_ascii)
        or _text_has_tok(tok, fields["repo_low"], is_short_ascii)
        or _text_has_tok(tok, fields["aliases_text"], is_short_ascii)
    ):
        score += 24.0
    if any(tok == c or tok in c.split("-") for c in fields["caps"]) or _text_has_tok(
        tok, fields["caps_text"], is_short_ascii
    ):
        score += 18.0
    if _text_has_tok(tok, fields["sub_low"], is_short_ascii):
        score += 12.0
    if _text_has_tok(tok, fields["ifaces_text"], is_short_ascii) or _text_has_tok(
        tok, fields["io_text"], is_short_ascii
    ):
        score += 10.0
    if _text_has_tok(tok, fields["plat_con_text"], is_short_ascii):
        score += 10.0
    if _text_has_tok(tok, fields["entry_text"], is_short_ascii):
        score += 10.0
    if _text_has_tok(tok, fields["sum_en"], is_short_ascii) or _text_has_tok(
        tok, fields["sum_zh"], is_short_ascii
    ):
        score += 10.0
    return score


def score_tool(tool: dict, query: str, q_info: dict) -> float:
    primary_tokens = q_info["primary_tokens"]
    expanded_tokens = q_info["expanded_tokens"]
    boosted_subdomains = q_info["boosted_subdomains"]

    if not primary_tokens and not expanded_tokens and not boosted_subdomains:
        return math.log10(max(tool["stars"], 1) + 10)

    q_low = query.strip().lower()
    fields = {
        "tid": tool["id"].lower(),
        "name_low": tool["name"].lower(),
        "repo_low": tool["repository"].lower(),
        "aliases_text": " ".join(
            tool.get("aliases", {}).get("en", []) + tool.get("aliases", {}).get("zh-CN", [])
        ).lower(),
        "caps": [c.lower() for c in tool["capabilities"]],
        "caps_text": " ".join(c.lower() for c in tool["capabilities"]),
        "sub_low": tool["subdomain"].lower(),
        "ifaces_text": " ".join(tool["interfaces"]).lower(),
        "io_text": " ".join(tool["inputs"] + tool["outputs"]).lower(),
        "plat_con_text": " ".join(tool["platforms"] + tool.get("constraints", [])).lower(),
        "entry_text": (tool.get("callable_entrypoint") or "").lower(),
        "sum_en": tool["summary"]["en"].lower(),
        "sum_zh": tool["summary"]["zh-CN"].lower(),
    }

    score = 0.0
    if q_low == fields["tid"] or q_low == fields["name_low"] or q_low == fields["repo_low"]:
        score += 120.0
    elif len(q_low) >= 4 and (
        q_low in fields["tid"] or q_low in fields["name_low"] or q_low in fields["repo_low"]
    ):
        score += 55.0
    if q_low in fields["caps"]:
        score += 50.0
    elif len(q_low) >= 4 and (q_low in fields["sum_en"] or q_low in fields["sum_zh"]):
        score += 25.0

    primary_hits = 0
    for tok in primary_tokens:
        s = _match_token_on_tool(tok, fields)
        if s > 0:
            score += s
            primary_hits += 1

    expanded_hits = 0
    for tok in expanded_tokens:
        s = _match_token_on_tool(tok, fields)
        if s > 0:
            score += s * 0.72
            expanded_hits += 1

    subdomain_hit = fields["sub_low"] in boosted_subdomains
    if subdomain_hit and (primary_hits > 0 or expanded_hits > 0):
        score += 28.0

    if primary_hits == 0 and expanded_hits == 0:
        return 0.0

    if primary_tokens:
        effective_hits = primary_hits + min(expanded_hits * 0.6, len(primary_tokens))
        coverage_ratio = min(effective_hits / len(primary_tokens), 1.0)
        score *= 0.55 + 0.45 * coverage_ratio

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

    explicit_alts = set(target.get("alternatives") or [])
    for edge in graph["edges"]:
        if edge["relation"] == "ALTERNATIVE_TO":
            if edge["source"] == f"tool:{tool_id}":
                explicit_alts.add(edge["target"].removeprefix("tool:"))
            elif edge["target"] == f"tool:{tool_id}":
                explicit_alts.add(edge["source"].removeprefix("tool:"))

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
    q_info = analyze_query(query, graph)
    has_query = bool(q_info["primary_tokens"] or q_info["expanded_tokens"])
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

        sc = score_tool(tool, query, q_info)
        if has_query and sc <= 0:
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
    parser.add_argument("--q", default="", help="Keyword / colloquial task / capability query (English or Chinese)")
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

    q_info = analyze_query(args.q, graph)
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
        print(
            json.dumps(
                {
                    "query": args.q,
                    "matched_intents": q_info["matched_intents"],
                    "count": len(results),
                    "results": results,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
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
