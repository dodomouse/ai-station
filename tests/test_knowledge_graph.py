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
        llms_text = (REPO / "llms.txt").read_text(encoding="utf-8")
        # Verify zero Top-5 truncation: every indexed tool doc_path appears in llms.txt
        for tool in graph["nodes"]["tools"]:
            self.assertIn(f"({tool['doc_path']})", llms_text)

    def test_real_repository_colloquial_task_queries_hit_expected_tools(self):
        graph = QUERY_KG.load_graph(REPO)
        benchmark = [
            ("我要画PCB板子", ["kicad"]),
            ("画电路板", ["kicad"]),
            ("我想自己画一块电路板发给厂家打样", ["kicad"]),
            ("给单片机写实时系统固件并在电脑上做虚拟仿真测试", ["zephyr", "platformio-core", "esp-idf"]),
            ("用代码做机械零件和外壳的三维尺寸建模并出二维工程图纸", ["freecad", "text-to-cad"]),
            ("测测我电脑的显卡显存和内存能带得动多大的本地大模型", ["llmfit"]),
            ("把扫描件文档里的数学公式和复杂表格提取成结构化文稿", ["mineru", "docling", "paddleocr"]),
            ("让智能体直接操作我已经登录好账号的浏览器网页点按钮填表", ["opencli", "browser-use", "agent-browser"]),
            ("给口播或外语视频配音并按说话时间轴自动对齐字幕", ["voicestudio", "whisperx", "moneyprinterturbo"]),
            ("根据一段无声视频的画面动作自动配出同步的脚步声和环境音效", ["mmaudio", "earshot"]),
            ("只拍一张照片就把里面的物体还原成带材质贴图的三维立体模型", ["hunyuan3d-2", "sam-3d-objects", "moge"]),
            ("不用穿动捕服，拿几个普通摄像头拍视频就能提取人体三维骨骼动作", ["freemocap"]),
            ("把传统图形界面的桌面软件封装成智能体能直接调用的终端命令", ["cli-anything"]),
            ("抓包分析网页背后的隐藏网络请求，自动生成能直接调用的代码客户端", ["reverse-api-engineer", "rea"]),
            ("把安卓手机安装包反编译回能看懂的源代码查查里面干了什么", ["jadx", "ghidra", "rea"]),
            ("改一个底层函数之前，先帮我查清楚整个代码库里哪些调用链会受牵连", ["code-review-graph", "code-graph-rag", "graphify"]),
            ("让编程助手记住我上次对话改代码的踩坑经验，下次开新窗口还能接着用", ["claude-mem", "memorax-code", "ai-memory"]),
            ("在苹果自研芯片笔记本上断网本地克隆一段人声给长文章配旁白", ["voicestudio", "mlx-audio", "qwen3-tts"]),
            ("找几个多空辩论的智能体帮我做国内沪深股票财报研报分析和策略回测", ["tradingagents-cn", "tradingagents", "vibe-research"]),
            ("用代码把微积分和线性代数公式推导做成一步步动起来的教学演示视频", ["manim", "manimgl", "huashu-art-motion"]),
            ("只有一张普通显卡，想省显存微调训练一个自己的语言模型", ["unsloth", "llamafactory", "bitsandbytes"]),
            ("automatically cut out awkward dead air and silent pauses from a recorded talk video", ["auto-editor", "ffmpeg-skill", "autoclip"]),
            ("turn a screenshot or screen recording of a website into working frontend webpage code", ["screenshot-to-code", "ai-website-cloner-template", "open-design"]),
            ("figure out where on earth a mystery street photo was taken by matching mountains, roads, and skylines", ["geo-sleuth"]),
            ("record my computer speaker audio during online calls to make searchable meeting notes locally without inviting a bot", ["anarlog", "yogurt", "cicada"]),
            ("lock an autonomous coding assistant inside a sandbox so it cannot read private folders or connect to unauthorized websites", ["openshell", "anthropic-sandbox-runtime", "open-sandbox"]),
            ("plan collision-free grasping paths for a multi-joint robot arm in a physics simulator", ["moveit2", "mujoco", "genesis"]),
        ]
        for query, expected_any in benchmark:
            with self.subTest(query=query):
                top5 = [r["id"] for r in QUERY_KG.query_tools(graph, query=query, limit=5)]
                self.assertTrue(
                    any(exp in top5 for exp in expected_any),
                    f"Query {query!r} top5={top5} missed expected {expected_any}",
                )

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
