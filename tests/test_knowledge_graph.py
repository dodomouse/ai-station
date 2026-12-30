"""Offline unit tests for the AI knowledge graph compiler and query CLI."""

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]


def load_module(name: str, rel_path: str):
    spec = importlib.util.spec_from_file_location(name, REPO / rel_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


BUILD_KG = load_module("build_knowledge_graph", "scripts/build_knowledge_graph.py")
QUERY_KG = load_module("query_catalog", "scripts/query_catalog.py")


class KnowledgeGraphTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        (self.root / "knowledge-graph").mkdir()
        shutil.copy2(REPO / "knowledge-graph/ontology.json", self.root / "knowledge-graph/ontology.json")

        self.write_doc(
            "voice-synth",
            name="VoiceSynth",
            repo="org/voice-synth",
            category="media",
            stars=5000,
            summary_en="Local CLI and Python SDK for multilingual text-to-speech narration and WAV export.",
            summary_zh="支持多语种旁白合成与 WAV 导出的本地命令行与 Python SDK。",
            ai_profile={
                "subdomain": "tts-speech-voice",
                "interfaces": ["cli", "python-sdk"],
                "capabilities": ["text-to-speech", "voice-cloning"],
                "inputs": ["text", "audio"],
                "outputs": ["audio", "subtitle-srt"],
                "platforms": ["linux", "macos", "windows"],
                "callable_entrypoint": "voicesynth --text 'hello' -o out.wav",
                "constraints": ["local-offline-capable"],
            },
            alternatives=["alt-tts"],
        )
        self.write_doc(
            "alt-tts",
            name="AltTTS",
            repo="org/alt-tts",
            category="media",
            stars=2000,
            archived=True,
            summary_en="Archived MCP server and CLI for speech synthesis from scripts.",
            summary_zh="已归档的配音合成 MCP 服务与命令行工具。",
            ai_profile={
                "subdomain": "tts-speech-voice",
                "interfaces": ["cli", "mcp-server"],
                "capabilities": ["text-to-speech", "script-narration"],
                "inputs": ["text"],
                "outputs": ["audio"],
                "platforms": ["cross-platform"],
                "callable_entrypoint": "npx alt-tts-mcp",
                "constraints": [],
            },
        )
        self.write_doc(
            "anim-render",
            name="AnimRender",
            repo="org/anim-render",
            category="media",
            stars=8000,
            summary_en="CLI and JS SDK that renders HTML/CSS animations and audio tracks into MP4 videos.",
            summary_zh="将 HTML/CSS 动画与音频合成为 MP4 视频的 CLI 与 JS SDK。",
            ai_profile={
                "subdomain": "video-animation-engines",
                "interfaces": ["cli", "js-ts-sdk"],
                "capabilities": ["programmatic-video-rendering", "audio-video-muxing"],
                "inputs": ["html-css", "audio"],
                "outputs": ["video"],
                "platforms": ["cross-platform"],
                "callable_entrypoint": "npx anim-render render scene.html",
                "constraints": ["requires-browser-runtime"],
            },
        )

    def write_doc(
        self,
        entry_id: str,
        *,
        name: str,
        repo: str,
        category: str,
        stars: int,
        summary_en: str,
        summary_zh: str,
        ai_profile: dict | None,
        archived: bool = False,
        alternatives: list[str] | None = None,
    ):
        metadata = {
            "id": entry_id,
            "name": name,
            "repository": repo,
            "repo_node_id": f"R_{entry_id}",
            "category": category,
            "summary": {"zh-CN": summary_zh, "en": summary_en},
        }
        if alternatives is not None:
            metadata["alternatives"] = alternatives
        if ai_profile is not None:
            metadata["ai_profile"] = ai_profile
        payload = {
            "evaluated_at": "2026-12-30T00:00:00Z",
            "eligibility": {"status": "eligible", "reasons": []},
            "metadata": metadata,
            "snapshot": {
                "full_name": repo,
                "repo_node_id": f"R_{entry_id}",
                "stargazers_count": stars,
                "archived": archived,
                "disabled": False,
                "visibility": "public",
                "last_success_at": "2026-12-30T00:00:00Z",
            },
        }
        md = f"""# {name}

## 中文
{summary_zh}

## English
{summary_en}

## Review evidence
<details>
<summary>Evidence</summary>

```json
{json.dumps(payload, ensure_ascii=False, indent=2)}
```
</details>
"""
        (self.root / "docs" / f"{entry_id}.md").write_text(md, encoding="utf-8")

    def test_build_and_check_roundtrip(self):
        rc = BUILD_KG.main(["--root", str(self.root), "--write"])
        self.assertEqual(0, rc)
        self.assertTrue((self.root / "knowledge-graph/catalog-graph.json").is_file())
        self.assertTrue((self.root / "llms.txt").is_file())
        self.assertEqual(0, BUILD_KG.main(["--root", str(self.root), "--check"]))

        # Archived status auto-attaches archived-upstream constraint
        graph = QUERY_KG.load_graph(self.root)
        alt_node = next(t for t in graph["nodes"]["tools"] if t["id"] == "alt-tts")
        self.assertIn("archived-upstream", alt_node["constraints"])

        # Drift is detected by --check
        (self.root / "llms.txt").write_text("stale", encoding="utf-8")
        self.assertEqual(1, BUILD_KG.main(["--root", str(self.root), "--check"]))

    def test_rejects_invalid_ontology_values(self):
        self.write_doc(
            "bad-tool",
            name="BadTool",
            repo="org/bad",
            category="ai",
            stars=1000,
            summary_en="Invalid profile test.",
            summary_zh="无效配置测试。",
            ai_profile={
                "subdomain": "non-existent-subdomain",
                "interfaces": ["unknown-iface"],
                "capabilities": ["UPPERCASE_BAD"],
                "inputs": ["text"],
                "outputs": ["text"],
                "platforms": ["linux"],
                "callable_entrypoint": None,
                "constraints": [],
            },
        )
        _, _, errors = BUILD_KG.compile_knowledge_graph(self.root)
        self.assertTrue(any("unknown ai_profile.subdomain" in e for e in errors))
        self.assertTrue(any("ai_profile.interfaces invalid" in e for e in errors))
        self.assertTrue(any("invalid capability slug" in e for e in errors))

    def test_query_filters_ranking_and_graph_neighbors(self):
        self.assertEqual(0, BUILD_KG.main(["--root", str(self.root), "--write"]))
        graph = QUERY_KG.load_graph(self.root)

        # Query by capability + interface filter
        mcp_hits = QUERY_KG.query_tools(graph, query="text-to-speech", interfaces={"mcp-server"})
        self.assertEqual(["alt-tts"], [r["id"] for r in mcp_hits])

        # Exclude archived filter
        active_tts = QUERY_KG.query_tools(
            graph, subdomains={"tts-speech-voice"}, exclude_archived=True
        )
        self.assertEqual(["voice-synth"], [r["id"] for r in active_tts])

        # Chinese query matching
        zh_hits = QUERY_KG.query_tools(graph, query="旁白合成")
        self.assertEqual("voice-synth", zh_hits[0]["id"])

        # 1-hop neighbor & workflow downstream I/O compatibility (audio output -> audio input in video-animation-engines)
        neighbors = QUERY_KG.inspect_tool_neighbors(graph, "voice-synth")
        self.assertEqual(["alt-tts"], [x["id"] for x in neighbors["explicit_alternatives"]])
        self.assertEqual(
            ["anim-render"],
            [x["id"] for x in neighbors["workflow_context"]["io_compatible_downstream_tools"]],
        )


class RealRepositoryKnowledgeGraphChecks(unittest.TestCase):
    def test_real_repository_knowledge_graph_and_llms_txt_in_sync(self):
        self.assertEqual(0, BUILD_KG.main(["--root", str(REPO), "--check"]))
        graph = QUERY_KG.load_graph(REPO)
        self.assertGreaterEqual(graph["stats"]["tool_count"], 500)
        # Verify representative AI capability & interface lookups resolve accurately
        pcb_hits = QUERY_KG.query_tools(graph, query="PCB Gerber schematic", interfaces={"cli"})
        self.assertTrue(any(r["id"] == "kicad" for r in pcb_hits[:3]))
        cv_hits = QUERY_KG.query_tools(graph, query="camera calibration lens undistortion")
        self.assertTrue(any(r["id"] == "opencv" for r in cv_hits[:3]))

    def test_real_repository_readme_tables_in_sync(self):
        import subprocess, sys
        res = subprocess.run(
            [sys.executable, "-B", str(REPO / "scripts/sync_readme.py"), "--root", str(REPO), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, res.returncode, res.stderr)


if __name__ == "__main__":
    unittest.main()
