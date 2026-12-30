---
name: ai-station
description: Find and compare open-source tools, CLIs, MCP servers, SDKs and Agent Skills for a concrete engineering or creative task. Use when a user needs help choosing a tool or locating its callable interface, including requests in Chinese such as “我要画 PCB 板子” or “把 PDF 转成 Markdown”.
---

# Select a tool by task

Use step 1 or 2 to find candidates, then verify the match in step 3.

## 1. Search with a shell

Run [query_catalog.py](scripts/query_catalog.py) from the directory containing this skill. Pass the user's task to `--q`, then inspect a result with `--tool <id> --json`.

```sh
python3 scripts/query_catalog.py --q "我要画PCB板子" --json
python3 scripts/query_catalog.py --q "画电路板" --json
python3 scripts/query_catalog.py --tool kicad --json
```

`query_catalog.py` maps colloquial Chinese and English task intents automatically; if an unusual phrasing returns broad matches, refine with a concrete domain term or `--subdomain`. Add `--interface cli,mcp-server,agent-skill` when any of those interfaces will work, or `--exclude-archived` to skip archived projects. Inspect `tool.callable_entrypoint`, `tool.constraints`, `explicit_alternatives` and `workflow_context` for supported calls, alternatives and adjacent workflow stages.

## 2. Search by reading files

Start with [llms.txt](llms.txt) to browse tools by subdomain. For precise filtering, use the [ontology](knowledge-graph/ontology.json) to identify valid terms, then look up IDs in the [graph](knowledge-graph/catalog-graph.json) under `indexes.by_capability` or `indexes.by_interface`. Match those IDs to `nodes.tools`.

## 3. Verify the fit

Follow `doc_path` to `docs/<id>.md`. Check the input and expected output, minimum version, OS, GPU needs, license restrictions and exact command before recommending or invoking a tool. For example, [KiCad](docs/kicad.md#english) supports interactive PCB layout. Its `kicad-cli pcb drc` command checks an existing board against design rules.

Answer in the user's language. Link the entry and explain which interface performs the requested task, what it needs and what it produces. Flag any unverified requirements.
