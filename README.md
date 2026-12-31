<p align="center">
  <img src="assets/readme/logo.svg" alt="ai-station" width="96" />
</p>

<a id="ai-station"></a>

<h1 align="center">ai-station</h1>

<p align="center">An open-source engineering dictionary for the AI era. Look up by task, verify setup and limits.</p>

<p align="center">
  <a href="#included"><img src="https://img.shields.io/badge/included-1272-2563eb?style=flat-square" alt="1272 included projects" /></a>
  <a href="#categories"><img src="https://img.shields.io/badge/categories-9-0f766e?style=flat-square" alt="9 categories" /></a>
  <img src="https://img.shields.io/badge/languages-English%20%2F%20%E4%B8%AD%E6%96%87-7c3aed?style=flat-square" alt="English and Chinese" />
</p>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center"><a href="#featured">Task workflows</a> · <a href="#categories">Categories</a> · <a href="#criteria">Criteria</a> · <a href="#contributing">Contributing</a></p>

<p align="center">
  <img src="assets/readme/hero.en.svg" alt="An open-source engineering dictionary for the AI era covering AI tools, development, media, documents, data, automation and operations" width="960" />
</p>

The catalog contains **1272 included projects** across nine categories. Each project has one bilingual dictionary entry covering its purpose, callable entrypoints, features, requirements, limitations, getting started and verifiable sources.

Use it as an open-source reference dictionary for the AI era—whether you are looking for an AI-native tool, a CLI/MCP/SDK building block that Codex, Claude Code or Gemini can call directly, or a source codebase worth studying. Read the entry in your browser, check its constraints, then follow the upstream setup guide.

<a id="start"></a>

## Find a tool

For task-based tool selection in Claude Code, Codex or Gemini, load [SKILL.md](SKILL.md) from the repository root.

**AI agents with shell access** can run [query_catalog.py](scripts/query_catalog.py) from the repository root. Search by task and interface, then pass a result’s `id` to `--tool` to inspect its entrypoint, constraints and related tools.

```sh
python3 scripts/query_catalog.py --q "cross-session memory" --interface cli,mcp-server,agent-skill --json
python3 scripts/query_catalog.py --tool hindsight --json
```

**Without a shell**, start with [llms.txt](llms.txt). Look up valid filters in the [ontology](knowledge-graph/ontology.json), then use `indexes.by_capability` or `indexes.by_interface` in [knowledge-graph/catalog-graph.json](knowledge-graph/catalog-graph.json) to find tool IDs. Follow each tool’s `doc_path` for setup and limits.

**To browse manually**

1. **Start with a task.** Try the [featured entries](#featured) or choose one of the [nine categories](#categories).
2. **Narrow the list.** Expand a category and use Ctrl/⌘+F for a name or purpose. GitHub repository search also covers the individual pages in `docs/`.
3. **Check the fit.** Open the entry, read its requirements and usage limits, then continue to the upstream documentation.

<p align="center">
  <img src="assets/readme/workflow.en.svg" alt="Choose a purpose, read the entry, then follow upstream documentation" width="960" />
</p>

<a id="featured"></a>

## Featured starting points

Six entries for common tasks. Selection reflects documented use cases; it is not a ranking or a claim of hands-on testing.

| What you want to do | Entry | Check before using |
| --- | --- | --- |
| Find models that fit your machine | [llmfit](docs/llmfit.md#english) | Estimates RAM and VRAM fit; estimates are not measured speed. |
| Diagram your technology stack | [Stack Diagram](docs/stack-diagram.md#english) | Exports SVG, HTML or PNG; PNG needs browser dependencies. |
| Create videos with web technology | [Hyperframes](docs/hyperframes.md#english) | Renders HTML/CSS animation to MP4; needs Node.js, FFmpeg and Chromium. |
| Organize research notes and long-form writing | [Zettlr](docs/zettlr.md#english) | Markdown, citations and exports; configure bibliography and export tools. |
| Monitor hosts and services | [Netdata Agent](docs/netdata.md#english) | Covers the open-source Agent core; the Web UI and Cloud have separate licenses. |
| Connect mobile devices to agents | [Mobile MCP](docs/mobile-mcp.md#english) | Controls Android/iOS apps; needs an MCP client and platform device tools. |

<a id="criteria"></a>

## Inclusion criteria

New additions and reassessments (`policy_id: ai-dictionary-2026-12-25`) are checked against three criteria:

1. **AI-era task utility (no empty shells).** The project is AI-native (models, agents, MCP servers, skills, RAG, evaluation) or a reusable general-purpose open-source building block (CLI, SDK, protocol, media/animation engine, dataset, benchmark or textbook) with a clear task in AI or agent workflows, a verifiable callable entrypoint or example, and concrete outputs. Hype-only repositories and link-only lists are excluded.
2. **Traceable activity within three calendar months.** A traceable commit, PR, issue or release link and date within the past three calendar months; documentation updates and bot commits count. `pushed_at` alone does not qualify.
3. **Meets the Star or velocity threshold (satisfy any one):**
   - **Track A (Established):** At least **1,000 total Stars**.
   - **Track B (Monthly breakout):** At least **500 net new Stars within 1 calendar month** (`star_growth_evidence.window = "1m"`, backed by verifiable start and end total-Star snapshots).
   - **Track C (7-day fast riser):** At least **200 net new Stars within an exact 7×24h (7-day UTC) window** (`star_growth_evidence.window = "7d"`, backed by two verifiable total-Star snapshots, matching `repo_node_id`, a verifiable in-repo `artifact_url` at a 40-char commit SHA `blob` or `release`, a callable `entrypoint`, and a bilingual `reusable_artifact` summary).
   - **GitHub Trending** (daily or weekly) is used as a discovery channel and may be recorded in source metadata, not as a substitute for two-snapshot net Star growth.

Each window ends on the assessment date (UTC) and extends back by the corresponding calendar months or days. Licensing is not an admission condition. Stars in the catalog are point-in-time snapshots, not a live ranking; inclusion does not establish performance, compatibility or security through runtime testing. Check the requirements and limits in each entry before use.

Entries retained in the 2026-11-17 migration (`legacy_admissions`) and user-authorized exceptions (`explicit_admissions`) keep their original assessment snapshots until reassessment under the [current criteria](catalog-policy.json).

For [SFX Kit](docs/sfx-kit.md#english) only, the user waived the age limit on activity evidence for this professional sound library, including future reviews. A dated activity link, AI task utility and the Star threshold remain required.

### Common end-to-end task chains

| Workflow chain | Where to look |
| --- | --- |
| Write script → Synthesize voiceover → Render animation → Edit & export | [AI tools](#included-ai) → [Images, audio and video](#included-media) |
| Search codebase → Edit & review → Run in sandbox → Deploy & monitor | [Development](#included-development) → [Deployment and operations](#included-operations) |
| Crawl & parse sources → Index vectors/graphs → Evaluate RAG/agents | [Data processing](#included-data) → [AI tools](#included-ai) |
| Learn architecture → Run labs → Build agent skills | [Knowledge and learning](#included-knowledge) → [Development](#included-development) |
| Design a robot → Process sensor data → Train in simulation → Test motion control | [Development](#included-development) → [Data processing](#included-data) → [AI tools](#included-ai) → [Automation](#included-automation) |

<a id="categories"></a>

## Browse by category

Choose a category, then expand its list. Each of the 1272 projects appears once in the directory, under its primary use.

| Category | Find | Count |
| --- | --- | ---: |
| [AI tools](#included-ai) | Models, agents, memory and knowledge bases | [316](#included-ai) |
| [Development](#included-development) | Coding, review, interfaces and engineering | [391](#included-development) |
| [Images, audio and video](#included-media) | Images, animation, audio and video creation | [240](#included-media) |
| [Documents and productivity](#included-productivity) | Writing, notes, office and everyday tools | [65](#included-productivity) |
| [Automation](#included-automation) | Scheduling, devices and application control | [50](#included-automation) |
| [Deployment and operations](#included-operations) | Deployment, monitoring, systems and services | [43](#included-operations) |
| [Data processing](#included-data) | Data queries, research and analysis | [103](#included-data) |
| [Terminal and shell](#included-terminal) | Terminals and command-line tools | [9](#included-terminal) |
| [Knowledge and learning](#included-knowledge) | Textbooks, atlases and interactive learning | [55](#included-knowledge) |

<a id="included"></a>

## Included (1272)

Open a name for its bilingual entry. Stars below are point-in-time snapshots, not a live ranking.

<a id="included-ai"></a>

<details>
<summary><strong>AI tools</strong> · 316 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [acme](docs/acme.md#english) | Compose policies, learners and environments for reinforcement learning experiments. | AI tools | 4121 |
| [ADK for Go](docs/adk-go.md#english) | Define Go agent workflows and orchestrate models and tools. | AI tools | 9150 |
| [ADK for Java](docs/adk-java.md#english) | Define language model agents in Java and integrate tools and conversation logic. | AI tools | 1841 |
| [ADK for Python](docs/adk-python.md#english) | Define a Python root agent and run tool-enabled sessions from the terminal. | AI tools | 22889 |
| [ADK for TypeScript](docs/adk-js.md#english) | Define TypeScript agents and tools and run interactive development sessions. | AI tools | 1593 |
| [adk-recipes](docs/adk-recipes.md#english) | Adapt runnable ADK recipes and connect tools for retail product search. | AI tools | 10852 |
| [adk-web](docs/adk-web.md#english) | Debug agent sessions visually and inspect tool calls and events. | AI tools | 1093 |
| [AG-UI](docs/ag-ui.md#english) | Event-based agent-to-UI protocol specification with Python, TypeScript, and .NET SDKs for streaming typed events, shared state, tool calls, and human interrupts. | AI tools | 21514 |
| [Agency Agents](docs/agency-agents.md#english) | Role-based AI agent instruction library and host-conversion scripts providing workflows, output specs, and deliverable templates across engineering and design. | AI tools | 168864 |
| [Agensh](docs/agensh.md#english) | Divide development work across agents and track their progress through task links. | AI tools | 2257 |
| [Agent Beacon](docs/agent-beacon.md#english) | CLI, MCP server, and agent-skill toolkit (`beacon`) that captures coding-agent session traces as local JSONL and exposes reviewed working memory for reuse. | AI tools | 3543 |
| [Agent Governance Toolkit](docs/agent-governance-toolkit.md#english) | Apply policies to agent actions and check whether tool calls are allowed. | AI tools | 6877 |
| [Agent Reach](docs/agent-reach.md#english) | CLI search and content-extraction toolset installed via uv that equips command-line agents to read webpages, video platforms, forums, and Chinese social media. | AI tools | 112225 |
| [agent-lightning](docs/agent-lightning.md#english) | Collect agent traces and optimize policies or prompts using training backends. | AI tools | 19387 |
| [agent-toolkit-for-aws](docs/agent-toolkit-for-aws.md#english) | Install AWS plugins and MCP tools for service queries and cloud configuration. | AI tools | 3880 |
| [Agenta](docs/agenta.md#english) | Self-hosted or cloud web workspace and chat-channel platform (Slack, Telegram, WhatsApp) for building shared team agents with app tools, permissions, and approvals. | AI tools | 4915 |
| [agentmesh](docs/agentmesh.md#english) | Network agents privately and discover tools and models published by peers. | AI tools | 2017 |
| [agents-cli](docs/agents-cli.md#english) | Configure coding assistants with skills for building and testing agents. | AI tools | 6666 |
| [agentscope](docs/agentscope.md#english) | Connect Python agents to models, tools and MCP services and inspect execution in a console. | AI tools | 38166 |
| [agentscope-java](docs/agentscope-java.md#english) | Embed agents in Java services and consume replies and tool activity through calls or streamed events. | AI tools | 6767 |
| [AgentTeams](docs/agentteams.md#english) | Delegate tasks to workers and inspect shared files, conversations and task replays in a managed agent team. | AI tools | 6454 |
| [Agno](docs/agno.md#english) | Python multi-agent framework and AgentOS runtime deploying stateful agents, teams, and workflows as HTTP APIs and MCP services with Postgres memory and UI tracing. | AI tools | 43216 |
| [ai-app-lab](docs/ai-app-lab.md#english) | Compose model and tool calls with Arkitect and expose a conversational handler as a local service. | AI tools | 2459 |
| [AI-Infra-Guard](docs/ai-infra-guard.md#english) | Review model refusal behavior on a compliance dataset using a local evaluation interface. | AI tools | 8128 |
| [ai-memory](docs/ai-memory.md#english) | Cross-session memory CLI, MCP server, lifecycle hooks, and HTTP/web viewer storing Git-backed Markdown knowledge, session handoffs, and document imports for coding agents. | AI tools | 15919 |
| [aidlc-workflows](docs/aidlc-workflows.md#english) | Guide coding assistants through development stages and turn requirements into verifiable delivery steps. | AI tools | 7632 |
| [AIOpsLab](docs/aiopslab.md#english) | Reproduce service failures in isolated clusters and evaluate agent diagnosis and recovery. | AI tools | 1064 |
| [AirLLM](docs/airllm.md#english) | Python/PyTorch (and Apple Silicon MLX) inference library (`AutoModel`) that splits and streams LLM weights layer by layer to cut VRAM usage, with streamed LoRA examples. | AI tools | 42524 |
| [alpasim](docs/alpasim.md#english) | Connect sensor rendering, vehicle motion and driving models in closed-loop simulation and log each rollout. | AI tools | 1360 |
| [alphafold3](docs/alphafold3.md#english) | Predict three-dimensional complex structures from structured inputs and inspect confidence estimates. | AI tools | 8932 |
| [alphagenome](docs/alphagenome.md#english) | Retrieve functional predictions for genomic intervals and compare signal tracks. | AI tools | 2286 |
| [amazon-q-developer-cli](docs/amazon-q-developer-cli.md#english) | Start Amazon Q terminal sessions and generate changes from project context. | AI tools | 1984 |
| [amplifier](docs/amplifier.md#english) | Organize projects in an AI workspace and interact through desktop or shell. | AI tools | 3130 |
| [android_env](docs/android-env.md#english) | Expose Android screens to learning agents and collect feedback from touch actions. | AI tools | 1273 |
| [android_world](docs/android-world.md#english) | Run Android emulator tasks and evaluate agents against device state. | AI tools | 1068 |
| [AngelSlim](docs/angelslim.md#english) | Apply dynamic FP8 post-training quantization to a language model and save the compressed checkpoint. | AI tools | 1879 |
| [apex](docs/apex.md#english) | Use fused Adam updates and normalization in PyTorch training to reduce separate kernel launches. | AI tools | 9018 |
| [apm](docs/apm.md#english) | Resolve agent package manifests and lock skill dependencies. | AI tools | 4683 |
| [ARTEX](docs/artex.md#english) | Self-hosted Docker/Go autonomous penetration-testing platform with planner/worker agents, recording MITM proxy, asset/exploration graphs, scope gates, and verified HTTP findings. | AI tools | 39386 |
| [ASPIRE](docs/aspire.md#english) | Discover and refine robotic skills through simulated tasks and repeatable validation plans. | AI tools | 1161 |
| [aspire-samples](docs/aspire-samples.md#english) | Adapt an Aspire agent sample and expose OpenAI interactions through FastAPI. | AI tools | 1211 |
| [AstrBot](docs/astrbot.md#english) | Self-hosted Python/Docker messaging bot platform and WebUI connecting multi-provider LLMs, RAG knowledge bases, MCP tools, skills, and sandboxes to Telegram, Lark, and WeCom. | AI tools | 47065 |
| [aurora](docs/aurora.md#english) | Process weather fields with an Earth system foundation model and forecast atmospheric states. | AI tools | 1060 |
| [AutoFA](docs/autofa.md#english) | Mine agent trajectories for recurring errors and inspect failure reports with highlighted evidence. | AI tools | 1058 |
| [Automodel](docs/automodel.md#english) | Launch language and vision-language model fine-tuning from YAML recipes and configure distributed execution. | AI tools | 1194 |
| [autoresearch](docs/autoresearch.md#english) | autoresearch guides an agent with Markdown instructions to edit a single-GPU GPT pretraining script, compare validation scores and memory use across five-minute runs and log experiments in TSV. | AI tools | 103363 |
| [Axolotl](docs/axolotl.md#english) | YAML-driven Python CLI and PyTorch post-training framework for full fine-tuning, LoRA, QLoRA, multimodal training, and preference alignment across multi-GPU and multi-node clusters. | AI tools | 12735 |
| [azure-skills](docs/azure-skills.md#english) | Inspect projects with Azure deployment skills and validate generated configuration. | AI tools | 1736 |
| [Basalt](docs/basalt.md#english) | Local C++/CUDA LLM and VLM inference server (`basalt serve`) for NVIDIA Blackwell GPUs with system-RAM MoE offloading, NVFP4/FP8 quantization, and OpenAI/Anthropic HTTP APIs. | AI tools | 4666 |
| [BettaFish](docs/bettafish.md#english) | Python/Flask web app, Docker stack, and CLI multi-agent public-opinion research system combining web/social crawling, sentiment analysis, SQL queries, and HTML/PDF/MD reports. | AI tools | 42701 |
| [big_vision](docs/big-vision.md#english) | Configure vision model training and learn from contrastive image-text pairs. | AI tools | 3593 |
| [bitsandbytes](docs/bitsandbytes.md#english) | Python/PyTorch low-bit quantization library providing 8-bit optimizers, `LLM.int8()` mixed-precision inference, and 4-bit linear layers for memory-efficient QLoRA fine-tuning. | AI tools | 8543 |
| [Brainmaxxing](docs/brainmaxxing.md#english) | Save corrections and engineering lessons from Claude Code sessions as Markdown notes for later sessions, planning and code review. | AI tools | 1303 |
| [brax](docs/brax.md#english) | Simulate rigid bodies in parallel and compare trajectories across physics pipelines. | AI tools | 3293 |
| [bsuite](docs/bsuite.md#english) | Benchmark reinforcement learning algorithms on small tasks and track learning behavior. | AI tools | 1570 |
| [Cherry Studio](docs/cherry-studio.md#english) | Cross-platform desktop AI workspace integrating cloud and local LLM chat (Ollama/LM Studio), configurable agents with MCP and Skills, OCR, and PDF/Office/web RAG knowledge bases. | AI tools | 53595 |
| [chronos-forecasting](docs/chronos-forecasting.md#english) | Forecast future distributions from historical measurements using pretrained Chronos models. | AI tools | 6653 |
| [Claude Skills by Alireza Rezvani](docs/alirezarezvani-claude-skills.md#english) | Multi-domain AI coding-agent skill pack, role playbooks, and stdlib Python scripts covering engineering, product, marketing, DCF/financial analysis, i18n checks, and FMEA. | AI tools | 29928 |
| [Claude-Mem](docs/claude-mem.md#english) | Coding-agent memory plugin combining lifecycle hooks, a local background worker, an LLM observer, and a search UI to record session observations and inject cross-session context. | AI tools | 117552 |
| [cli-agent-orchestrator](docs/cli-agent-orchestrator.md#english) | Coordinate coding assistants across isolated terminals and track delegated work. | AI tools | 2071 |
| [Codex ChatGPT Web Bridge](docs/codex-chatgpt-web.md#english) | Third-party cross-platform desktop launcher, isolated browser, and MCP bridge connecting a signed-in local ChatGPT Web session to Codex project files, tools, and approvals. | AI tools | 15746 |
| [colibri](docs/colibri.md#english) | C local LLM inference engine and CLI (`coli chat`/`coli serve`) streaming MoE weights across VRAM, RAM, and disk over CPU/Vulkan/CUDA with OpenAI and Anthropic HTTP APIs. | AI tools | 51605 |
| [concordia](docs/concordia.md#english) | Configure social simulations and record interactions between generative agents. | AI tools | 2040 |
| [context-ontology-accelerator](docs/context-ontology-accelerator.md#english) | Connect ontologies and data sources in a knowledge graph and serve semantic context through MCP. | AI tools | 1552 |
| [CrewAI](docs/crewai.md#english) | Python multi-agent orchestration framework combining autonomous role-based agent `Crews` with deterministic event-driven `Flows` and tool integrations for multi-step AI automation. | AI tools | 61025 |
| [cudnn-frontend](docs/cudnn-frontend.md#english) | Compose tensors and convolutions into cuDNN graphs and build execution plans for forward passes. | AI tools | 1038 |
| [curobo](docs/curobo.md#english) | Compute end-effector poses in batches from joint angles and differentiate position loss for motion planning. | AI tools | 2119 |
| [cutlass](docs/cutlass.md#english) | Compose matrix and convolution kernels from CUDA templates and profile alternative implementations. | AI tools | 10883 |
| [CyberBattleSim](docs/cyberbattlesim.md#english) | Compare episode lengths and cumulative rewards for defensive agents in abstract network simulations. | AI tools | 1808 |
| [Decepticon](docs/decepticon.md#english) | Docker-backed autonomous red-team CLI (`decepticon`), MCP server, skill, web workspace, and Python SDK executing OPPLAN security test chains in isolated tmux sandboxes. | AI tools | 9285 |
| [deep-learning-containers](docs/deep-learning-containers.md#english) | Start vLLM with prebuilt deep learning containers and submit inference requests. | AI tools | 1216 |
| [DeepInfer](docs/deepinfer.md#english) | Offline distributed LLM inference engine and high-performance compute kernels for DeepSeek models (such as DeepSeek V4.1 Flash) targeting Linux NVIDIA CUDA and Huawei Ascend CANN. | AI tools | 26102 |
| [DeepSeek chat-demo](docs/deepseek-chat-demo.md#english) | Static browser web chat UI for the DeepSeek API featuring streaming replies, conversation tree branching, file attachments, speech input, and IndexedDB history import/export. | AI tools | 3890 |
| [DeepSpeed](docs/deepspeed.md#english) | PyTorch distributed training and inference optimization library and launcher providing ZeRO/ZeRO-Infinity sharding, CPU/NVMe offloading, and data/pipeline/sequence parallelism. | AI tools | 43332 |
| [DeepTutor](docs/deeptutor.md#english) | Self-hosted web/desktop AI learning workspace (PyPI/Docker) with CLI, skills, and MCP server combining citation-grounded RAG tutoring, quizzes, learning paths, and notebooks. | AI tools | 59827 |
| [deepvariant](docs/deepvariant.md#english) | Classify variants from aligned sequencing data and produce scored variant records. | AI tools | 3865 |
| [DeerFlow](docs/deer-flow.md#english) | Self-hosted Docker/local multi-agent workspace and Gateway runtime coordinating delegated subagents, persistent memory, extensible skills, and sandboxed file/command execution. | AI tools | 85439 |
| [Diffusion Policy](docs/diffusion-policy.md#english) | PyTorch visuomotor robot policy learning library (diffusion_policy) using conditional action diffusion for state/image imitation learning, MuJoCo benchmarks, and UR5 real-robot deployment. | AI tools | 4796 |
| [Dify](docs/dify.md#english) | Self-hosted Docker or cloud LLM application platform providing a visual workflow builder, RAG document pipelines, sandboxed tool-using agents, HTTP APIs, and run observability. | AI tools | 161353 |
| [dm-haiku](docs/dm-haiku.md#english) | Transform stateful network modules into pure JAX initialization and inference functions. | AI tools | 3316 |
| [dm_control](docs/dm-control.md#english) | Load physics control environments and observe states and rewards after actions. | AI tools | 4770 |
| [DNS-Challenge](docs/dns-challenge.md#english) | Synthesize paired clean and noisy speech for noise suppression training and evaluation. | AI tools | 1494 |
| [dopamine](docs/dopamine.md#english) | Prototype reinforcement learning experiments and compare agents with baselines. | AI tools | 10946 |
| [DSH Desktop](docs/dsh-desktop.md#english) | A DeepSeek Harness desktop workspace for models, Office templates, skills and plugins, supporting document, spreadsheet and presentation workflows. | AI tools | 19341 |
| [dsh-superagent Prototype](docs/dsh-superagent-prototype.md#english) | DeepSeek Harness single-repo proactive coding-agent research prototype and web human-triage panel monitoring GitHub (and optional Feishu) events to run isolated work items. | AI tools | 23202 |
| [DSPy](docs/dspy.md#english) | Declarative Python LLM programming framework (`dspy`) defining tasks as composable modules/signatures and automatically optimizing prompts or model weights against evaluation metrics. | AI tools | 39107 |
| [elephant-goldfish-model](docs/elephant-goldfish-model.md#english) | Separate specification drafting from independent review and iterate on design documents. | AI tools | 28710 |
| [ERNIE](docs/ernie.md#english) | Generate responses offline with ERNIE 4.5 in FastDeploy and tune temperature and top-p sampling. | AI tools | 7740 |
| [evalscope](docs/evalscope.md#english) | Benchmark model answers on datasets, compare task scores and measure inference service performance. | AI tools | 3883 |
| [EwokOS](docs/ewokos.md#english) | Microkernel OS for edge AI with a CUDA-compatible KUDA compute layer, kudacc compiler, and on-device quantized LLM inference via an OpenAI-compatible HTTP subset. | AI tools | 4505 |
| [fast-agent](docs/fast-agent.md#english) | Python CLI and declarative workflow framework for running multi-provider terminal agents with MCP tool connections, skills, shell execution, and playback-model testing. | AI tools | 3972 |
| [FastGen](docs/fastgen.md#english) | Distill diffusion models and evaluate image quality with fewer sampling steps. | AI tools | 1180 |
| [FLAML](docs/flaml.md#english) | Search learners and hyperparameters under a time budget and fit predictive models. | AI tools | 4446 |
| [flax](docs/flax.md#english) | Compose trainable layers with Flax NNX and manage network state in JAX. | AI tools | 7395 |
| [Freehand](docs/freehand.md#english) | Minimal agent harness with CLI, web, desktop, and ACP interfaces built on a ~200-word prompt, a single bash tool, token/cost metering, and self-edited transcript.json. | AI tools | 11675 |
| [FreeLLM API](docs/freellmapi.md#english) | Local Node.js and Docker LLM gateway that pools personal model-provider accounts behind OpenAI-compatible HTTP endpoints with routing, failover, and quota tracking. | AI tools | 53227 |
| [FreeToken](docs/freetoken.md#english) | Local Mixture-of-Experts LLM inference engine with CLI, desktop app, and OpenAI/Anthropic-compatible APIs that tiers experts across NVIDIA GPU, CPU, and system memory. | AI tools | 17244 |
| [fully-homomorphic-encryption](docs/fully-homomorphic-encryption.md#english) | Study handwritten digit classification on encrypted inputs with a precompiled model. | AI tools | 3794 |
| [fuzzbench](docs/fuzzbench.md#english) | Read published FuzzBench reports and check statistical comparisons using the raw CSV data. | AI tools | 1218 |
| [Gemini CLI](docs/gemini-cli.md#english) | Terminal AI coding agent (@google/gemini-cli) for enterprise Gemini Code Assist, supporting interactive or scripted runs, file editing, GEMINI.md rules, and MCP tools. | AI tools | 108884 |
| [gemini-api-cli](docs/gemini-api-cli.md#english) | Submit Gemini prompts from the terminal and retrieve text or image outputs. | AI tools | 6024 |
| [gemma](docs/gemma.md#english) | Load Gemma models in Python and sample replies from conversation context. | AI tools | 5981 |
| [gemma.cpp](docs/gemma-cpp.md#english) | Load Gemma weights in C++ and generate text locally. | AI tools | 7123 |
| [genai-processors](docs/genai-processors.md#english) | Compose asynchronous multimodal processors and stream model inputs and responses. | AI tools | 2146 |
| [GenerativeAIExamples](docs/generativeaiexamples.md#english) | Build a local document QA pipeline and inspect retrieval-grounded answers in a browser. | AI tools | 4262 |
| [Genesis World](docs/genesis.md#english) | Python physics and embodied-AI simulator combining rigid-body, cloth, and fluid solvers with batched robot environments and simulated depth, lidar, and tactile sensors. | AI tools | 30578 |
| [Geo Sleuth](docs/geo-sleuth.md#english) | Python-backed agent geolocation workflow analyzing terrain, skylines, roads, reverse-image search, and map boundaries to output candidate locations and evidence. | AI tools | 7109 |
| [gluonts](docs/gluonts.md#english) | Train time-series models such as DeepAR and predict distributions over future values. | AI tools | 5279 |
| [Google Skills](docs/google-skills.md#english) | Install Google product skills and guide coding agents through service integration. | AI tools | 27985 |
| [GR00T-WholeBodyControl](docs/gr00t-wholebodycontrol.md#english) | Load humanoid whole-body policies to study pose tracking and movement responses in simulation. | AI tools | 4047 |
| [Graphiti](docs/graphiti.md#english) | Python framework for temporal agent knowledge graphs on Neo4j, FalkorDB, or Neptune, preserving fact validity periods, provenance, and hybrid semantic/graph retrieval. | AI tools | 32877 |
| [Graphormer](docs/graphormer.md#english) | Encode molecular graphs with transformers and train property predictors. | AI tools | 2493 |
| [GraphRAG](docs/graphrag.md#english) | Index entities and relationships from documents and answer corpus-wide questions using community summaries. | AI tools | 37578 |
| [Guardrails](docs/guardrails.md#english) | Validate tool arguments before execution and block refund requests above a configured limit. | AI tools | 7899 |
| [Gym](docs/gym.md#english) | Run agents in task environments, retain trajectories and score individual attempts with verifiers. | AI tools | 1466 |
| [Harness²](docs/harness2.md#english) | Harness² is a Python framework for recursive agent harness refinement. Its CLI compares execution traces on the same task to refine prompts, tool guidance and scripts while keeping model weights fixed. | AI tools | 34014 |
| [Haystack](docs/haystack.md#english) | Python framework (haystack-ai) for building modular RAG pipelines and tool-calling agents with branching/looping graphs, async streaming, and evaluation components. | AI tools | 27027 |
| [Heretic](docs/heretic.md#english) | Heretic edits language model weights without retraining to study response length, sycophancy and refusals. The upstream repository is archived and read-only. | AI tools | 50399 |
| [Hermes Agent](docs/hermes-agent.md#english) | Self-improving CLI and multi-channel IM agent (hermes) with autonomous skill synthesis, FTS5 memory, cron scheduling, local/Docker/cloud sandboxes, and trace generation. | AI tools | 270331 |
| [Hindsight](docs/hindsight.md#english) | Hindsight stores facts and experiences across agent sessions, retrieves them by meaning, keyword, relationship and time, and can synthesize answers from those memories. | AI tools | 77126 |
| [hpc-ops](docs/hpc-ops.md#english) | Run grouped FP8 matrix multiplication with per-group scaling for mixture-of-experts inference. | AI tools | 1212 |
| [hummingbird](docs/hummingbird.md#english) | Convert classical estimators to tensor graphs and run inference through PyTorch. | AI tools | 3557 |
| [hve-core](docs/hve-core.md#english) | Combine engineering agents and skills to turn requirements into plans and edits. | AI tools | 1720 |
| [Hy-Memory](docs/hy-memory.md#english) | Extract persistent preferences from chat and retrieve memories relevant to a question by user ID. | AI tools | 1937 |
| [Hy-MT2](docs/hy-mt2.md#english) | Translate text into a requested target language using local generation or a hosted inference process. | AI tools | 1875 |
| [hyperflare-inference](docs/hyperflare-inference.md#english) | Check device memory budgets and serve a prepared model core through a local inference endpoint. | AI tools | 1132 |
| [Isaac Lab](docs/isaac-lab.md#english) | GPU-accelerated Python robot-learning framework on Isaac Sim and Newton physics for RL and imitation policy training with simulated cameras, IMUs, and contact sensors. | AI tools | 8996 |
| [jaxopt](docs/jaxopt.md#english) | Batch optimization problems in JAX and differentiate through solvers. | AI tools | 1076 |
| [Jev Chat Jarvis](docs/jev-chat-jarvis.md#english) | Android floating chat-assistant app reading conversation screens via Accessibility and local OCR to analyze context with a configured LLM and draft selectable replies. | AI tools | 8409 |
| [KBLaM](docs/kblam.md#english) | Train knowledge encoders and supply external facts as vectors to language models. | AI tools | 1454 |
| [kda](docs/kda.md#english) | Have coding agents optimize GPU kernels and use an independent judge to verify correctness and speedup. | AI tools | 1991 |
| [Kronos](docs/kronos.md#english) | Financial candlestick foundation model and Python KronosPredictor SDK for probabilistic single- or batch-asset OHLCV forecasting with Qlib fine-tuning and backtesting. | AI tools | 49135 |
| [kvpress](docs/kvpress.md#english) | Compress attention caches during prefill and compare long-context answers across retention ratios. | AI tools | 1290 |
| [labs-molt](docs/labs-molt.md#english) | Collect agent rollouts and combine reward feedback with distributed policy updates. | AI tools | 1453 |
| [labs-OO-Agents](docs/labs-oo-agents.md#english) | Keep agent state on Python objects and invoke a model through methods that analyze user feedback. | AI tools | 2486 |
| [LangBot](docs/langbot.md#english) | Agentic IM bot platform with Web UI, lbctl CLI, Docker, and /mcp endpoint connecting LLMs, RAG, and workflows to Slack, Discord, Telegram, WeChat, Feishu, and QQ. | AI tools | 20764 |
| [LangChain](docs/langchain.md#english) | Python framework unifying LLM providers, tool calling, embeddings, retrievers, and third-party service integrations to compose RAG pipelines and stateful LangGraph agents. | AI tools | 149768 |
| [Langflow](docs/langflow.md#english) | Visual drag-and-drop Python builder (web, desktop, and Docker) for composing and testing RAG and agent workflows and publishing them as HTTP APIs or MCP tool servers. | AI tools | 156718 |
| [LangGraph](docs/langgraph.md#english) | Python graph orchestration framework for stateful multi-step AI agents with explicit state transitions, durable checkpointing, execution recovery, and human-in-the-loop. | AI tools | 45067 |
| [Last30Days Skill](docs/last30days-skill.md#english) | Multi-host agent skill (/last30days) searching Reddit, X, YouTube, HN, Polymarket, GitHub, and arXiv in parallel by real engagement to synthesize cited research briefs. | AI tools | 69671 |
| [Laya](docs/laya.md#english) | Non-autoregressive Python decision engine (with HTTP server and MCP extras) for text classification, choice selection, scoring, and routing with confidence outputs. | AI tools | 35592 |
| [Laya-MLX](docs/laya-mlx.md#english) | Native Apple Silicon MLX Python library and CLI for single-pass constrained classification, choice selection, boolean decisions, routing, and calibrated scoring. | AI tools | 7107 |
| [LeRobot](docs/lerobot.md#english) | Hugging Face PyTorch robotics toolkit and CLI (lerobot-train, lerobot-eval) aligning video and Parquet state/action data in LeRobotDataset to train and test policies. | AI tools | 29776 |
| [LibreChat](docs/librechat.md#english) | Self-hosted Docker chat and agent workspace connecting multiple LLM providers with file-attachment RAG, code execution tools, RBAC permissions, and execution traces. | AI tools | 47227 |
| [LightRAG](docs/lightrag.md#english) | Graph-enhanced Python RAG framework, Web UI, and REST API combining entity-relationship knowledge graphs with vector retrieval, incremental updates, and reranking. | AI tools | 40741 |
| [Linger](docs/linger.md#english) | Local-first personal agent app and Docker server featuring PolyStrata MoE offloading, nightly Wiki memory, desktop and Chrome automation, and multi-agent team workflows. | AI tools | 5377 |
| [llama.cpp](docs/llama-cpp.md#english) | ggml-based C/C++ LLM and multimodal inference engine offering llama cli, an OpenAI-compatible llama serve HTTP API, and quantized execution across CPU and GPU backends. | AI tools | 135378 |
| [LlamaFactory](docs/llamafactory.md#english) | Unified LLM fine-tuning CLI, Docker suite, and LlamaBoard WebUI supporting SFT, reward modeling, and preference alignment across full, freeze, LoRA, and QLoRA training. | AI tools | 76084 |
| [LlamaIndex Framework](docs/llama-index.md#english) | Python data framework for RAG and context-augmented agents providing data connectors, vector and structured indexes, retrievers, query engines, and pluggable rerankers. | AI tools | 52926 |
| [llm.asm](docs/llm-asm.md#english) | Pure x86-64 NASM assembly LLM runtime and Mini-GPT trainer (asm-llm CLI and bootable bare-metal OS) running Qwen3-0.6B with zero libc or Python dependencies. | AI tools | 5732 |
| [llmfit](docs/llmfit.md#english) | Detects CPU, RAM, and GPU memory to estimate local LLM and quantization fit across Ollama, llama.cpp, and MLX via TUI, web, CLI, API, and benchmark interfaces. | AI tools | 39014 |
| [LLMLingua](docs/llmlingua.md#english) | Compress prompts and context to reduce the token count sent to a model. | AI tools | 7182 |
| [LMDeploy](docs/lmdeploy.md#english) | Python LLM/VLM inference and serving toolkit featuring TurboMind and PyTorch engines, weight/KV-cache quantization, continuous batching, and multi-GPU deployment. | AI tools | 8149 |
| [LobeHub](docs/lobehub.md#english) | Self-hostable web and Docker AI workspace supporting multi-provider model chat, custom agent roles, multi-agent collaboration, and MCP/Skills integrations. | AI tools | 85696 |
| [Locally Uncensored](docs/locally-uncensored.md#english) | Local-first desktop AI studio uniting Ollama/local chat, document Q&A, ComfyUI image/video generation, a repo-aware coding agent, and permission-gated MCP tool workflows. | AI tools | 6487 |
| [Magnitude](docs/magnitude.md#english) | Local GGUF inference engine (desktop app, CLI, Docker, and OpenAI-compatible API) that tiers sparse MoE experts across GPU, RAM, and NVMe SSD for local coding agents. | AI tools | 13364 |
| [Magpie](docs/magpie.md#english) | Local LLM gateway (CLI, TUI, Web UI, and desktop app) translating OpenAI/Anthropic/Gemini APIs with subscription reuse, multi-account failover, and privacy masking. | AI tools | 36740 |
| [mattergen](docs/mattergen.md#english) | Generate inorganic crystal structures conditioned on target properties for computational screening. | AI tools | 1881 |
| [mctx](docs/mctx.md#english) | Batch Monte Carlo tree searches in JAX and select actions from policy and value estimates. | AI tools | 2701 |
| [MedicalNet](docs/medicalnet.md#english) | Transfer pretrained 3D ResNet features to volumetric segmentation tasks and save trained checkpoints. | AI tools | 2294 |
| [Megatron-LM](docs/megatron-lm.md#english) | Partition Transformer pretraining with tensor and pipeline parallelism to produce distributed checkpoints. | AI tools | 18931 |
| [Mem0](docs/mem0.md#english) | Python/JavaScript SDK and self-hostable memory service that extracts, stores, and retrieves user, session, and agent-level memories across multi-turn LLM workflows. | AI tools | 69107 |
| [MemoraX Code](docs/memorax-code.md#english) | CLI and skill plugin providing cross-session, cross-agent engineering memory (repo maps, procedures, preferences, and past fixes) across 11 AI coding harnesses. | AI tools | 2306 |
| [micrograd](docs/micrograd.md#english) | Compact educational Python scalar reverse-mode autodiff engine (Value and backward()) with a minimal MLP neural-network module and Graphviz computation-graph demos. | AI tools | 18968 |
| [Microsoft 365 Agents SDK](docs/microsoft-agents.md#english) | Integrate agents with messaging channels and handle conversation events. | AI tools | 1135 |
| [Microsoft Copilot SDK](docs/copilot-sdk.md#english) | Embed Copilot sessions and delegate planning, tool calls and file edits. | AI tools | 10809 |
| [Microsoft Skills](docs/microsoft-skills.md#english) | Install Microsoft SDK skills and guide agents in generating integration code. | AI tools | 3395 |
| [microsoft-ui-reactor](docs/microsoft-ui-reactor.md#english) | Guide coding agents through native C# interface generation and inspect Reactor build diagnostics. | AI tools | 1035 |
| [MInference](docs/minference.md#english) | Apply sparse attention to long contexts and reduce model prefill computation. | AI tools | 1233 |
| [MiniCPM](docs/minicpm.md#english) | Open-source sparse MoE LLM series (MiniCPM5-15B-A2.5B in GGUF, MLX, GPTQ, and LiteRT-LM) with deployment skills for local on-device coding and work agents. | AI tools | 12127 |
| [MiniMax Code](docs/minimax-code.md#english) | Open-source agentic coding runtime (mcode TUI, headless CLI, TS/Python SDKs, and ACP server) featuring WASM programmatic tool calling and multi-workline coordination. | AI tools | 3376 |
| [MiniMind](docs/minimind.md#english) | Native PyTorch end-to-end small-LLM codebase covering data pipelines, pretraining, SFT, LoRA, preference alignment, tool calling, and OpenAI-compatible serving. | AI tools | 65498 |
| [MiroFish](docs/mirofish.md#english) | Node.js, Python, and Docker multi-agent social simulation platform extracting personas from seed documents, running memory-backed scenarios, and generating reports. | AI tools | 85784 |
| [MLX LM](docs/mlx-lm.md#english) | Python CLI and SDK for running, quantizing, and LoRA/full fine-tuning Hugging Face language models locally on Apple Silicon unified memory with MLX. | AI tools | 7671 |
| [MMdnn](docs/mmdnn.md#english) | Convert model graphs and weights between deep learning frameworks for inference migration. | AI tools | 5798 |
| [MNN](docs/mnn.md#english) | Load MNN models on mobile devices, create backend-specific sessions and read inference tensors. | AI tools | 16882 |
| [Model-Optimizer](docs/model-optimizer.md#english) | Quantize and calibrate pretrained models and export low-precision checkpoints for deployment. | AI tools | 5892 |
| [morph-net](docs/morph-net.md#english) | Regularize networks against compute budgets and adjust layer widths. | AI tools | 1043 |
| [ms-agent](docs/ms-agent.md#english) | Embed agent tasks in Python scripts and monitor execution from a terminal or browser workspace. | AI tools | 4453 |
| [ms-swift](docs/ms-swift.md#english) | Fine-tune, serve and evaluate language and multimodal models with a shared CLI for checkpoint inspection. | AI tools | 16394 |
| [MuJoCo](docs/mujoco.md#english) | General-purpose C and Python physics engine (mujoco.mj_step) and interactive viewer simulating articulated multi-joint dynamics and contact for robotics, control, and RL. | AI tools | 19383 |
| [MuJoCo Playground](docs/mujoco-playground.md#english) | Run robot policies in simulation and observe actions and state changes. | AI tools | 2459 |
| [mujoco_menagerie](docs/mujoco-menagerie.md#english) | Load reusable robot scenes in MuJoCo and inspect joints and motion. | AI tools | 4751 |
| [mujoco_mpc](docs/mujoco-mpc.md#english) | Optimize action sequences in physics simulation for real-time predictive control. | AI tools | 1802 |
| [mujoco_warp](docs/mujoco-warp.md#english) | Parallelize robot simulation on GPUs and inspect benchmark scenes and throughput. | AI tools | 1773 |
| [nacos](docs/nacos.md#english) | List, download and merge shared agent skills through a team registry. | AI tools | 33622 |
| [nccl](docs/nccl.md#english) | Provide collective GPU communication primitives and benchmark reduction throughput for distributed training. | AI tools | 5333 |
| [nccl-tests](docs/nccl-tests.md#english) | Measure collective bandwidth and latency and check reduction correctness on distributed training nodes. | AI tools | 1728 |
| [ncnn](docs/ncnn.md#english) | Convert PyTorch networks to ncnn and run inference on mobile CPUs or Vulkan GPUs. | AI tools | 24342 |
| [Nemotron](docs/nemotron.md#english) | Plan dependent steps for model customization, validate artifact connections and emit YAML configurations. | AI tools | 2900 |
| [Noodle](docs/noodle.md#english) | Schedule coding agents from a backlog, run tasks in separate Git worktrees and review queues and commits in a local dashboard. | AI tools | 3185 |
| [Not Sandboxed (Prompt Injection Firewall)](docs/cybersecurity-projects.md#english) | Python library, CLI, and experimental OpenAI-compatible proxy (`prompt-injection-firewall`) for untrusted-data provenance fencing, tool policies, and secret/URL egress checks. | AI tools | 9554 |
| [NVFlare](docs/nvflare.md#english) | Simulate local training across multiple clients and aggregate updates in a federated learning job. | AI tools | 1048 |
| [NVIDIA Isaac GR00T](docs/isaac-gr00t.md#english) | NVIDIA's open Vision-Language-Action (VLA) foundation model stack (GR00T N1.7) for humanoid and bimanual robots, pairing a VLM backbone with a diffusion transformer action head for zero-shot inference, LeRobot-format fine-tuning, evaluation, and TensorRT/Jetson Thor deployment. | AI tools | 8549 |
| [NVIDIA PhysicsNeMo](docs/nvidia-physicsnemo.md#english) | NVIDIA's PyTorch physics-AI and scientific-ML library offering neural operators (FNO, MeshGraphNet, GraphCast), ShardTensor multi-GPU parallelism, and recipes. | AI tools | 3857 |
| [Obsidian Skills](docs/obsidian-skills.md#english) | Official Agent Skills suite teaching AI coding agents to author Obsidian Flavored Markdown, Bases (.base) views, JSON Canvas (.canvas) diagrams, and CLI vault workflows. | AI tools | 56363 |
| [Octo](docs/octo.md#english) | JAX transformer-diffusion generalist robot policy library (Octo-Base/Small) pre-trained on 800k trajectories for language/goal-image robot control, fine-tuning, and Open X-Embodiment data loading. | AI tools | 1884 |
| [Octop](docs/octop.md#english) | Self-hosted multi-user, multi-agent assistant platform providing expert personas, Web/CLI/IM messaging access, scheduled tasks, knowledge graphs, and MCP/ACP interfaces. | AI tools | 12113 |
| [Ollama](docs/ollama.md#english) | Cross-platform local LLM runtime providing the ollama CLI, local REST API, desktop app, and Docker image to pull, manage, and serve open-weight models for agents. | AI tools | 187285 |
| [oMLX](docs/omlx.md#english) | Local LLM inference server and macOS 15+ menu-bar app for Apple Silicon featuring continuous batching, tiered RAM/SSD KV caching, and on-demand model endpoints. | AI tools | 23663 |
| [Open Interpreter](docs/open-interpreter.md#english) | Cross-platform Rust terminal coding agent featuring multi-provider LLM connections, multi-edit file tools, MCP/ACP protocol support, agent skills, and OS sandboxing. | AI tools | 68895 |
| [Open WebUI](docs/open-webui.md#english) | Self-hosted AI web workspace (open-webui serve and Docker) connecting local Ollama runtimes and OpenAI-compatible APIs for multi-model chat, RAG, and tool extensions. | AI tools | 158918 |
| [open_spiel](docs/open-spiel.md#english) | Run multi-agent policies in game environments and compare player rewards. | AI tools | 5696 |
| [open_x_embodiment](docs/open-x-embodiment.md#english) | Load robot demonstrations and compare RT-1-X action predictions with recorded trajectories. | AI tools | 2142 |
| [OpenAI Agents SDK](docs/openai-agents-python.md#english) | OpenAI's Python SDK for building multi-agent workflows with function tools, guardrails, inter-agent handoffs, session history, execution tracing, and realtime voice. | AI tools | 30735 |
| [OpenBot Application Template](docs/copilotkit-openbot.md#english) | MIT-licensed Bun/Docker web application template for AI coworker workspaces connecting models, AG-UI agents, MCP tools, routines, and approvals (requires CopilotKit Intelligence). | AI tools | 12624 |
| [openclaw-weixin](docs/openclaw-weixin.md#english) | Connect Weixin to the OpenClaw gateway so agents can exchange text and media in a chat session. | AI tools | 1141 |
| [OpenCode](docs/opencode.md#english) | Open-source terminal CLI/TUI and desktop AI coding agent with switchable read-only plan and active build modes, permission-gated shell commands, and search subagents. | AI tools | 227359 |
| [OpenDots](docs/opendots.md#english) | Node.js starter template for persistent AI coworkers offering web, mobile, and messaging interfaces with isolated per-agent computer workspaces on CopilotKit. | AI tools | 6624 |
| [OpenFuse](docs/openfuse.md#english) | Personal AI agent starter (Web, React Native mobile, and backend worker) bundling a persistent browser, terminal, Linux workspace, live takeover, and mail/calendar. | AI tools | 6496 |
| [OpenHands](docs/openhands.md#english) | Self-hostable autonomous software-engineering agent platform (Web UI, CLI, and container runtime) supporting repo editing, shell/tool execution, and diff review. | AI tools | 93582 |
| [OpenJudge](docs/openjudge.md#english) | Evaluate answers asynchronously with rules or model-based graders and collect scores and explanations. | AI tools | 1179 |
| [OpenMAIC](docs/openmaic.md#english) | Self-hostable multi-agent interactive classroom web platform (Node.js/Docker) turning topics or OCR-parsed documents into slides, quizzes, whiteboards, and AI lessons. | AI tools | 43722 |
| [OpenMausBot](docs/openmausbot.md#english) | Desktop multi-agent chat coordinator (macOS, Windows, Ubuntu) organizing coding agents into contacts and group chats with approval cards, schedules, and MCP control. | AI tools | 23982 |
| [openpi](docs/openpi.md#english) | Physical Intelligence's open-source Vision-Language-Action (VLA) robotics model library (pi0, pi0-FAST, and pi0.5) supporting JAX/PyTorch policy inference, openpi-client communication, and LoRA or full fine-tuning on DROID and LeRobot datasets. | AI tools | 15123 |
| [OpenRLHF](docs/openrlhf.md#english) | Distributed LLM post-training Python framework on Ray, vLLM, and DeepSpeed supporting SFT, reward modeling, PPO, GRPO, custom rewards, and multi-turn agent RL. | AI tools | 10162 |
| [OpenViking](docs/openviking.md#english) | Self-hostable virtual-filesystem context engine (SDK, HTTP API, CLI, and Studio) organizing agent memory, knowledge, and skills with subtree search and snapshots. | AI tools | 42305 |
| [OpenVLA](docs/openvla.md#english) | Open-source Vision-Language-Action (VLA) robotic manipulation model and PyTorch FSDP codebase supporting Hugging Face transformers inference (openvla-7b), LoRA/full fine-tuning, and RLDS/Open X-Embodiment training. | AI tools | 7455 |
| [OpenVLA-OFT](docs/openvla-oft.md#english) | Optimized Fine-Tuning (OFT) framework for OpenVLA Vision-Language-Action robot policies with parallel continuous action chunking, multi-camera plus proprioceptive inputs, LoRA fine-tuning, and LIBERO/ALOHA evaluation. | AI tools | 1459 |
| [OpenWorker](docs/openworker.md#english) | Local-first desktop AI coworker app and TypeScript/Rust Harness SDK combining Ollama/cloud models, MCP connectors, approval governance, and command sandboxing. | AI tools | 22258 |
| [optax](docs/optax.md#english) | Compose gradient transformations and update parameters in JAX training loops. | AI tools | 2390 |
| [Paddle](docs/paddle.md#english) | Convert arrays into tensors and train deep networks with PaddlePaddle automatic differentiation. | AI tools | 24169 |
| [PaddleFormers](docs/paddleformers.md#english) | Load pretrained weights with matching tokenizer and causal language model interfaces to generate continuations. | AI tools | 12957 |
| [Paperclip](docs/paperclip.md#english) | Self-hostable Node.js/PostgreSQL control plane coordinating AI agent teams via org charts, goals, task hierarchies, permission boundaries, runners, and budget tracking. | AI tools | 114265 |
| [PARL](docs/parl.md#english) | Distribute reinforcement learning actors across workers so a local learner can collect experience in parallel. | AI tools | 3456 |
| [PEFT](docs/peft.md#english) | Hugging Face Python SDK for parameter-efficient fine-tuning (LoRA, HRA, prompt tuning, and quantized adapters) across Transformers, Diffusers, and Accelerate models. | AI tools | 21899 |
| [Personal-AI-Router](docs/personal-ai-router.md#english) | Discover local inference nodes and route individual requests by available models and current load. | AI tools | 1870 |
| [Pi](docs/pi.md#english) | A minimal, extensible AI agent harness and coding-agent CLI (pi) with a unified multi-provider LLM API, tool-calling runtime, TUI, and TypeScript SDK. | AI tools | 129474 |
| [PilotDeck](docs/pilotdeck.md#english) | Cross-platform multi-workspace AI agent workbench (desktop, Web UI, CLI, IM, and MCP) with per-project file/memory isolation, editable memory, skills, and tasks. | AI tools | 4998 |
| [pipcook](docs/pipcook.md#english) | Train a MobileNet image classifier from a JSON pipeline and predict from the exported directory. | AI tools | 2591 |
| [poml](docs/poml.md#english) | Structure prompts in markup and render context and examples for a model. | AI tools | 4967 |
| [power-platform-skills](docs/power-platform-skills.md#english) | Load Power Platform plugins and generate Dataverse application and data access code. | AI tools | 1272 |
| [Prime Agent](docs/prime-agent.md#english) | CLI and daemon-backed agent harness executing long-running coding and research tasks with a persistent Python environment, subagents, session memory, and status controls. | AI tools | 22746 |
| [promptflow](docs/promptflow.md#english) | Chain prompts and Python tools and evaluate chat flows. | AI tools | 11305 |
| [prompty](docs/prompty.md#english) | Manage templates and model settings in prompt files and test rendered requests. | AI tools | 1293 |
| [ProtoMotions](docs/protomotions.md#english) | Replay humanoid motion data and compare pose trajectories across parallel simulation environments. | AI tools | 2544 |
| [Pydantic AI](docs/pydantic-ai.md#english) | Python agent framework providing type-validated tool calls and structured outputs, subagents, durable execution, multi-provider model adapters, and Pydantic Evals. | AI tools | 21255 |
| [PyRIT](docs/pyrit.md#english) | Review authorized generative AI safety evaluations in a browser and compare model results. | AI tools | 5489 |
| [Qwen Code](docs/qwen-code.md#english) | AI coding agent across the qwen CLI, editors, and desktop with multi-provider LLM endpoints, subagents, Skills, MCP tools, and headless execution. | AI tools | 30668 |
| [Qwen-MM-Plugins](docs/qwen-mm-plugins.md#english) | Extend an agent with multimodal skills to convert tutorial videos into illustrated PDF notes. | AI tools | 3261 |
| [QwenPaw](docs/qwenpaw.md#english) | Host a personal assistant locally and connect models and messaging channels for ongoing tasks. | AI tools | 38829 |
| [RAGFlow](docs/ragflow.md#english) | Self-hosted Docker RAG service, web UI, and API combining template-driven deep document chunking, knowledge-graph/wiki organization, reranking, and cited agentic retrieval. | AI tools | 94306 |
| [Rakazo](docs/rakazo.md#english) | Self-hostable Docker AI team workspace with multi-agent group chats, delegation, persistent memory, routines, browser use, and local or remote sandbox computers. | AI tools | 8776 |
| [RD-Agent](docs/rd-agent.md#english) | Generate quantitative research hypotheses and compare factor experiments. | AI tools | 16011 |
| [ReMe](docs/reme.md#english) | Store and organize working notes through a file service so another agent can retrieve a task handoff. | AI tools | 3977 |
| [ResearchStudio](docs/researchstudio.md#english) | Combine research skills and turn a problem statement into a paper draft. | AI tools | 4120 |
| [responsible-ai-toolbox](docs/responsible-ai-toolbox.md#english) | Compare model errors and inspect feature explanations and group disparities. | AI tools | 1874 |
| [RL](docs/rl.md#english) | Run GRPO, supervised tuning and preference optimization with configurable distributed backends for language models. | AI tools | 2226 |
| [RLax](docs/rlax.md#english) | Compose reinforcement learning updates in JAX and calculate policy and value targets. | AI tools | 1455 |
| [RoboticsDiffusionTransformer (RDT-1B)](docs/roboticsdiffusiontransformer.md#english) | PyTorch Diffusion Transformer foundation models (RDT-1B and RDT-170M) for bimanual and mobile robotic manipulation, predicting 64-step action chunks from language and multi-view RGB images. | AI tools | 1831 |
| [rrsi](docs/rrsi.md#english) | Search changes to agent harnesses and evaluate prompt and tool configurations. | AI tools | 1928 |
| [Ruflo](docs/ruflo.md#english) | Node.js CLI, web console, Claude Code plugin, and MCP server adding role-based multi-agent task orchestration and persistent vector memory to coding agents. | AI tools | 81892 |
| [RULER](docs/ruler.md#english) | Compare advertised and effective context length using synthetic retrieval and reasoning tasks of increasing size. | AI tools | 1663 |
| [sagemaker-python-sdk](docs/sagemaker-python-sdk.md#english) | Configure SageMaker training jobs in Python and prepare deployment with ModelBuilder. | AI tools | 2275 |
| [scenic](docs/scenic.md#english) | Configure vision baselines and compare image models trained with JAX. | AI tools | 3857 |
| [science-skills](docs/science-skills.md#english) | Load scientific skills into agents and organize analysis steps and code. | AI tools | 3913 |
| [Sellbird](docs/sellbird.md#english) | An open-source outreach platform inside Claude/Codex agents that finds leads, verifies emails, writes and sends cold email, and handles replies. | AI tools | 9913 |
| [semantic-kernel](docs/semantic-kernel.md#english) | Combine models and plugins in an application and dispatch function calls through the kernel. | AI tools | 28924 |
| [sentencepiece](docs/sentencepiece.md#english) | Learn subword vocabularies from raw text and encode and decode sentences. | AI tools | 12251 |
| [SGLang](docs/sglang.md#english) | High-throughput Python and Docker inference serving engine for LLMs, VLMs, and SGLang Diffusion image/video/audio generation, agent serving, and RL rollout sampling. | AI tools | 38977 |
| [skill-recorder](docs/skill-recorder.md#english) | Record on-screen actions and turn demonstrated workflows into editable skill files. | AI tools | 6066 |
| [skill-up](docs/skill-up.md#english) | Evaluate skills with YAML cases that check responses, tool calls and file changes and produce reports. | AI tools | 1605 |
| [SkillOpt](docs/skillopt.md#english) | Optimize natural-language skills on task examples and export reusable instructions. | AI tools | 20403 |
| [skills](docs/nvidia-skills.md#english) | Install NVIDIA guidance for coding agents, including a skill for writing cuOpt optimization models. | AI tools | 4669 |
| [Skills for Fabric](docs/skills-for-fabric.md#english) | Install Fabric skills and help agents work with analytics projects. | AI tools | 1461 |
| [smolagents](docs/smolagents.md#english) | Hugging Face Python agent SDK featuring CodeAgent and ToolCallingAgent to express actions as Python code, load MCP/Hub tools, and run inside Docker/E2B/Modal sandboxes. | AI tools | 30404 |
| [SoL-Pi](docs/sol-pi.md#english) | Switch models in coding assistants and add a separate agent swarm module for research tasks. | AI tools | 3776 |
| [sonnet](docs/sonnet.md#english) | Compose Sonnet neural networks and reuse TensorFlow parameters and linear layers. | AI tools | 9981 |
| [spring-ai-alibaba](docs/spring-ai-alibaba.md#english) | Compose agents into a stateful decision graph and check routing in an offline refund review. | AI tools | 11301 |
| [StarNet](docs/starnet.md#english) | macOS and Windows desktop workspace representing local multi-agent teams as a pixel-art space station to organize workspaces, models, memory, and room-based handoffs. | AI tools | 1854 |
| [StarVLA](docs/starvla.md#english) | Modular Python codebase for developing, fine-tuning, and evaluating Vision-Language-Action (VLA) robot policies across LIBERO, SIMPLE, HUMANO, and RoboCasa365 benchmarks. | AI tools | 4059 |
| [Strata](docs/strata.md#english) | Free open-source local inference tool with OpenAI- and Anthropic-compatible APIs for connecting coding tools such as Claude Code and Codex to a local model. | AI tools | 66223 |
| [Stream Agents](docs/getstream-agents.md#english) | Go-based multimodal text, voice, and video AI agent backend with multi-language server/client SDKs and CLI, featuring folder+YAML agent definitions, model routing, knowledge indexing, skills, telephony, sandboxes, guardrails, and session persistence. | AI tools | 8277 |
| [Suparagent](docs/suparagent.md#english) | Multi-agent desktop workspace connecting local CLI or API model engines and Docker-isolated computers with persistent memory, recurring routines, and approval gates. | AI tools | 7087 |
| [Supermemory](docs/supermemory.md#english) | Self-hostable memory engine exposing HTTP APIs, assistant plugins, and MCP tools to extract conversation facts, build user profiles, and retrieve cross-session history. | AI tools | 31641 |
| [SuperMimic](docs/supermimic.md#english) | Python humanoid robotics research codebase training and replaying Unitree G1 whole-body motion-tracking control policies with a differentiable world model. | AI tools | 1646 |
| [Switchyard](docs/switchyard.md#english) | Route requests among models using request content and tool feedback and return the chosen model ID. | AI tools | 3958 |
| [SynapseML](docs/synapseml.md#english) | Train distributed LightGBM models on Spark data and predict regression targets. | AI tools | 5267 |
| [synthid-text](docs/synthid-text.md#english) | Apply SynthID text watermarks and evaluate detection results. | AI tools | 1289 |
| [T-MAC](docs/t-mac.md#english) | Execute low-bit lookup-table kernels and run language model inference on CPUs or NPUs. | AI tools | 1018 |
| [tabfm](docs/tabfm.md#english) | Predict tabular labels and probabilities through in-context learning. | AI tools | 2890 |
| [teamai-cli](docs/teamai-cli.md#english) | Synchronize agent skills, rules and review settings from a shared Git repository into development sessions. | AI tools | 6117 |
| [TensorRT](docs/tensorrt.md#english) | Build GPU inference engines from ONNX networks and measure throughput and latency. | AI tools | 13562 |
| [TensorRT-LLM](docs/tensorrt-llm.md#english) | NVIDIA GPU inference optimization library and Python LLM API providing fused attention/MoE kernels, speculative decoding, and single-GPU to multi-node serving. | AI tools | 15084 |
| [text-to-text-transfer-transformer](docs/text-to-text-transfer-transformer.md#english) | Convert language tasks to text-to-text datasets and train T5 models. | AI tools | 6569 |
| [TextWorld](docs/textworld.md#english) | Generate text adventures and evaluate agents through text commands. | AI tools | 1480 |
| [TimeCraft](docs/timecraft.md#english) | Prepare cross-domain time series and synthesize sequences with diffusion models. | AI tools | 1101 |
| [TimesFM](docs/timesfm.md#english) | Google Research Python time-series forecasting SDK (PyTorch/Flax/MLX) for pretrained quantile and covariate forecasts, covering Apache-2.0 code and <=2.5 open weights. | AI tools | 35602 |
| [TinyTroupe](docs/tinytroupe.md#english) | Define simulated personalities and observe multi-turn interactions in a shared environment. | AI tools | 7802 |
| [TransformerEngine](docs/transformerengine.md#english) | Use low-precision Transformer layers and attention with managed scaling during training. | AI tools | 3645 |
| [Transformers](docs/transformers.md#english) | Hugging Face Python framework providing unified model, processor, and pipeline APIs for loading, fine-tuning, and running text, vision, audio, and multimodal models. | AI tools | 169089 |
| [Triton-distributed](docs/triton-distributed.md#english) | Develop distributed GPU kernels and benchmark matrix multiplication optimizations with LittleKernel. | AI tools | 1612 |
| [TRL](docs/trl.md#english) | Hugging Face Python library and CLI for LLM post-training, offering SFT, DPO, KTO, and vLLM-backed asynchronous GRPO trainers integrated with PEFT and Accelerate. | AI tools | 19750 |
| [tunix](docs/tunix.md#english) | Post-train language models through on-policy distillation. | AI tools | 2566 |
| [Tutel](docs/tutel.md#english) | Route tokens across GPUs and execute sparse mixture-of-experts layers. | AI tools | 1031 |
| [TypeChat](docs/typechat.md#english) | Translate natural language into JSON and validate model responses against TypeScript types. | AI tools | 8777 |
| [Ultralytics YOLO](docs/ultralytics.md#english) | PyTorch computer-vision framework, yolo CLI, and Python YOLO SDK for object detection, instance segmentation, pose estimation, tracking, custom training, and ONNX export. | AI tools | 64619 |
| [uncertainty-baselines](docs/uncertainty-baselines.md#english) | Reproduce uncertainty baselines and compare model reliability on CIFAR tasks. | AI tools | 1608 |
| [UniRL](docs/unirl.md#english) | Configure rewards and sampling for multimodal generation and update diffusion weights with reinforcement learning. | AI tools | 1081 |
| [Unsloth](docs/unsloth.md#english) | Python library and local Unsloth Studio workflow for memory-efficient running and fine-tuning of language, diffusion, speech, and embedding models. | AI tools | 79601 |
| [uzu](docs/uzu.md#english) | Embeddable Rust local inference engine with Swift, Python, and TypeScript bindings, supporting model downloads, structured output, tool calls, and OpenAI-compatible HTTP. | AI tools | 3358 |
| [V-JEPA 2](docs/vjepa2.md#english) | Meta FAIR PyTorch library and checkpoints for V-JEPA 2, 2-AC, and 2.1 self-supervised video encoders and action-conditioned world models for motion understanding, dense video features, and robot planning. | AI tools | 5117 |
| [VeOmni](docs/veomni.md#english) | Fine-tune Qwen3 on multi-turn conversations and produce checkpoints with configurable distributed training. | AI tools | 2363 |
| [verl](docs/verl.md#english) | Python reinforcement-learning post-training library pairing FSDP or Megatron-LM with vLLM or SGLang rollouts for PPO, GRPO, and multi-turn tool-calling LLM tasks. | AI tools | 24264 |
| [veScale](docs/vescale.md#english) | Represent uneven tensor partitions with RaggedShard and test distributed layouts for model training. | AI tools | 1059 |
| [vizier](docs/vizier.md#english) | Define black-box objectives and suggest hyperparameters from trial results. | AI tools | 1685 |
| [vLLM](docs/vllm.md#english) | An inference and serving framework for language and multimodal models, with request batching, distributed inference and APIs compatible with common clients. | AI tools | 97064 |
| [warp](docs/warp.md#english) | JIT-compile Python physics kernels to update particle positions and velocities in parallel. | AI tools | 8978 |
| [waza](docs/waza.md#english) | Define agent evaluations in YAML and compare skill performance across tasks. | AI tools | 1571 |
| [weathernext](docs/weathernext.md#english) | Load atmospheric fields and generate medium-range weather and cyclone forecasts. | AI tools | 7795 |
| [Weave Router](docs/weave-router.md#english) | OpenAI-, Anthropic-, and Gemini-compatible LLM router proxy and CLI (npx @weave-os/router) using HMM classification to pick cost-optimal models per agent request. | AI tools | 6339 |
| [WeKnora](docs/weknora.md#english) | Self-hostable Docker/SQLite enterprise document knowledge base and RAG service combining multi-format parsing, RRF hybrid retrieval, human-in-the-loop agents, and wikis. | AI tools | 37540 |
| [WePocketModel](docs/wepocketmodel.md#english) | Switch a compact multimodal model between generation, embedding and decision tasks. | AI tools | 1311 |
| [x-algorithm](docs/x-algorithm.md#english) | xAI's open-source X For You feed recommendation and visibility-filtering codebase, featuring Rust candidate pipelines and the JAX/Rust Phoenix two-tower retrieval and candidate-isolated transformer ranking stack with synthetic data and single-GPU nano training. | AI tools | 35052 |
| [XERJ](docs/xerj.md#english) | Local Rust search engine (Apache-2.0 source) indexing code, documents, and logs for BM25, vector, and hybrid retrieval via CLI, MCP, and an Elasticsearch-compatible API. | AI tools | 19162 |
| [XNNPACK](docs/xnnpack.md#english) | Integrate optimized neural inference operators across processor architectures. | AI tools | 2557 |

</details>

<a id="included-development"></a>

<details>
<summary><strong>Development</strong> · 391 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [100x Engineer Skill](docs/100x-engineer-skill.md#english) | Coding-agent skill and 100x verification CLI for Claude Code, Cursor, and Codex that builds formally checked, second-model-reviewed production code. | Development | 4195 |
| [2010 Rust Rewrite Mashup](docs/2010-rust-rewrite-mashup.md#english) | Experimental Rust desktop game-engine mashup loading user-owned MW2 and Skate 3 assets with voxel maps to study game reimplementation and physics. | Development | 951 |
| [AdaptiveCards](docs/adaptivecards.md#english) | Describe interactive cards in shared JSON and render them across hosts. | Development | 1977 |
| [affectUI](docs/affectui.md#english) | MIT-licensed single-file React 19 UI components for AI agents—covering tool calls, runs, traces, handoffs, and approvals with zero external CSS/Tailwind setup—installable via shadcn registry, MCP, or Agent Skill. | Development | 3056 |
| [agent-browser](docs/agent-browser.md#english) | CLI and MCP server for AI agents that converts webpage accessibility trees into referenced text snapshots and executes navigation, clicks, inputs, and screenshots. | Development | 52076 |
| [Agentic Awesome Skills](docs/agentic-awesome-skills.md#english) | An installable library of 3,913+ SKILL.md skills for AI coding agents, with AAS Core for local catalog discovery, stack validation, and installation preview. | Development | 54274 |
| [agentrc](docs/agentrc.md#english) | Analyze repositories and prepare project instructions for coding agents. | Development | 1135 |
| [AI Infra Book](docs/ai-infra-book.md#english) | An AI infrastructure textbook and calculation toolkit covering hardware, model architecture, inference and training, with web, PDF/EPUB and capacity-planning scripts. | Development | 7897 |
| [AI Website Cloner Template](docs/ai-website-cloner-template.md#english) | Next.js 16/Tailwind v4 starter template and `/clone-website` coding-agent skill for inspecting live webpages, rebuilding responsive UI components, and diffing behavior. | Development | 39159 |
| [ai-dev-gallery](docs/ai-dev-gallery.md#english) | Run local AI model samples and export standalone C# projects. | Development | 1535 |
| [AI-Engineering-Coach](docs/ai-engineering-coach.md#english) | Parse local AI coding logs and display usage patterns and feedback in a dashboard. | Development | 4483 |
| [Amagine3D](docs/amagine3d.md#english) | 3D-native hardware CAD agent and web workspace built on build123d and OCP that turns requirements, images, and dimensions into editable Python CAD and STEP/STL/3MF files. | Development | 5901 |
| [amis](docs/amis.md#english) | Render JSON descriptions of forms, tables and pages as web interfaces for generated configurations. | Development | 18890 |
| [Animate UI](docs/animate-ui.md#english) | Motion-powered animated UI primitives and components for Radix UI, Base UI, React Aria, and Vue with a one-command CLI (`npx @animate-ui/cli@latest animate all`) for shadcn/ui and an Agent Skill. | Development | 5678 |
| [anneal](docs/anneal.md#english) | Verify Rust programs against formal specifications and report proof coverage. | Development | 4926 |
| [AnyPS5](docs/anyps5.md#english) | Experimental console-to-desktop binary compatibility toolkit providing executable relinking, system-library reimplementations, shader translation, and game compatibility tables. | Development | 54377 |
| [App Store Compliance Playbook](docs/app-store-compliance.md#english) | Pre-submission Bash/Python compliance guard, coding-agent skill (`/app-store-audit`), and pre-submit hook scanning iOS/Android repos for App Store and Google Play rejection risks. | Development | 1965 |
| [ApplicationInspector](docs/applicationinspector.md#english) | Scan source features and inventory application behaviors and technologies. | Development | 4402 |
| [Archify](docs/archify.md#english) | Coding-agent skill and Node.js CLI workflow turning repositories, plans, and questions into interactive standalone HTML architecture, sequence, ERD, and architecture-delta pages. | Development | 96538 |
| [assistant-ui](docs/assistant-ui.md#english) | TypeScript/React UI component library and CLI scaffolder (`npx assistant-ui@latest`) for streaming AI chat threads, attachments, tool-result UIs, and Vercel AI SDK backends. | Development | 13288 |
| [ast-grep](docs/ast-grep.md#english) | Match code patterns against syntax trees across files with a CLI, generate edits from rewrite templates and lint source with YAML rules. | Development | 17272 |
| [Astro](docs/astro.md#english) | Build websites from Astro templates and Markdown content, with routes derived from file paths. | Development | 65063 |
| [Astryx](docs/astryx.md#english) | An open source design system for people and agents whose CLI writes guidance into AGENTS.md/CLAUDE.md for consistent agent-built UIs. | Development | 32787 |
| [async_simple](docs/async-simple.md#english) | Compose file processing as coroutines and retrieve an asynchronous character count with a synchronous wait. | Development | 2222 |
| [auto](docs/auto.md#english) | Generate Java code through annotations and register service providers. | Development | 10561 |
| [Awesome GameDev Agent Skills](docs/awesome-gamedev-agent-skills.md#english) | Apache-2.0 collection of 82 game-development Agent Skills across 12 engines (Godot, Unity, Unreal, Bevy, Phaser, three.js, Roblox, and more) with a project-aware `router` skill and Game Loop playtest workflow. | Development | 19318 |
| [AWS SDK for C++](docs/aws-sdk-cpp.md#english) | Build selected AWS C++ modules and access S3 from native programs. | Development | 2214 |
| [AWS SDK for Go v2](docs/aws-sdk-go-v2.md#english) | Create a DynamoDB client from Go configuration and list table names. | Development | 3703 |
| [AWS SDK for Java v2](docs/aws-sdk-java-v2.md#english) | Import AWS service modules with Maven and handle typed requests and responses in Java. | Development | 2637 |
| [AWS SDK for JavaScript v3](docs/aws-sdk-js-v3.md#english) | Load modular JavaScript service clients and paginate DynamoDB table listings. | Development | 3690 |
| [AWS SDK for PHP](docs/aws-sdk-php.md#english) | Configure AWS clients in PHP and query S3 buckets and objects. | Development | 6210 |
| [AWS SDK for Ruby](docs/aws-sdk-ruby.md#english) | Load service-specific Ruby gems and enumerate S3 buckets. | Development | 3652 |
| [AWS SDK for Rust](docs/aws-sdk-rust.md#english) | Integrate Smithy-generated service clients in Rust and send typed AWS requests. | Development | 3363 |
| [aws-emulator](docs/aws-emulator.md#english) | Start local AWS API endpoints and isolate state in SDK integration tests. | Development | 11180 |
| [aws-fpga](docs/aws-fpga.md#english) | Design and simulate FPGA accelerators and prepare hardware tests on EC2 F2. | Development | 1704 |
| [aws-lambda-dotnet](docs/aws-lambda-dotnet.md#english) | Package .NET functions for Lambda and handle service events. | Development | 1667 |
| [aws-lambda-go](docs/aws-lambda-go.md#english) | Register Go functions as Lambda handlers and return event responses. | Development | 3804 |
| [aws-lambda-runtime-interface-emulator](docs/aws-lambda-runtime-interface-emulator.md#english) | Emulate Lambda invocations locally and convert HTTP requests into JSON events. | Development | 1151 |
| [aws-lambda-rust-runtime](docs/aws-lambda-rust-runtime.md#english) | Scaffold Rust Lambda functions and build runtime and HTTP handlers. | Development | 3621 |
| [aws-lambda-web-adapter](docs/aws-lambda-web-adapter.md#english) | Forward Lambda invocations as local HTTP requests to existing web applications. | Development | 2759 |
| [aws-toolkit-vscode](docs/aws-toolkit-vscode.md#english) | Debug Lambda functions in VS Code and inspect event handling and logs. | Development | 2000 |
| [benchmark](docs/benchmark.md#english) | Write C++ microbenchmarks and compare execution time across implementations. | Development | 10595 |
| [BLA (Blind LLM Agents)](docs/bla.md#english) | MCP server and CLI that lets AI coding agents harden software releases against AI reverse-engineering agents. | Development | 6188 |
| [bloaty](docs/bloaty.md#english) | Break down binary sizes and attribute space usage to compilation units. | Development | 5593 |
| [Bombadil](docs/bombadil.md#english) | Exercise web or terminal interfaces, check application state against specified properties and trace the actions leading to a failure. | Development | 4538 |
| [BotFramework-WebChat](docs/botframework-webchat.md#english) | Embed bot conversations in websites and customize message and input controls. | Development | 1786 |
| [breakpad](docs/breakpad.md#english) | Collect crash dumps and resolve stack frames for diagnostics. | Development | 2908 |
| [BuildXL](docs/buildxl.md#english) | Resolve build dependencies and reuse cached outputs across scheduled jobs. | Development | 1037 |
| [CADAM](docs/cadam.md#english) | Open-source browser text-and-image-to-CAD web app powered by OpenSCAD WebAssembly and Three.js with automatic parametric sliders and STL/SCAD/DXF export. | Development | 5565 |
| [Canvas UI](docs/canvas-ui.md#english) | Apply WebGL or WebGPU liquid and glass effects to interactive web content. | Development | 6206 |
| [capslock](docs/capslock.md#english) | Inspect Go dependency capabilities and review system access by third-party code. | Development | 1203 |
| [cccl](docs/cccl.md#english) | Reduce values in parallel with block primitives and device containers and verify a custom kernel against Thrust. | Development | 2625 |
| [Chainlit](docs/chainlit.md#english) | Python framework and CLI (`chainlit run`) for building conversational AI web UIs with message callbacks, hot reload, and step-by-step tool execution views (archived upstream). | Development | 12503 |
| [chalice](docs/chalice.md#english) | Define HTTP routes with Python decorators and scaffold serverless applications. | Development | 11056 |
| [ChatUI](docs/chatui.md#english) | Manage conversation state and display user and assistant messages in React chat bubbles. | Development | 4470 |
| [clasp](docs/clasp.md#english) | Edit Apps Script projects locally and synchronize scripts through the CLI. | Development | 5957 |
| [Claude Code Best Practice](docs/shanraisshan-claude-code-best-practice.md#english) | A collection of Claude Code best practices and ready-to-use agents, commands, skills, hooks, and MCP configurations for coding agents. | Development | 73675 |
| [Claude Code Game Studios](docs/claude-code-game-studios.md#english) | A Claude Code template and skill collection for turning a game idea into a brief, browser prototype and incremental implementation. | Development | 39708 |
| [Claude Code Router](docs/claude-code-router.md#english) | Claude Code Router (CCR) provides a local model gateway for Claude Code and Codex. It routes API requests, switches to fallback models and logs latency and token usage. | Development | 38758 |
| [Claude Code Templates](docs/claude-code-templates.md#english) | Provides a component catalog and CLI installer for Claude Code skills, subagents, commands, hooks, MCP configurations and plugins. | Development | 33885 |
| [Claude Community Plugins](docs/claude-plugins-community.md#english) | Read-only Claude Code community plugin marketplace directory paired with a reusable GitHub Action CI validator checking plugin manifests, pinned SHAs, and external source drift. | Development | 4903 |
| [Claude Plugins Official](docs/claude-plugins-official.md#english) | Anthropic's official Claude Code plugin marketplace repository bundling installable skills, slash commands, lifecycle hooks, and external tool integrations. | Development | 47430 |
| [Claude Red](docs/claude-red.md#english) | Claude Code agent-skill collection providing structured testing playbooks and reference procedures across web, REST/gRPC/WebSocket API security audits, and CTF challenges. | Development | 11091 |
| [Claude-BugHunter](docs/claude-bughunter.md#english) | 83-skill bundle, slash-command engine (`/hunt`), and `cbh` CLI for Claude Code/Codex/OpenCode supporting authorized external bug-bounty hunting, CVE chains, triage, and reporting. | Development | 10641 |
| [claude-tap](docs/claude-tap.md#english) | A local proxy and trace viewer for AI coding agents that records real API traffic, context, token usage, and request diffs for debugging agent behavior. | Development | 3365 |
| [CLI-Anything](docs/cli-anything.md#english) | Agent-driven Python CLI-harness generator and CLI-Hub manager that analyzes GUI app source code or APIs to build structured CLIs with JSON output, stateful REPLs, and `SKILL.md` specs. | Development | 58741 |
| [closure-compiler](docs/closure-compiler.md#english) | Check and optimize JavaScript and emit smaller scripts. | Development | 7715 |
| [clrmd](docs/clrmd.md#english) | Read .NET runtime diagnostics and inspect managed heaps and threads. | Development | 1175 |
| [Code-Graph-RAG](docs/code-graph-rag.md#english) | Python CLI (`cgr`) and MCP server parsing multilingual repositories via Tree-sitter into a SQLite/Memgraph/Neo4j code graph for exact call queries, NL-to-Cypher, AST search, and edits. | Development | 5369 |
| [code-review-graph](docs/code-review-graph.md#english) | Python CLI, MCP server, interactive web viewer, and GitHub Action building incremental local Tree-sitter code graphs for dependency lookup, blast-radius analysis, and PR risk review. | Development | 32776 |
| [Codex CLI](docs/codex.md#english) | OpenAI's local coding agent CLI (`codex`), TUI, and IDE/desktop integration for reading and editing repositories, executing shell commands, and verifying code changes. | Development | 135635 |
| [Codex with ChatGPT](docs/codex-with-chatgpt.md#english) | Node.js read-only MCP server and `cloudflared` tunnel bridge exposing local Codex workspace file reads, code search, and execution logs to ChatGPT Web for planning and review. | Development | 7718 |
| [Context Mode](docs/context-mode.md#english) | A local plugin for coding agents that keeps tool output in a local SQLite index and feeds back only what the agent asks for, reducing context-window usage. | Development | 35935 |
| [Context7](docs/context7.md#english) | Context7 searches API documentation by library, version and development question over MCP or the ctx7 CLI, returning relevant passages and code examples to a coding agent. | Development | 67138 |
| [CopilotKit](docs/copilotkit.md#english) | React/TypeScript frontend and runtime framework (`npx copilotkit@latest`) connecting AG-UI agents to web apps with chat UI, generative UI, bidirectional state sync, and human approvals. | Development | 38763 |
| [copybara](docs/copybara.md#english) | Migrate sources across repositories and transform paths and contents. | Development | 3996 |
| [Cordis](docs/cordis.md#english) | Modular TypeScript plugin-architecture and dependency-injection framework managing context-scoped service composition, lifecycle hooks, timers, module loaders, and hot reload. | Development | 9915 |
| [coyote](docs/coyote.md#english) | Explore concurrent C# schedules systematically and report failing tests. | Development | 1623 |
| [cppwinrt](docs/cppwinrt.md#english) | Access Windows Runtime APIs through standard C++ header projections. | Development | 1881 |
| [cpu_features](docs/cpu-features.md#english) | Detect CPU features at runtime and choose compatible kernels. | Development | 2621 |
| [Craft Anything](docs/craft-anything.md#english) | Desktop workbench, Rust/WASM inspector, CLI (`craft-anything-cli`), and MCP server for clean-room or deep binary/web analysis, agent-driven rebuilding, and viewport diffing. | Development | 33239 |
| [crubit](docs/crubit.md#english) | Generate bidirectional C++ and Rust bindings and reuse function interfaces. | Development | 1179 |
| [CsWin32](docs/cswin32.md#english) | Select Win32 metadata and generate C# interop declarations during compilation. | Development | 2529 |
| [cuda-python](docs/cuda-python.md#english) | Schedule CUDA streams in Python to copy device buffers into a NumPy array in chunks. | Development | 3451 |
| [cuda-quantum](docs/cuda-quantum.md#english) | Build small quantum circuits in Python and collect bit-string counts across repeated simulation shots. | Development | 1241 |
| [cuda-rust](docs/cuda-rust.md#english) | Manage CUDA contexts, streams and buffers in Rust with ownership-aware asynchronous execution. | Development | 4505 |
| [cuda-tile](docs/cuda-tile.md#english) | Represent tiled GPU operations in MLIR and test conversions between the CUDA Tile dialect and its binary format. | Development | 1073 |
| [Cursor Plugins](docs/cursor-plugins.md#english) | Official `.cursor-plugin/plugin.json` manifest specification, plugin scaffolder, and catalog of Cursor coding-agent plugins for code review, CI workflows, and SaaS integrations. | Development | 17282 |
| [cutile-python](docs/cutile-python.md#english) | Define tiled GPU kernels in Python and execute vector operations on a CUDA stream. | Development | 2188 |
| [debug-adapter-protocol](docs/debug-adapter-protocol.md#english) | Exchange standard debugger messages and coordinate breakpoints and execution. | Development | 1803 |
| [debugpy](docs/debugpy.md#english) | Attach Python processes to a debug adapter and inspect stack frames and variables. | Development | 2496 |
| [DeepEval](docs/deepeval.md#english) | Python LLM evaluation framework and CLI for unit-testing RAG pipelines, LLM outputs, full agent trajectories, tool calls, and subagent handoffs locally or inside CI/CD. | Development | 19527 |
| [Departure Mono](docs/departure-mono.md#english) | Style retro terminals, status bars and code samples with a monospaced pixel font. | Development | 3775 |
| [DevSkim](docs/devskim.md#english) | Check secure coding rules in editors or builds and flag source locations for review. | Development | 1021 |
| [DirectXMath](docs/directxmath.md#english) | Compute spatial transformations with SIMD vector and matrix operations. | Development | 1832 |
| [DirectXShaderCompiler](docs/directxshadercompiler.md#english) | Compile HLSL shaders and emit binaries for DirectX or Vulkan. | Development | 3730 |
| [dnd-kit](docs/dnd-kit.md#english) | MIT-licensed layered web drag-and-drop and sortable UI toolkit with a framework-agnostic core, DOM package, and React/Vue/Svelte/Solid adapters featuring pointer/touch/keyboard sensors and ARIA accessibility. | Development | 18227 |
| [double-conversion](docs/double-conversion.md#english) | Convert decimal strings to binary floating-point values and format numbers. | Development | 1199 |
| [E2B](docs/e2b.md#english) | Python and JS/TS SDKs (`e2b`) and cloud/self-hosted sandbox runtime providing AI agents with isolated Linux shell execution, stateful Code Interpreter, and GUI Desktop control. | Development | 14906 |
| [EarlGrey](docs/earlgrey.md#english) | Automate iOS interactions and assert control state. | Development | 5708 |
| [ECC](docs/ecc.md#english) | Engineering workflow harness for coding agents combining skills, roles, hooks, context-budget management, session memory, and AgentShield verification checks. | Development | 304243 |
| [ego-browser for ego lite](docs/ego-lite.md#english) | Agent skill and JavaScript bridge connecting coding agents to the ego lite browser for DOM snapshots, clicks, form filling, screenshots, and isolated task Spaces. | Development | 23215 |
| [Embla Carousel](docs/embla-carousel.md#english) | Lightweight, dependency-free, framework-agnostic TypeScript carousel library offering precision swipe physics, official React/Vue/Svelte/Solid bindings, and modular autoplay, fade, accessibility, and SSR plugins. | Development | 8727 |
| [Emil Kowalski’s Skills for Designers and Engineers](docs/emilkowalski-skills.md#english) | Emil Kowalski’s UI skills help coding agents review motion in components and diffs, issue a Block or Approve verdict, diagnose dropped frames or interrupted transitions and plan fixes across an app. | Development | 69241 |
| [EngineWire (Unreal MCP)](docs/unreal-mcp.md#english) | EngineWire connects MCP clients to a running Unreal Editor through a plugin. Use natural language to inspect level actors, place lights, edit Blueprints and materials, and capture viewport screenshots. | Development | 1192 |
| [error-prone](docs/error-prone.md#english) | Detect common Java mistakes during compilation and report source diagnostics. | Development | 7299 |
| [ESP-IDF](docs/esp-idf.md#english) | Official Espressif FreeRTOS C/C++ SDK and idf.py CLI for target selection, menuconfig, and compiling firmware, bootloaders, and partition tables for ESP32 SoCs. | Development | 19871 |
| [Expo Skills](docs/expo-skills.md#english) | Agent skill pack guiding coding assistants through Expo routing, native UI, module development, simulator debugging, SDK upgrades, and EAS build and update delivery. | Development | 4177 |
| [fast](docs/fast.md#english) | Define reusable web components and render reactive controls in the browser. | Development | 9704 |
| [FastAPI-MCP](docs/fastapi-mcp.md#english) | Python library wrapping FastAPI apps via FastApiMCP(app) to expose routes as MCP tools while reusing request/response schemas, docs, and authentication dependencies. | Development | 12029 |
| [fastjson2](docs/fastjson2.md#english) | Map JSON responses to typed Java objects and serialize objects back into request payloads. | Development | 4441 |
| [FastMCP (Python)](docs/fastmcp.md#english) | Python framework for building MCP servers, clients, and interactive apps from decorated functions with automatic schema validation, transports, and authentication. | Development | 28617 |
| [FeatureManagement-Dotnet](docs/featuremanagement-dotnet.md#english) | Register feature flags in .NET and select code paths from configuration. | Development | 1187 |
| [feflow](docs/feflow.md#english) | Inspect frontend development settings and manage plugins and project tooling from the command line. | Development | 1388 |
| [Figma to Code](docs/figmatocode.md#english) | Convert Figma layers into editable HTML, React, Tailwind CSS, Flutter, SwiftUI or Jetpack Compose code. | Development | 5341 |
| [flatbuffers](docs/flatbuffers.md#english) | Generate accessors from schemas and read serialized buffers directly. | Development | 26718 |
| [Flexoki](docs/flexoki.md#english) | Apply paper and ink colors to prose, syntax highlighting and editor themes. | Development | 3982 |
| [Floating UI](docs/floating-ui.md#english) | Floating UI is a JavaScript library for tooltips, popovers and dropdowns. Its DOM API computes coordinates from an anchor and a floating element. The React package also provides interaction components. | Development | 33173 |
| [flogger](docs/flogger.md#english) | Write Java log events through a fluent API and control levels and frequency. | Development | 1477 |
| [fluentui](docs/fluentui.md#english) | Compose Fluent UI React controls and render consistent interactive views. | Development | 20497 |
| [fluentui-blazor](docs/fluentui-blazor.md#english) | Install Blazor templates and compose interactive pages with Fluent controls. | Development | 4875 |
| [fluentui-react-native](docs/fluentui-react-native.md#english) | Reuse Fluent controls across React Native mobile interfaces. | Development | 1456 |
| [FluidFramework](docs/fluidframework.md#english) | Synchronize shared application data and propagate edits across clients. | Development | 4958 |
| [Flutter](docs/flutter.md#english) | Dart UI SDK and toolchain for building, rendering, debugging, and testing native-compiled applications across Android, iOS, web, Windows, macOS, and Linux. | Development | 181237 |
| [foundry-dev-tools](docs/foundry-dev-tools.md#english) | Design hosted agents in a side panel and test deployments to Microsoft Foundry. | Development | 2061 |
| [FreeCAD](docs/freecad.md#english) | General-purpose open-source parametric 3D CAD modeler with Python scripting (Part API) for constrained sketches, mechanical parts, assemblies, and 2D technical drawings. | Development | 37122 |
| [fuzztest](docs/fuzztest.md#english) | Express properties for local C++ functions and check invariants across inputs. | Development | 1092 |
| [garak](docs/garak.md#english) | Python CLI and LLM red-teaming scanner with 190+ probes, buffs, and detectors to test prompt injection, jailbreaks, leakage, and hallucinations with JSONL reports. | Development | 12595 |
| [Garden Skills](docs/garden-skills.md#english) | Reusable agent skills, scripts, and templates for web and article layout, slide decks, code-rendered videos, image creation, and source-cited local KB retrieval. | Development | 15316 |
| [gdrcopy](docs/gdrcopy.md#english) | Access mapped GPU buffers from the CPU and benchmark bidirectional copies across block sizes. | Development | 1455 |
| [Gemini API Skills](docs/google-gemini-skills.md#english) | Agent skill library and gemini-api CLI workflows guiding coding assistants on current Gemini Python/TypeScript SDKs, embeddings RAG, and Live multimodal APIs. | Development | 6634 |
| [Gemini DemoLab](docs/gemini-demolab.md#english) | Gemini team skill pack for coding agents offering cited multi-agent deep research, frontend web app design, and 4K 2.5D parallax site generation with Playwright QA. | Development | 7458 |
| [Genex Desktop](docs/genex-desktop.md#english) | Genex is a desktop app where agents turn gameplay descriptions into playable prototypes in Unreal Engine, Unity, Godot, Roblox Studio or Three.js, play-test them and prepare web or desktop builds. | Development | 1030 |
| [Ghidra](docs/ghidra.md#english) | Cross-platform reverse-engineering suite (ghidraRun) providing multi-architecture disassembly, decompilation, GUI and headless batch modes, and Java/Python scripting. | Development | 100277 |
| [gin-config](docs/gin-config.md#english) | Separate experiment parameters from Python implementations and reuse model settings. | Development | 2161 |
| [GitHub MCP Server](docs/github-mcp-server.md#english) | GitHub's official remote HTTP and Docker MCP server exposing configurable toolsets for repository browsing, code search, issue and PR management, and CI inspection. | Development | 34544 |
| [go-cloud](docs/go-cloud.md#english) | Access cloud services through portable Go interfaces and switch storage providers. | Development | 9943 |
| [go-cmp](docs/go-cmp.md#english) | Compare nested Go values and report structural differences in tests. | Development | 4681 |
| [go-github](docs/go-github.md#english) | Call GitHub APIs from Go and retrieve repository and collaboration data. | Development | 11363 |
| [go-querystring](docs/go-querystring.md#english) | Encode Go struct fields as URL parameters for HTTP requests. | Development | 2146 |
| [go-winio](docs/go-winio.md#english) | Access named pipes and file handles from Go for Windows interprocess communication. | Development | 1094 |
| [Godogen](docs/godogen.md#english) | Agent workflow and Python asset scripts enabling Claude Code or Codex to build and runtime-verify standalone games for Godot 4, Bevy, Babylon.js, and Three.js. | Development | 7354 |
| [Godot Engine](docs/godot.md#english) | MIT-licensed cross-platform 2D and 3D game and interactive graphics engine featuring a unified scene editor, shader and rendering pipelines, modular C++ source, and multi-platform export to Linux, macOS, Windows, Android, iOS, and Web. | Development | 123187 |
| [Google Fonts](docs/google-fonts.md#english) | Find TTF files by family, weight and style and self-host the selected fonts for a website. | Development | 20999 |
| [google-java-format](docs/google-java-format.md#english) | Reformat Java sources according to Google Java style. | Development | 6250 |
| [googletest](docs/googletest.md#english) | Write C++ assertions and run test suites through CMake and CTest. | Development | 39954 |
| [gopkg](docs/gopkg.md#english) | Cache repeated lookups in Go tools, refresh values asynchronously and expire unused keys. | Development | 2053 |
| [GPUI Kit](docs/gpui-kit.md#english) | Cross-platform Rust GPUI desktop UI component crate with optional JavaScript hosting, providing tables, editors, navigation, RTL layouts, and accessibility primitives. | Development | 20833 |
| [Gradio](docs/gradio.md#english) | Python library for wrapping ML models, APIs, and functions into interactive browser demos and chat apps using Interface, Blocks, and ChatInterface components. | Development | 44073 |
| [Graphify](docs/graphify.md#english) | CLI, /graphify skill, and MCP server that builds queryable AST and multimodal knowledge graphs from code, docs, and media with path tracing and interactive HTML reports. | Development | 148039 |
| [griffel](docs/griffel.md#english) | Declare styles in components and compile JavaScript styles to CSS ahead of time. | Development | 1287 |
| [GSL](docs/gsl.md#english) | Represent contiguous memory with bounded views and simplify C++ pointer and length interfaces. | Development | 6759 |
| [gson](docs/gson.md#english) | Serialize Java objects as JSON and deserialize nested data. | Development | 24243 |
| [gstack](docs/gstack.md#english) | gstack gives Claude Code and Codex CLI skills to turn ideas into design documents, review branch diffs and prepare pull requests with test evidence. | Development | 146436 |
| [guava](docs/guava.md#english) | Reuse Java collections and caches to manage application data. | Development | 51941 |
| [guice](docs/guice.md#english) | Declare Java dependency bindings and construct object graphs through injection. | Development | 12746 |
| [Guidance](docs/guidance.md#english) | Python library for constrained LLM programming that interleaves generation with conditionals and loops while enforcing regex or context-free grammar output schemas. | Development | 21825 |
| [Hallmark](docs/hallmark.md#english) | Frontend visual-design agent skill providing curated style themes, UI build and redesign workflows, Node.js static checks, and Chrome/Puppeteer page screenshot scripts. | Development | 55872 |
| [Henge](docs/henge.md#english) | Experimental JIT-backed virtual machine app for iOS 17+ (A14/M1+) that downloads and boots macOS restore images on iPhone or iPad with graphics, input, and file sharing. | Development | 2357 |
| [highway](docs/highway.md#english) | Write portable SIMD code and dispatch to a CPU-specific implementation. | Development | 6070 |
| [How](docs/how.md#english) | Trace calls in an unfamiliar codebase with Cursor and explain the key files, data flow and implementation pitfalls. | Development | 1498 |
| [ICM Architect](docs/icm-architect.md#english) | Agent skill (SKILL.md) and Python stdlib checks that design or restructure tasks and repos into self-describing folder-and-Markdown ICM workspaces verified by walk tests. | Development | 10146 |
| [Impeccable](docs/impeccable.md#english) | Multi-host coding-agent design skill and CLI engine providing init, polish, critique, and audit commands to refine web UI visuals, interaction quality, and consistency. | Development | 111148 |
| [Instructor](docs/instructor.md#english) | Python SDK and CLI built on Pydantic for extracting typed, schema-validated structured outputs from LLM providers with automatic validation retries and partial streaming. | Development | 14118 |
| [intelligent-terminal](docs/intelligent-terminal.md#english) | Display live agent status and track multiple terminal tasks. | Development | 2403 |
| [ios-webkit-debug-proxy](docs/ios-webkit-debug-proxy.md#english) | Bridge iOS WebKit sessions to developer tools and inspect page state. | Development | 6223 |
| [islandcn](docs/islandcn.md#english) | A React component that shows upload progress, timers and playback status in one expandable Dynamic Island-style panel. | Development | 760 |
| [j2cl](docs/j2cl.md#english) | Transpile Java to JavaScript and share logic across browser and server. | Development | 1388 |
| [j2objc](docs/j2objc.md#english) | Translate Java sources to Objective-C and reuse application logic on iOS. | Development | 6035 |
| [JADX](docs/jadx.md#english) | Cross-platform CLI and GUI decompiler converting Android APK, DEX, and Java bytecode into readable Java source with resource decoding, deobfuscation, and smali debugging. | Development | 51846 |
| [jimfs](docs/jimfs.md#english) | Create in-memory file systems and isolate Java file handling tests. | Development | 2567 |
| [jsii](docs/jsii.md#english) | Generate bindings for JavaScript classes and invoke them from Python, Java or .NET. | Development | 2869 |
| [json_serializable.dart](docs/json-serializable-dart.md#english) | Generate JSON encoders and decoders for Dart types. | Development | 1622 |
| [JSXGraph](docs/jsxgraph.md#english) | Zero-dependency cross-browser JavaScript/TypeScript library (`jsxgraph`, MIT/LGPL-3.0) for interactive dynamic geometry, function plotting, charting, and multi-touch SVG/Canvas math visualizations. | Development | 1540 |
| [just](docs/just.md#english) | Define JavaScript build tasks and reuse TypeScript, Webpack and Jest workflows. | Development | 2020 |
| [kati](docs/kati.md#english) | Parse Makefile rules and translate build descriptions into Ninja files. | Development | 1030 |
| [KiCad](docs/kicad.md#english) | Cross-platform open-source EDA suite and kicad-cli tool for electronic schematic capture, ERC, PCB layout, automated JSON DRC rule checks, and Gerber fabrication export. | Development | 3380 |
| [kiota](docs/kiota.md#english) | Select operations from OpenAPI descriptions and generate typed HTTP clients. | Development | 3865 |
| [Konva.js](docs/konva.md#english) | HTML5 2D Canvas JavaScript/TypeScript scene-graph framework for design editors, whiteboards, and interactive diagrams with per-shape events, drag-and-drop transforms, animations, export controls, React/Vue/Svelte/Angular integrations, and Node canvas/skia backends. | Development | 15598 |
| [ksp](docs/ksp.md#english) | Read Kotlin symbols during compilation and generate source files with processors. | Development | 3485 |
| [language-server-protocol](docs/language-server-protocol.md#english) | Standardize editor requests and retrieve hover details at a source position. | Development | 13122 |
| [LASRecomp](docs/lasrecomp.md#english) | Static recompilation runtime translating user-supplied Switch Link's Awakening binaries into native Windows, Linux, Apple Silicon macOS, Android, and iOS executables. | Development | 2451 |
| [Lenis](docs/lenis.md#english) | Add smooth scrolling to a website and synchronize parallax effects and WebGL scenes with scroll position. | Development | 18110 |
| [Letta Code](docs/letta-code.md#english) | Terminal coding-agent harness (letta CLI) featuring Git-tracked persistent cross-session memory, hierarchical skills, subagent delegation, and scheduled/remote runs. | Development | 3862 |
| [libphonenumber](docs/libphonenumber.md#english) | Parse and validate phone numbers by region and normalize formatting. | Development | 18442 |
| [LibrePCB](docs/librepcb.md#english) | Cross-platform open-source EDA suite for electronic schematic capture, component library management, and version-control-friendly PCB layout across Windows, Linux, and macOS. | Development | 3114 |
| [Lighthouse](docs/lighthouse.md#english) | Audit web pages in Chrome for performance, accessibility, best practices and SEO and export HTML or JSON reports. | Development | 31472 |
| [Lightpanda Browser](docs/lightpanda.md#english) | Lightweight headless browser for AI agents (Linux, macOS, Docker) with JS execution and HTML/Markdown extraction over CDP, WebDriver BiDi, CLI, and MCP interfaces. | Development | 42129 |
| [Liquid Glass React](docs/liquid-glass-react.md#english) | MIT-licensed React component (`liquid-glass-react`) implementing Apple-style Liquid Glass refraction, chromatic aberration, frosted blur, and mouse-reactive elastic UI containers. | Development | 7204 |
| [LiveKit Agents](docs/agents.md#english) | LiveKit's Python framework and CLI runner (`livekit-agents`) for real-time voice, video, and telephony AI agents composing STT, LLM, TTS, tools, and handoffs. | Development | 15259 |
| [llrt](docs/llrt.md#english) | Execute serverless functions with a lightweight JavaScript runtime designed for low startup cost. | Development | 8882 |
| [LM Evaluation Harness](docs/lm-evaluation-harness.md#english) | Python CLI and extensible evaluation framework for benchmarking local (Hugging Face, vLLM) and API-hosted language models across standardized tasks, filters, and metrics. | Development | 14492 |
| [Lucide](docs/lucide.md#english) | Open-source icon toolkit of 2,000+ consistent SVG icons and tag metadata with tree-shakable packages for vanilla JS (`lucide`), React (`lucide-react`), Vue, Svelte, Solid, Preact, React Native, and Angular. | Development | 26858 |
| [MAC (Multi-Agent CAD)](docs/multi-agent-cad.md#english) | MAC turns dimensions and motion requirements in plain language into editable build123d parts and assemblies. It offers a CLI and single-part web preview, with STEP, STL and GLB exports plus URDF for assemblies. | Development | 1146 |
| [MacNativeGames](docs/macnativegames.md#english) | Build scripts, binary patches, and host/Metal translation layers for researching native ARM64 syscall and graphics-API porting of user-owned games to Apple Silicon. | Development | 7913 |
| [Magic UI](docs/magicui.md#english) | MIT-licensed animated React UI component library and registry offering copy-and-paste visual effects, an MCP server for coding agents, an installable skills/magic-ui Agent Skill, and llms.txt. | Development | 24853 |
| [Manifold](docs/manifold.md#english) | Topologically robust solid geometry library guaranteeing watertight manifold triangle meshes across boolean CSG, convex hull, and SDF operations in C++, Python (manifold3d), and JS/TS/WASM (manifold-3d). | Development | 2591 |
| [Maple Mono](docs/maple-font.md#english) | Customize a monospaced font for code, terminals and the web, including ligatures, glyphs and CJK alignment. | Development | 30538 |
| [Matter.js](docs/matter-js.md#english) | MIT-licensed JavaScript 2D rigid body physics engine (`matter-js`) for HTML5 Canvas games and interactive web simulations supporting compound/concave bodies, constraints, collision filtering, and raycasting. | Development | 18900 |
| [MatX](docs/matx.md#english) | Compose tensor expressions in C++ and benchmark batched Fourier transforms across execution backends. | Development | 1457 |
| [MCP Reference Servers](docs/servers.md#english) | Official TypeScript and Python MCP reference servers (Filesystem, Git, Fetch, Memory, Time, Everything) demonstrating stdio and Streamable HTTP tool integrations. | Development | 92065 |
| [mcpo](docs/mcpo.md#english) | Python CLI and Docker proxy exposing stdio, SSE, and Streamable HTTP MCP servers as standard OpenAPI HTTP endpoints with auto-generated interactive /docs. | Development | 4429 |
| [MengTo Skills](docs/mengto-skills.md#english) | Markdown SKILL.md library for Codex, Claude Code, and Cursor offering reusable playbooks for Three.js 3D scenes, web UI motion, game dev, and procedural film. | Development | 13236 |
| [meshoptimizer](docs/meshoptimizer.md#english) | C/C++ and JavaScript 3D triangle mesh optimization library and gltfpack CLI for mesh simplification, clustered LOD, GPU vertex/index cache tuning, quantization, and glTF compression. | Development | 9768 |
| [microsoft-ui-xaml](docs/microsoft-ui-xaml.md#english) | Compose Windows controls and declare interactive layouts in XAML. | Development | 8751 |
| [Microsoft.IO.RecyclableMemoryStream](docs/microsoft-io-recyclablememorystream.md#english) | Reuse pooled .NET memory streams and reduce allocations across repeated operations. | Development | 2154 |
| [mimalloc](docs/mimalloc.md#english) | Replace the native memory allocator and manage heap allocation and release. | Development | 13675 |
| [MiniMax Skills](docs/minimax-skills.md#english) | Agent Skills collection for frontend, full-stack, and mobile development paired with Office/PDF document workflows and MiniMax API multimodal asset generation scripts. | Development | 13846 |
| [ml_collections](docs/ml-collections.md#english) | Manage experiment settings with structured dictionaries and freeze configurations. | Development | 1036 |
| [MLX](docs/mlx.md#english) | Python and C++ ML array framework optimized for Apple Silicon unified memory (plus Linux CUDA/CPU), featuring NumPy-like ops, autodiff, and lazy graph execution. | Development | 29192 |
| [Modern Web Guidance (Source)](docs/modern-web-guidance-src.md#english) | Agent Skills and Node.js CLI (npx modern-web-guidance) embedding 262 modern Web API, CSS, and browser-compatibility patterns plus legacy scanning into coding agents. | Development | 9681 |
| [Moli](docs/moli.md#english) | Standalone Rust headless browser CLI, CDP/WebDriver server, and agent skills (moli) for JS page execution, Markdown/semantic-tree extraction, screenshots, and PDFs. | Development | 23783 |
| [Mona Sans](docs/mona-sans.md#english) | Set weight, width and optical size separately for headings and body copy with one variable font family. | Development | 4263 |
| [monaco-editor](docs/monaco-editor.md#english) | Embed a browser code editor and offer syntax highlighting and completion. | Development | 47103 |
| [Morphicons](docs/morphicons.md#english) | Animate transitions between SVG icons with spring motion or control the morph progress directly. | Development | 3351 |
| [msquic](docs/msquic.md#english) | Establish QUIC connections and carry messages over independent streams. | Development | 4823 |
| [mxc](docs/mxc.md#english) | Choose isolation policies and run generated code through containment backends. | Development | 3321 |
| [nanolize](docs/nanolize.md#english) | Lean-code skills (nano-coding and nano-code2video) and a CLI/MCP repository rewrite toolchain for AI coding agents with behavior and video-render verification. | Development | 1953 |
| [nearby](docs/nearby.md#english) | Discover nearby devices and exchange peer-to-peer data between applications. | Development | 1007 |
| [Nextpad++ for macOS](docs/nextpad-plus-plus-macos.md#english) | Native macOS Universal Binary text and code editor adapted from Notepad++, featuring multi-tab split views, syntax highlighting, cross-file regex search, and macros. | Development | 1445 |
| [NumberFlow](docs/number-flow.md#english) | MIT-licensed animated number transition component for React, Vue, Svelte, and vanilla TypeScript/JavaScript dashboards, live counters, and metric displays. | Development | 8224 |
| [nxnative](docs/nxnative.md#english) | Static-recompilation research toolchain translating user-supplied Switch game binaries into native Apple Silicon apps via Horizon syscall and shader compatibility layers. | Development | 15844 |
| [Obscura](docs/obscura.md#english) | Rust headless browser with V8 JavaScript execution exposing CLI, stdio MCP (obscura mcp), and CDP server interfaces for web extraction, form actions, and screenshots. | Development | 36016 |
| [opcode](docs/opcode.md#english) | Manage and resume Claude Code sessions in a desktop app, configure background agents with prompts and permissions, inspect run logs and export usage by project, model and date. | Development | 22496 |
| [Open Code Review](docs/open-code-review.md#english) | Cross-platform agentic code-review CLI from Alibaba inspecting Git diffs or full repositories with contextual code search, session resumption, and line-level findings. | Development | 52711 |
| [OpenAI Codex Plugins](docs/openai-plugins.md#english) | Curated OpenAI Codex plugin collection bundling skills, MCP configs, commands, and hooks for Figma design-to-code, Notion research, and iOS/macOS/Web app building. | Development | 9299 |
| [OpenAPI.NET](docs/openapi-net.md#english) | Read and write OpenAPI documents and resolve external references. | Development | 1613 |
| [OpenCompass](docs/opencompass.md#english) | Python LLM evaluation framework and CLI unifying dataset configuration, distributed local or API inference, custom evaluators, and comparative benchmark summaries. | Development | 7599 |
| [OpenGame](docs/opengame.md#english) | Open-source game-creation studio, Agent Skill, and 12-tool MCP server offering 25 remixable 2D/Three.js templates, balance simulation, and headless browser playtesting. | Development | 5413 |
| [OpenHack](docs/openhack.md#english) | Local AI security CLI (openhack scan) and web dashboard running multi-agent source vulnerability reviews and Docker-sandboxed web pentests with PoC verification. | Development | 5116 |
| [OpenIDEA](docs/openidea.md#english) | Rust-core native IDE reproducing IntelliJ IDEA workflows across 60+ languages, featuring ACP coding-agent panels, isolated Git worktrees, and an MCP symbol server. | Development | 12306 |
| [OpenSmash-Ultimate](docs/opensmash-ultimate.md#english) | Static-recompilation converter, native runtime, and desktop launcher (merging WindowSmash and ssbu-recomp) for running a user-supplied Switch title on desktop OSes. | Development | 188 |
| [OpenUI](docs/openui.md#english) | Framework-agnostic generative UI SDK, CLI, and Agent Skill streaming compact OpenUI Lang from LLMs into live React, Vue, Svelte, SwiftUI, Compose, and IM components. | Development | 21675 |
| [Orca](docs/orca.md#english) | Cross-platform desktop coding-agent workbench and mobile companion app featuring parallel Git worktrees, split terminals, inline diff annotations, and SSH workspaces. | Development | 125338 |
| [osv-scanner](docs/osv-scanner.md#english) | Check project dependencies against published advisories and list components for updates. | Development | 11911 |
| [Outlines](docs/outlines.md#english) | Python structured-generation SDK constraining local and API LLM decoding to valid Python types, classification labels, Pydantic schemas, JSON, and tool-call payloads. | Development | 16013 |
| [Oxc](docs/oxc.md#english) | Run Oxlint on JS/TS source for CLI diagnostics or Oxfmt to format files. Rust libraries also parse code, transform JSX, resolve modules and minify JavaScript. | Development | 24088 |
| [Pattern Craft](docs/pattern-craft.md#english) | Preview background patterns and gradients and copy snippets for React and Tailwind CSS. | Development | 3140 |
| [Penpot](docs/penpot.md#english) | Collaborate on responsive layouts and interactive prototypes in the browser using shared components, variants and design tokens. | Development | 63972 |
| [perfetto](docs/perfetto.md#english) | Capture system traces and query scheduling and latency bottlenecks. | Development | 7023 |
| [perfview](docs/perfview.md#english) | Analyze performance traces and identify CPU hotspots and memory allocations. | Development | 4800 |
| [Perseus](docs/perseus.md#english) | Khan Academy's MIT-licensed TypeScript/React exercise question editor, interactive widget renderer, content linter, and client-side grading monorepo (`@khanacademy/perseus`). | Development | 1609 |
| [PhotonLibOS](docs/photonlibos.md#english) | Initialize coroutines and event loops for concurrent network and file access in data tools. | Development | 1262 |
| [pict](docs/pict.md#english) | Generate pairwise test matrices from parameter constraints and reduce redundant cases. | Development | 1491 |
| [pinyin (hotoo/pinyin)](docs/hotoo-pinyin.md#english) | MIT-licensed JavaScript/TypeScript Chinese Hanzi-to-Pinyin conversion SDK (`pinyin`) and global CLI (`pinyin-cli`) supporting segmentation-aware transliteration and tone formatting. | Development | 7837 |
| [pinyin-pro](docs/pinyin-pro.md#english) | Annotate Chinese reading passages and flashcards in JavaScript or TypeScript. pinyin-pro converts Chinese text to tone-marked pinyin, syllable arrays or annotated HTML and matches pinyin queries to character positions. | Development | 4789 |
| [Pipecat](docs/pipecat.md#english) | Python real-time voice and multimodal agent framework and CLI (pipecat init) chaining streaming audio transport, STT, LLMs, and TTS across web, mobile, and telephony. | Development | 17304 |
| [Plannotator](docs/plannotator.md#english) | Local browser review CLI and UI (plannotator review / inbox) for annotating AI agent plans, Markdown docs, HTML artifacts, and Git diffs with line-level feedback. | Development | 12679 |
| [PlatformIO Core](docs/platformio-core.md#english) | Cross-platform embedded development CLI (pio) managing toolchains, library dependencies, multi-board firmware builds, unit testing, static analysis, and CI. | Development | 9747 |
| [Ponytail](docs/ponytail.md#english) | Coding-agent skill pack, status band, and local task board for Claude Code and Codex promoting code reuse, diff/repo auditing, and token-cost and test tracking. | Development | 191880 |
| [Power-Fx](docs/power-fx.md#english) | Express business logic as low-code formulas and evaluate it inside an application. | Development | 3359 |
| [pprof](docs/pprof.md#english) | Read sampled profiles and display resource hotspots by call path. | Development | 9347 |
| [PR-Agent](docs/pr-agent.md#english) | LLM pull-request review tool runnable via CLI, GitHub Actions, Docker, or webhooks to generate PR descriptions, automated code reviews, and diff Q&A. | Development | 16305 |
| [ProcDump-Linux](docs/procdump-linux.md#english) | Trigger process dumps at CPU thresholds and collect offline diagnostic samples. | Development | 3091 |
| [ProcMon-Linux](docs/procmon-linux.md#english) | Filter Linux system calls by process and record diagnostic events. | Development | 4790 |
| [Promptfoo](docs/promptfoo.md#english) | CLI and config-driven LLM evaluation toolkit for batch comparing prompts and models, running automated red-team vulnerability scans, and gating CI/CD pipelines. | Development | 27370 |
| [protobuf-gradle-plugin](docs/protobuf-gradle-plugin.md#english) | Integrate protocol compilation with Gradle and generate sources from schemas. | Development | 1834 |
| [Public APIs](docs/public-apis.md#english) | Curated Markdown reference catalog of public HTTP APIs and agent-callable MCP servers, annotated with domain categories, authentication, HTTPS, and CORS indicators. | Development | 499152 |
| [puerts](docs/puerts.md#english) | Run scripts in Unity, access engine objects and log results to check generated scene logic. | Development | 6287 |
| [pxt](docs/pxt.md#english) | Set up MakeCode and compile projects for a selected hardware target. | Development | 2318 |
| [pyright](docs/pyright.md#english) | Analyze Python statically and locate type mismatches and invalid calls. | Development | 15795 |
| [python-pinyin (pypinyin)](docs/python-pinyin.md#english) | MIT-licensed Python library and CLI (`pypinyin`) converting Chinese characters to Pinyin, Bopomofo, or Wade-Giles with phrase-based polyphonic disambiguation, tone sandhi, and custom dictionaries. | Development | 5414 |
| [PyTorch](docs/pytorch.md#english) | Python and C++ deep-learning framework providing CPU/GPU tensor computation, automatic differentiation, torch.nn neural-network modules, and custom operator extensions. | Development | 105706 |
| [qdk](docs/qdk.md#english) | Invoke Q# tooling from Python and simulate compiled quantum programs. | Development | 1065 |
| [QLExpress](docs/qlexpress.md#english) | Evaluate workflow expressions in Java using context variables and custom functions to compute rule outcomes. | Development | 5663 |
| [quiver-dart](docs/quiver-dart.md#english) | Extend Dart collections and iterators for sequence processing. | Development | 1063 |
| [Ragas](docs/ragas.md#english) | Python evaluation SDK for RAG pipelines and LLM agent workflows, combining LLM-as-a-judge and deterministic metrics with synthetic test-dataset generation. | Development | 16354 |
| [rapidjson](docs/rapidjson.md#english) | Parse JSON requests in C++ inference services, edit DOM fields and serialize the result into a string buffer. | Development | 15168 |
| [Rapier](docs/rapier.md#english) | High-performance 2D and 3D Rust physics engines (f32/f64) with SIMD/multithreaded solving, URDF and MJCF robotics loaders, and C/C++, Python, JS/TS, and Bevy bindings. | Development | 6636 |
| [Rattle](docs/rattle.md#english) | Rust-like dependently-typed language and end-to-end formal verification toolchain for LLM-generated code, with a proof assistant, x86 model and Agent Skills. | Development | 24366 |
| [re2](docs/re2.md#english) | Match full strings or substrings and extract fields with regular expressions. | Development | 9883 |
| [re2j](docs/re2j.md#english) | Run linear-time regular expression matching in Java and extract text spans. | Development | 1270 |
| [REA](docs/rea.md#english) | CLI and MCP reverse-engineering bridge connecting Ghidra/IDA/JADX and static analyzers to inspect native binaries, JavaScript, Electron, .NET, APKs, and HAR captures. | Development | 460761 |
| [React Bits](docs/react-bits.md#english) | Open-source React and Next.js UI library of 220+ animated components, text effects, and shader/particle backgrounds in JS/TS and CSS/Tailwind variants with jsrepo registry, MCP docs, and agent skills. | Development | 55481 |
| [React Doctor](docs/react-doctor.md#english) | Scan React source and changes with a CLI or agent skill to report state, effect, performance and accessibility issues. CI checks identify findings introduced by a pull request. | Development | 15382 |
| [react-intl-universal](docs/react-intl-universal.md#english) | Guide agents through message extraction, locale synchronization, placeholder checks and localized UI review. | Development | 1353 |
| [react-native-windows](docs/react-native-windows.md#english) | Map React Native components to Windows controls and build desktop applications. | Development | 17397 |
| [recaptcha](docs/recaptcha.md#english) | Validate reCAPTCHA responses on the server and inspect status and errors. | Development | 3589 |
| [Reverse API Engineer](docs/reverse-api-engineer.md#english) | CLI and coding-agent skill that captures live website HAR traffic via manual or AI browser automation and generates typed multi-language API clients and MCP servers. | Development | 10262 |
| [rnx-kit](docs/rnx-kit.md#english) | Check React Native dependency versions and align package manifests. | Development | 1741 |
| [roosterjs](docs/roosterjs.md#english) | Create browser rich text editors and manage HTML content and formatting. | Development | 1312 |
| [ROS 2](docs/ros2.md#english) | ROS 2 robotics middleware source manifest and distributed runtime connecting C++ and Python perception, planning, and control nodes via DDS topics, services, and actions. | Development | 6559 |
| [RulesEngine](docs/rulesengine.md#english) | Load business rules from configuration and evaluate expressions against input objects. | Development | 4385 |
| [rushstack](docs/rushstack.md#english) | Coordinate monorepo dependencies and schedule builds across packages. | Development | 6517 |
| [rust-anything](docs/rust-anything.md#english) | CLI, MCP server, and agent plugin that ports legacy applications to Rust incrementally via FFI bridges, proving behavioral equivalence with recorded replay diffs and gates. | Development | 9104 |
| [S2Arm](docs/s2arm.md#english) | Translates supported, user-supplied Switch games into ARM64 programs for Apple devices, with graphical packaging and library management. | Development | 3346 |
| [s2n-quic](docs/s2n-quic.md#english) | Establish QUIC connections in Rust and exchange data over bidirectional streams. | Development | 1387 |
| [s2n-tls](docs/s2n-tls.md#english) | Create TLS connections in C applications and negotiate encrypted communication through a library. | Development | 4799 |
| [sandboxed-api](docs/sandboxed-api.md#english) | Generate isolation interfaces and run native library calls in separate sandboxes. | Development | 1784 |
| [sbom-tool](docs/sbom-tool.md#english) | Inspect build artifacts and dependencies and produce software bills of materials. | Development | 2107 |
| [schema-dts](docs/schema-dts.md#english) | Type JSON-LD with Schema.org definitions and check structured web metadata. | Development | 1280 |
| [Screenshot to Code](docs/screenshot-to-code.md#english) | React and FastAPI web application that converts UI screenshots, design mockups, or screen recordings into HTML, React, or Vue frontend code with live preview iteration. | Development | 81243 |
| [scroll-craft](docs/scroll-craft.md#english) | Build scroll-driven pages from photos and video and check mobile and reduced-motion layouts. | Development | 6828 |
| [scroll-world](docs/scroll-world.md#english) | MIT-licensed agent skill for Claude Code, Codex, and SKILL.md agents that generates scroll-scrubbed fly-through-the-world brand landing pages using AI diorama stills, frame-locked video chains, and a portable vanilla-JS scrub engine. | Development | 12066 |
| [SEAL](docs/seal.md#english) | Study encrypted integer arithmetic in a homomorphic library example and check the results. | Development | 4077 |
| [secrets-gradle-plugin](docs/secrets-gradle-plugin.md#english) | Read Android settings from local properties and generate build configuration fields. | Development | 1282 |
| [Security Audit Skill](docs/security-audit-skill.md#english) | Cloudflare coding-agent security audit skill and Node.js validators enforcing multi-stage entry/boundary review, coverage ledger checks, and structured JSON findings. | Development | 73608 |
| [Semantica](docs/semantica.md#english) | Python library for multi-source data ingestion, entity/relation extraction, ontology rule analysis, and building knowledge and context graphs with provenance records. | Development | 14627 |
| [Serena](docs/serena.md#english) | MCP server for coding agents providing symbol-level code search, symbolic editing, refactoring, and diagnostics via language servers or an optional JetBrains plugin. | Development | 31391 |
| [serverless-application-model](docs/serverless-application-model.md#english) | Transform SAM serverless resource declarations into CloudFormation resources. | Development | 9593 |
| [serverless-java-container](docs/serverless-java-container.md#english) | Adapt Spring services for Lambda and map gateway events to web requests. | Development | 1565 |
| [shadcn/ui](docs/shadcn-ui.md#english) | The shadcn/ui CLI reads project settings and component names to add editable button, card and dialog source files, search registries and preview file changes. | Development | 132002 |
| [shaderc](docs/shaderc.md#english) | Compile GLSL and HLSL shaders into SPIR-V through a CLI or library. | Development | 2219 |
| [Shannon](docs/shannon.md#english) | Autonomous AI pentester that analyzes source code and executes real exploits against running web apps and APIs, reporting only PoC-confirmed vulnerabilities. | Development | 53527 |
| [shuttle](docs/shuttle.md#english) | Randomize Rust concurrency schedules and reproduce failures caused by interleavings. | Development | 1169 |
| [sionna](docs/sionna.md#english) | Simulate communication channels and generate noisy signals for receiver learning with additive Gaussian noise. | Development | 1780 |
| [SkillEvaluator](docs/skill-evaluator.md#english) | NVIDIA three-tier skillevaluator CLI, CI templates, and agent skill assessing agent skills on static quality, security, overlap, host compatibility, and sandboxed impact. | Development | 3513 |
| [Skills For Real Engineers](docs/skills.md#english) | Composable coding-assistant skills for requirements interviews, domain modeling, spec-to-ticket decomposition, TDD implementation, debugging, and code review. | Development | 324716 |
| [SkillSpector](docs/skillspector.md#english) | Python/Docker CLI and optional MCP scanner that parses agent skill bundles and nested artifacts to detect suspicious instructions, code risks, and coverage gaps. | Development | 26363 |
| [skywater-pdk](docs/skywater-pdk.md#english) | Prepare SKY130 process data and generate timing libraries for chip design. | Development | 3867 |
| [SmoothUI](docs/smoothui.md#english) | Install animated inputs, popovers and other interactive components in a React project from the command line. | Development | 1208 |
| [snmalloc](docs/snmalloc.md#english) | Integrate a message-passing allocator and handle cross-thread deallocation. | Development | 1998 |
| [sonic](docs/sonic.md#english) | Decode JSON model responses into Go structs, serialize requests and read individual fields. | Development | 9689 |
| [Spec Kit](docs/spec-kit.md#english) | Specification-driven development CLI, agent skills, and templates connecting product specs to plans, tasks, implementation, convergence checks, and bug-fix workflows. | Development | 149841 |
| [Stack Diagram](docs/stack-diagram.md#english) | Coding-agent skill and Python diagram generator turning tech-stack descriptions into service-icon architecture diagrams exported as light or dark SVG, HTML, and PNG. | Development | 2537 |
| [starlark-go](docs/starlark-go.md#english) | Embed a configuration interpreter in Go and evaluate Starlark expressions. | Development | 2819 |
| [stdexec](docs/stdexec.md#english) | Compose asynchronous senders and join work running concurrently on a scheduler. | Development | 2524 |
| [Stitch Design Skills](docs/stitch-skills.md#english) | Agent skills for UI design, design-system extraction and frontend implementation through Google Stitch MCP. | Development | 9786 |
| [SuperClaude Framework](docs/superclaude-framework.md#english) | Add slash commands to Claude Code to turn requirements into implementation plans and inspect source code for quality, performance or architecture issues. | Development | 24035 |
| [SuperDesign](docs/superdesign.md#english) | Generate UI mockups, wireframes and reusable components from prompts in VS Code or Cursor. | Development | 7764 |
| [Superpowers](docs/superpowers.md#english) | Composable Agent Skills suite equipping coding agents with structured design discussion, implementation planning, subagent coordination, debugging, and review checks. | Development | 318748 |
| [swift-aws-lambda-runtime](docs/swift-aws-lambda-runtime.md#english) | Register Swift Lambda handlers and decode and respond to events. | Development | 1239 |
| [T3 Code](docs/t3code.md#english) | Manages coding-agent sessions, diffs and remote connections in one interface, with desktop, web and phone access. | Development | 62317 |
| [Tailwind CSS](docs/tailwindcss.md#english) | Scan page and component source for utility classes and generate CSS for layout, colors and responsive styles. | Development | 99376 |
| [TanStack Table](docs/tanstack-table.md#english) | Build custom grids with JS/TS adapters for React, Vue and other frameworks. Row data and column definitions produce a filterable, sortable, grouped row model with selection state. | Development | 28924 |
| [Taste Skill](docs/taste-skill.md#english) | Coding-agent frontend skill (design-taste-frontend) and Node.js browser-audit scripts offering palette/layout templates, asset tools, and responsive/accessibility checks. | Development | 116605 |
| [tcmalloc](docs/tcmalloc.md#english) | Integrate a thread-caching allocator and handle concurrent memory allocation. | Development | 5432 |
| [tdesign-miniprogram](docs/tdesign-miniprogram.md#english) | Display model responses as mobile chat messages in WeChat Mini Programs and Uniapp. | Development | 1825 |
| [tdesign-vue-next](docs/tdesign-vue-next.md#english) | Register AI chat components in Vue to present model replies and conversation controls. | Development | 2228 |
| [testfx](docs/testfx.md#english) | Define .NET unit tests and discover and run cases through an adapter. | Development | 1067 |
| [Text to CAD](docs/text-to-cad.md#english) | Coding-agent skill and build123d/OpenCASCADE Python toolkit turning natural-language mechanical specs into parametric CAD scripts, STEP/STL parts, drawings, and PCB checks. | Development | 26417 |
| [tgrep](docs/tgrep.md#english) | Build a trigram index over source trees and return regex matches. | Development | 3570 |
| [ThinkRail](docs/thinkrail.md#english) | Run pi coding tasks in parallel Git worktrees and review the resulting diffs against linked SPEC.md files. | Development | 8661 |
| [ThreeUI Community](docs/threeui.md#english) | Open-source ThreeUI Community interactive React component library (@designcodeio/threeui) and Vite browse catalog featuring 50 parent components (164 free variants/singletons) with live renderers, parameter controls, and subpath imports. | Development | 7959 |
| [TokenEconomizer](docs/token-economizer.md#english) | Reuses repository experience, prunes unused tools and detects failure loops for coding agents, with session accounting that includes the plugin’s own model calls. | Development | 7272 |
| [tquic](docs/tquic.md#english) | Configure QUIC connections for network tools and exchange data using multipath transport and HTTP/3. | Development | 1458 |
| [tree](docs/tree.md#english) | Flatten nested data and map functions over matching model inputs. | Development | 1030 |
| [truth](docs/truth.md#english) | Write fluent Java assertions and report string comparison failures. | Development | 2792 |
| [tsdoc](docs/tsdoc.md#english) | Standardize TypeScript documentation comments and distinguish parameters from remarks. | Development | 4981 |
| [tslib](docs/tslib.md#english) | Share TypeScript runtime helpers and reduce duplicate emitted code. | Development | 1352 |
| [tsyringe](docs/tsyringe.md#english) | Declare dependencies with decorators and resolve TypeScript objects through a container. | Development | 6016 |
| [TypeScript](docs/typescript.md#english) | Check TypeScript types and compile sources to JavaScript. | Development | 112276 |
| [typespec](docs/typespec.md#english) | Declare service interfaces and compile data models into OpenAPI specifications. | Development | 5993 |
| [uf2](docs/uf2.md#english) | Interpret UF2 blocks and exchange firmware between toolchains and bootloaders. | Development | 1047 |
| [UI Layouts](docs/uilayouts.md#english) | Add animated counters, timelines, carousels and image interactions to React pages. | Development | 4020 |
| [UI UX Pro Max](docs/ui-ux-pro-max-skill.md#english) | An AI coding-agent skill providing UI/UX design intelligence, searchable style and palette data, and design-system generation for building interfaces. | Development | 170348 |
| [Unity MCP](docs/unity-mcp.md#english) | Model Context Protocol server and Unity Editor package exposing 50 MCP tool entrypoints for AI agents to manipulate Unity scenes and GameObjects, edit C# scripts with Roslyn validation, manage assets, and automate tests and builds. | Development | 17194 |
| [Univer](docs/univer.md#english) | Apache-2.0 JavaScript/TypeScript spreadsheet and document SDK for web apps and headless Node.js, offering formula calculation, rendering, and programmatic editing APIs. | Development | 27511 |
| [Universal Modder](docs/universal-modder.md#english) | Combines agent skills, the um CLI and a knowledge base for engine discovery, asset processing and in-game validation during mod development. | Development | 9725 |
| [Unreal Engine Skills for Claude Code](docs/unreal-engine-skills.md#english) | Epic Games Claude Code plugin, skills, and hooks guiding coding agents to inspect and operate Unreal Editor scenes, Blueprints, materials, animations, and tests via MCP. | Development | 1980 |
| [unslop](docs/unslop.md#english) | Coding-agent UI review skill ($unslop) for Codex, Claude Code, and Antigravity that critiques spacing, typography, color, and copy across React, Vue, and HTML/CSS pages. | Development | 33644 |
| [vcpkg](docs/vcpkg.md#english) | Resolve C++ dependencies and integrate libraries and headers into CMake builds. | Development | 27697 |
| [Vercel Skills CLI](docs/vercel-skills.md#english) | Node.js CLI (npx skills) for searching, installing, updating, and scaffolding AI coding-agent skills at project or global scope with content-hash lockfiles. | Development | 39716 |
| [Visual Studio Code](docs/vscode.md#english) | Edit and debug project code and load language services through built-in extensions. | Development | 194864 |
| [volley](docs/volley.md#english) | Queue Android HTTP requests and dispatch cached and network responses. | Development | 3410 |
| [Voxel Musou](docs/voxel-musou.md#english) | A browser Three.js voxel-action game with multiple characters, chapters and trials, useful for studying lightweight gameplay, rendering and local progress management. | Development | 178 |
| [vphone-cli](docs/vphone-cli.md#english) | Apple Silicon macOS virtualization CLI and graphical window running virtual iPhone/iPad research VMs with firmware preparation, snapshots, cloning, and automation APIs. | Development | 16695 |
| [vs-threading](docs/vs-threading.md#english) | Coordinate asynchronous tasks and synchronous calls and check threading mistakes. | Development | 1044 |
| [vscode-cmake-tools](docs/vscode-cmake-tools.md#english) | Configure CMake projects in VS Code and inspect build diagnostics. | Development | 1694 |
| [vscode-cpptools](docs/vscode-cpptools.md#english) | Complete and debug C/C++ code and diagnose build configuration issues. | Development | 6202 |
| [vscode-eslint](docs/vscode-eslint.md#english) | Apply project ESLint rules in the editor and fix reported issues. | Development | 1974 |
| [vscode-extension-samples](docs/vscode-extension-samples.md#english) | Reuse VS Code extension samples and debug a custom editor command. | Development | 10215 |
| [vscode-generator-code](docs/vscode-generator-code.md#english) | Scaffold VS Code extensions and generate manifests and debug configuration. | Development | 1644 |
| [vscode-js-debug](docs/vscode-js-debug.md#english) | Debug JavaScript through a debug adapter and inspect paused execution. | Development | 2002 |
| [vscode-jupyter](docs/vscode-jupyter.md#english) | Run notebook cells inside VS Code and inspect tables and plots from a kernel. | Development | 1551 |
| [vscode-languageserver-node](docs/vscode-languageserver-node.md#english) | Maintain document state in language servers and handle editor change events. | Development | 1805 |
| [vscode-mssql](docs/vscode-mssql.md#english) | Connect to SQL Server from the editor and display query results. | Development | 1935 |
| [vscode-pull-request-github](docs/vscode-pull-request-github.md#english) | Inspect GitHub pull requests and review diffs with inline comments. | Development | 2650 |
| [vscode-react-native](docs/vscode-react-native.md#english) | Launch React Native debugging sessions and inspect mobile application state. | Development | 2738 |
| [vscode-vsce](docs/vscode-vsce.md#english) | Inspect VS Code extension projects and package sources and metadata as VSIX. | Development | 1063 |
| [Wakaru](docs/wakaru.md#english) | A JavaScript decompiler that unbundles packages, expands minified code and restores some transpiled structures through a CLI or playground. | Development | 1090 |
| [Wall-X](docs/wall-x.md#english) | Wall-X provides training and inference scripts for WALL vision-language-action models. Fine-tune on LeRobot data, predict action sequences from camera images, robot state and instructions, and evaluate policies in LIBERO. | Development | 1385 |
| [wil](docs/wil.md#english) | Manage Windows handles through C++ resource wrappers and automate cleanup. | Development | 3016 |
| [win32metadata](docs/win32metadata.md#english) | Generate Win32 interface metadata for language binding generators. | Development | 1524 |
| [winappCli](docs/winappcli.md#english) | Create Windows application projects and manage packaging and development settings. | Development | 1442 |
| [Windows for Rust](docs/windows-rs.md#english) | Select Windows API features in Rust and call Win32 or WinRT through typed bindings. | Development | 13163 |
| [WindowsAppSDK](docs/windowsappsdk.md#english) | Access Windows platform APIs and reuse desktop windowing and UI components. | Development | 4763 |
| [wireit](docs/wireit.md#english) | Schedule package scripts by dependency and reuse cached task outputs. | Development | 6439 |
| [Worktrunk](docs/worktrunk.md#english) | Cross-platform CLI (wt / git-wt) and shell integration for switching, inspecting, running hooks on, and safely removing parallel Git worktrees with scoped recovery backups. | Development | 12565 |
| [wshobson/agents](docs/wshobson-agents.md#english) | This plugin collection adapts Markdown agents, skills and commands for Claude Code, Codex CLI, OpenCode and other coding tools. Its plugin-eval CLI scores skill directories. | Development | 44267 |
| [wwwbasic](docs/wwwbasic.md#english) | Run BASIC examples in browsers or Node.js and reuse teaching programs. | Development | 1150 |
| [xls](docs/xls.md#english) | Interpret hardware descriptions and synthesize computational logic into hardware designs. | Development | 2027 |
| [xquic](docs/xquic.md#english) | Implement QUIC and HTTP/3 clients and servers and exercise network transport with the test runner. | Development | 1945 |
| [XStudio](docs/xstudio.md#english) | Schedule mobile test runs and collect device results. | Development | 1032 |
| [xurl](docs/xurl.md#english) | Query account identity and read posts through authenticated X API calls from the shell. | Development | 1434 |
| [yalantinglibs](docs/yalantinglibs.md#english) | Serialize C++ structs into byte buffers for typed data exchange between tools and services. | Development | 2199 |
| [yamlfmt](docs/yamlfmt.md#english) | Format YAML files and standardize indentation and sequence layout. | Development | 1859 |
| [yapf](docs/yapf.md#english) | Reformat Python source files and normalize indentation and line breaks. | Development | 13992 |
| [Zephyr](docs/zephyr.md#english) | Scalable embedded real-time operating system (RTOS) and west build/run CLI supporting Arm, RISC-V, and x86 microcontrollers plus QEMU firmware emulation. | Development | 17451 |
| [zerocopy](docs/zerocopy.md#english) | Define byte conversion constraints in Rust and reduce copies during binary parsing. | Development | 2692 |
| [Zoo Design Studio](docs/kittycad-modeling-app.md#english) | Zoo Design Studio is KittyCAD’s desktop CAD application. Sketch a part or edit its KCL source to change the same 3D model and track dimensional revisions in version control. | Development | 1390 |

</details>

<a id="included-media"></a>

<details>
<summary><strong>Images, audio and video</strong> · 240 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [3D Model Anything](docs/3d-model-anything.md#english) | Node.js web scene viewer, interactive editor, and coding-agent skills for converting iPhone LiDAR room scans and photos into editable Three.js 3D scenes. | Images, audio and video | 3031 |
| [3dviz-pro-max](docs/3dviz-pro-max.md#english) | Build interactive 3D demonstrations from Three.js templates and inspect models, lighting and camera angles in browser captures. | Images, audio and video | 1958 |
| [Abyssal Garden](docs/abyssal-garden.md#english) | Single-file HTML procedural 3D underwater scene and Node.js source project using WebGPU shaders, adaptive quality tiers, and real-time synthesized audio. | Images, audio and video | 1440 |
| [ACE Music V1 Flash](docs/ace-music-v1-flash.md#english) | Apache-2.0 local streaming full-song generator built on a looped 2B LM and DiT across MLX, PyTorch/vLLM, and C++, producing up to 10-minute 48 kHz songs in 30 languages with a desktop app, CLI, Python SDK, and Agent Skill. | Images, audio and video | 8356 |
| [ACE-Step](docs/ace-step.md#english) | Open-source diffusion music generation foundation model with CLI, HTTP API, Gradio UI, and Docker support for lyric-aligned song synthesis, Audio2Audio remixing, voice cloning, and LoRA training. | Images, audio and video | 5356 |
| [ACE-Step 1.5](docs/ace-step-1-5.md#english) | Open-source local music generation and editing model (LM planner + DiT) supporting prompt/lyrics-to-song synthesis up to 10 minutes across 50+ languages, cover generation, audio repainting, vocal-to-BGM conversion, and LoRA training via CLI, HTTP API, Gradio UI, and Docker. | Images, audio and video | 16973 |
| [Agent Sprite Forge](docs/agent-sprite-forge.md#english) | Use agent skills to create 2D game sprites, moves and maps from prompts or existing images, then export animation atlases. | Images, audio and video | 14465 |
| [amazon-kinesis-video-streams-webrtc-sdk-c](docs/amazon-kinesis-video-streams-webrtc-sdk-c.md#english) | Establish WebRTC sessions in native applications and stream audio and video. | Images, audio and video | 1209 |
| [Anatomy](docs/anatomy.md#english) | Coding-agent skill and zero-API Node.js toolkit that maps technical mechanisms into interactive isometric SVG, WebGL shader, standalone HTML, or React explainer diagrams. | Images, audio and video | 27394 |
| [angle](docs/angle.md#english) | Translate OpenGL ES commands to native graphics backends for browser rendering. | Images, audio and video | 4160 |
| [Anidoodle](docs/anidoodle.md#english) | Coding-agent skill and Node.js/FFmpeg procedural drawing toolkit describing brush strokes in code across 32 illustration styles for animations, shorts, and interactive web art. | Images, audio and video | 1693 |
| [Animate](docs/animate.md#english) | Claude Code agent skill that storyboards and renders procedural HTML5 Canvas animations with synthesized music and timed narration to MP4 via headless Playwright and FFmpeg. | Images, audio and video | 1967 |
| [Anime.js](docs/anime.md#english) | MIT-licensed JavaScript/TypeScript animation engine (v5) driving CSS, SVG, DOM, Canvas2D, WebGL, and WebGPU timelines for programmatic web motion and headless video capture. | Images, audio and video | 76477 |
| [App Store Screenshots](docs/app-store-screenshots.md#english) | Design App Store and Google Play graphics from app screenshots and export PNGs by device, size and language. | Images, audio and video | 8457 |
| [Arnis](docs/arnis.md#english) | Cross-platform desktop app and CLI world generator converting real-world OpenStreetMap vectors and elevation terrain into Minecraft Java/Bedrock, Luanti, and Hytale worlds. | Images, audio and video | 18642 |
| [ArtCraft](docs/artcraft.md#english) | A desktop AI creation workspace combining 2D composition, 3D scenes and image/video models to organize generative media workflows. | Images, audio and video | 41207 |
| [ASCII](docs/ascii.md#english) | Embeddable TypeScript ASCII animation library supporting React, Next.js, Astro, Web Components, and plain HTML with loop controls and standalone SVG animation export. | Images, audio and video | 1232 |
| [Audacity](docs/audacity.md#english) | GPLv3 cross-platform desktop multi-track digital audio editor and recorder for Windows, macOS, and Linux supporting waveform editing, audio effects, VST3 plugins, and offline voice/stem post-production. | Images, audio and video | 19506 |
| [AudioCraft](docs/audiocraft.md#english) | Meta FAIR's PyTorch audio generation and compression library bundling MusicGen, JASCO, AudioGen, MAGNeT, EnCodec, Multi Band Diffusion, and AudioSeal inference and training (MIT code, CC-BY-NC 4.0 weights). | Images, audio and video | 24127 |
| [AuK](docs/auk.md#english) | Synthesize dialogue into speech and return waveform samples and a sample rate for a requested duration. | Images, audio and video | 1660 |
| [Auto-Editor](docs/auto-editor.md#english) | Fast Nim CLI for automated silence/motion cutting, speed-ramping, and NLE timeline XML export, shipping an official Agent Skill. | Images, audio and video | 6592 |
| [AutoClip](docs/autoclip.md#english) | Local-first desktop app, Docker web UI, CLI, and MCP server (`autoclip-mcp`) turning long videos and stream replays into captioned short clips with covers for TikTok/Douyin/Shorts. | Images, audio and video | 15521 |
| [Awesome DESIGN.md](docs/awesome-design-md.md#english) | Curated Markdown corpus of brand `DESIGN.md` specifications documenting real websites' color palettes, typography, design tokens, layout grids, and UI rules for coding agents. | Images, audio and video | 127606 |
| [Awesome Fable 5.2](docs/awesome-fable-5-2.md#english) | Curated reference catalog and searchable web index of 286 browser-playable games, 3D scenes, animations, and web tools built with Claude Fable 5.2, paired with prompts and source links. | Images, audio and video | 2041 |
| [Bang Motion](docs/bang-motion.md#english) | Coding-agent skill creating continuous-camera openers, product promos, kinetic typography, and narrated explainers as a single `index.html` with Puppeteer/FFmpeg MP4 export. | Images, audio and video | 2201 |
| [bezier-easing](docs/bezier-easing.md#english) | Zero-dependency MIT-licensed JavaScript and TypeScript cubic-bezier easing micro-library (`BezierEasing(x1, y1, x2, y2)`) matching CSS transition timing functions for custom animations and render loops. | Images, audio and video | 1855 |
| [Biodiversity](docs/biodiversity.md#english) | Analyze camera-trap images and acoustic recordings to detect and classify wildlife. | Images, audio and video | 1095 |
| [Blender](docs/blender.md#english) | Free open-source 3D/2D animation, modeling, and video editing suite directly automatable via headless CLI (`blender -b -P`) and the `bpy` Python API. | Images, audio and video | 24283 |
| [BlenderGIS](docs/blendergis.md#english) | Blender add-on and `bpy` operator (`bpy.ops.importgis.osm_file`) importing OpenStreetMap XML, Shapefiles, and GeoTIFF elevation data into georeferenced 3D terrain scenes. | Images, audio and video | 10008 |
| [C++ 3D Styles](docs/cpp-3d-styles.md#english) | Library of 630 procedural C++ 3D animation styles, 16 multi-shot film codebases, and a Code-to-Video agent skill for adapting C++ scenes into rendered MP4 films. | Images, audio and video | 3298 |
| [Camera Shakify](docs/camera-shakify.md#english) | Blender add-on and `bpy` Python operator (`bpy.ops.object.camera_shake_add()`) for layering empirically captured handheld camera-shake animations onto 3D shots. | Images, audio and video | 1370 |
| [cinecode](docs/cinecode.md#english) | An agent skill for making films with code, using browser scenes, sound design and FFmpeg to produce MP4 files. | Images, audio and video | 2593 |
| [Cinetic](docs/leonxlnx-cinetic.md#english) | Motion-design skill ($cinetic-studio) and Codex/Claude plugin guiding agents from a brief through timed scripts, kinetic typography, audio pacing, and 1080p60 rendering. | Images, audio and video | 4175 |
| [Claude Animated Shorts](docs/claude-animated-shorts.md#english) | A Claude Code skill for vertical animated shorts, with Three.js and Remotion scenes, sound helpers and a bridge-story example. | Images, audio and video | 3658 |
| [Claude Animation Base](docs/claudeanimationbase.md#english) | Node.js, p5.js, and `p5.brush` 2D hand-drawn character animation starter project for coding agents with Clawd rigs, timelines, contact-sheet QA, and headless Chrome/FFmpeg MP4 export. | Images, audio and video | 2995 |
| [Claude Animation Skills](docs/claude-animation-skills.md#english) | Sixteen Claude Code animation skills rendering 1080x1920 vertical MP4 reels and narrated explainers locally with GSAP, Three.js, HyperFrames, and FFmpeg. | Images, audio and video | 4504 |
| [code2video-nano](docs/code2video-nano.md#english) | Reference corpus and offline HTML diff viewer of 21 Code2Video briefs (`PROMPT.md`) and 23 baseline-vs-skill rendering codebases across Blender, ModernGL/GLSL, Three.js, and C++17. | Images, audio and video | 26 |
| [ComfyUI](docs/comfyui.md#english) | Visual node-graph desktop/web application and local HTTP API workflow engine for composing, queuing, and executing image, video, and audio generative AI diffusion pipelines. | Images, audio and video | 147310 |
| [cosmos](docs/cosmos.md#english) | Generate physical scene videos such as a robot traversing a warehouse aisle from a prompt. | Images, audio and video | 12746 |
| [CosyVoice](docs/cosyvoice.md#english) | Python text-to-speech toolkit and WebUI supporting zero-shot cross-lingual voice cloning, instruction-controlled emotion/prosody, pronunciation editing, and streaming TTS. | Images, audio and video | 24432 |
| [CozyClay](docs/cozyclay.md#english) | Stage Three.js scenes in a browser, pose characters, plan camera moves and export MP4 reference videos. | Images, audio and video | 1845 |
| [dawn](docs/dawn.md#english) | Use native WebGPU interfaces and render across graphics backends. | Images, audio and video | 1265 |
| [Deep-Live-Cam](docs/deep-live-cam.md#english) | Local Python/ONNX desktop GUI app (`python run.py`) for single-image real-time webcam face swapping and image/video face mapping with forehead and mouth-mask controls. | Images, audio and video | 102039 |
| [Demucs](docs/demucs.md#english) | MIT-licensed Hybrid Spectrogram/Waveform Transformer music source separation Python library and CLI (Demucs v4 / htdemucs) for offline vocal, drum, bass, and accompaniment stem isolation and 2-stem karaoke splitting. | Images, audio and video | 3779 |
| [Depth Anything V2](docs/depth-anything-v2.md#english) | Monocular image and video depth estimation foundation model and PyTorch toolkit (Small/Base/Large plus metric depth) with Python API, CLI scripts, and Gradio demo. | Images, audio and video | 9446 |
| [Deskworlds](docs/deskworlds.md#english) | Local macOS menu-bar live-wallpaper desktop app and WebGL2 browser viewer rendering interactive procedural 3D aquatic and nature scenes with visibility- and power-aware throttling. | Images, audio and video | 468 |
| [Diagram Design](docs/diagram-design.md#english) | Coding-agent skill and Python/browser layout validator generating standalone themed HTML and SVG diagrams for system structures, process flows, and comparisons with format imports. | Images, audio and video | 67558 |
| [DiffSynth-Studio](docs/diffsynth-studio.md#english) | Generate or edit images with diffusion pipelines and apply a super-resolution LoRA to restore detail. | Images, audio and video | 13557 |
| [Diffusers](docs/diffusers.md#english) | Hugging Face Python/PyTorch diffusion library (`DiffusionPipeline.from_pretrained`) offering modular pretrained pipelines and noise schedulers for image, video, and audio generation. | Images, audio and video | 34932 |
| [DirectX-Graphics-Samples](docs/directx-graphics-samples.md#english) | Study mesh shaders in DirectX 12 samples and inspect geometry pipeline output. | Images, audio and video | 6908 |
| [DirectXTex](docs/directxtex.md#english) | Read and write DDS textures and convert formats and dimensions from the CLI. | Images, audio and video | 2205 |
| [DirectXTK](docs/directxtk.md#english) | Load textures and render batches of sprites through Direct3D 11. | Images, audio and video | 2883 |
| [DirectXTK12](docs/directxtk12.md#english) | Load textures through Direct3D 12 helpers and render batches of sprites. | Images, audio and video | 1783 |
| [DLSS](docs/dlss.md#english) | Integrate DLSS into a renderer to reconstruct higher-resolution frames from lower-resolution inputs and motion data. | Images, audio and video | 1780 |
| [draco](docs/draco.md#english) | Compress meshes and point clouds into portable Draco files. | Images, audio and video | 7609 |
| [dsh-image-gen](docs/dsh-image-gen.md#english) | Native image plugin for DeepSeek Harness that lets the agent generate, edit and compare images in chat, with 500+ prompts, gallery and multi-model workflows. | Images, audio and video | 2136 |
| [Eagle](docs/eagle.md#english) | Localize objects in batches of images using text or visual cues and return region coordinates. | Images, audio and video | 3910 |
| [earshot](docs/earshot.md#english) | CPU-only sound-effect synthesizer and audio listener for coding agents, providing the earshot CLI, Python package, 20-tool MCP server, Claude Code plugin, and agent skills. | Images, audio and video | 6053 |
| [edge-tts](docs/edge-tts.md#english) | Python CLI and library that calls the Microsoft Edge online speech service over WebSocket to synthesize MP3 voiceovers and matching SRT subtitles without an API key. | Images, audio and video | 12935 |
| [editly](docs/editly.md#english) | Declarative JSON5 CLI and Node.js ESM library for programmatic MP4/GIF video assembly with GL transitions, titles, Canvas/Shadertoy layers, and audio ducking. | Images, audio and video | 5692 |
| [EffectCraft](docs/effectcraft.md#english) | Pure-Rust motion graphics studio with effectcraft-cli headless renderer and stdio MCP server for editing JSON .ecproj timelines, 308 VFX effects, and Lottie/MP4 export. | Images, audio and video | 10172 |
| [Excalidraw](docs/excalidraw.md#english) | Browser whiteboard and React editor component that turns text or agent-generated Mermaid into editable hand-drawn diagrams, .excalidraw scene files, PNG, and SVG. | Images, audio and video | 138032 |
| [explainer-video](docs/explainer-video.md#english) | Coding-agent skill with 132 Three.js/Canvas templates for YouTube-style 3D/2D explainer videos, readcheck layout QA, and local headless Chromium/FFmpeg 1080p MP4 export. | Images, audio and video | 6264 |
| [F5-TTS](docs/f5-tts.md#english) | Zero-shot text-to-speech and voice-cloning toolkit offering chunked inference, multi-speaker/multi-style synthesis, CLI commands, a Gradio WebUI, and fine-tuning scripts. | Images, audio and video | 15607 |
| [faster-whisper](docs/faster-whisper.md#english) | Python speech-to-text library running Whisper on CTranslate2 with INT8/GPU quantization, batched transcription, PyAV audio decoding, VAD filtering, and word timestamps. | Images, audio and video | 26823 |
| [FFmpeg](docs/ffmpeg.md#english) | Open-source multimedia CLI (ffmpeg, ffprobe, ffplay) and C libraries for transcoding, filtergraphs, frame-sequence video encoding, subtitle burn-in, and A/V muxing. | Images, audio and video | 70393 |
| [ffmpeg-skill](docs/ffmpeg-skill.md#english) | Local Agent Skill, CLI, and 42-tool MCP server that lets coding agents edit, caption, normalize, and verify videos via FFmpeg/ffprobe with interactive HTML review pages. | Images, audio and video | 10542 |
| [FFmpegInterop](docs/ffmpeginterop.md#english) | Build FFmpeg interop components for media decoding and playback in Windows applications. | Images, audio and video | 1365 |
| [filament](docs/filament.md#english) | Load scenes and compile materials for real-time physically based rendering. | Images, audio and video | 21494 |
| [Fish Speech](docs/fish-speech.md#english) | Multi-speaker TTS and cross-lingual voice-cloning suite with CLI, HTTP API, Docker Compose, and WebUI, supporting emotion tags and Drama 3 multi-turn audio editing. | Images, audio and video | 33764 |
| [Fluent Emoji](docs/fluentui-emoji.md#english) | Find Microsoft emoji by keyword or Unicode code point and use flat SVG or 3D PNG artwork in interfaces and documents. | Images, audio and video | 10351 |
| [FramePack](docs/framepack.md#english) | Local Gradio image-to-video app that generates a 30 fps MP4 in sections from a reference image and motion prompt, with seed, duration and live preview controls. | Images, audio and video | 17622 |
| [FreeMoCap](docs/freemocap.md#english) | Markerless 3D motion-capture GUI and Python toolkit (freemocap, export_to_blender()) for multi-camera calibration, MediaPipe triangulation, and Blender .blend export. | Images, audio and video | 11218 |
| [FunASR](docs/funasr.md#english) | Python AutoModel SDK and funasr CLI combining offline and streaming speech recognition, VAD, punctuation restoration, timestamps, and speaker processing into JSON or SRT. | Images, audio and video | 21058 |
| [FunClip](docs/funclip.md#english) | Transcribe media, select clips by transcript text and generate subtitles. | Images, audio and video | 6748 |
| [Gathered Scenes Zine Skill](docs/gathered-scenes-zine-skill.md#english) | Agent skill (scenes-gathered-zine-v1-3) composing photo fragments and short bilingual copy into 3:5 torn-paper zine collages with extended illustration and color blocks. | Images, audio and video | 5660 |
| [GIF Factory](docs/gif-factory.md#english) | Agent skill collection and Python/FFmpeg scripts for producing looping GIF sticker packs, animated posters, dynamic signatures, storybooks, and explanatory short videos. | Images, audio and video | 1940 |
| [GNM](docs/gnm.md#english) | Python parametric 3D human statistical models (GNM Head and Body across NumPy, JAX, PyTorch, and TensorFlow) plus monocular image/video-to-3D head mesh fitting. | Images, audio and video | 8367 |
| [God's Eye View](docs/gods-eye-view.md#english) | Self-hosted Node.js and Docker 3D globe web app overlaying satellite, flight, vessel, geographic, and environmental data layers with street-view and map imports. | Images, audio and video | 65241 |
| [GPT-SoVITS](docs/gpt-sovits.md#english) | Zero-shot and few-shot voice-cloning TTS WebUI and training suite supporting cross-lingual synthesis (ZH/EN/JA/KO/YUE) plus vocal separation, slicing, and ASR labeling. | Images, audio and video | 65252 |
| [GSAP](docs/gsap.md#english) | Zero-dependency framework-agnostic JavaScript animation and timeline engine for CSS, SVG, Canvas, and WebGL bundling ScrollTrigger, Flip, SplitText, MorphSVG, MotionPath, and TypeScript definitions. | Images, audio and video | 33385 |
| [Handy](docs/handy.md#english) | Cross-platform local dictation app and CLI triggered by a shortcut, running on-device Whisper or Parakeet ASR with VAD and pasting transcripts into the active field. | Images, audio and video | 38948 |
| [Hex](docs/hex.md#english) | Cross-platform on-device dictation app, CLI, local API, and TypeScript SDK with active-app pasting, custom vocabulary, text-processing steps, and file transcription. | Images, audio and video | 7045 |
| [HolyArrs](docs/holyarrs.md#english) | Self-hosted Docker web app unifying media requests, approvals, quality selection rules, subtitle handling, and automated imports across downloaders and media servers. | Images, audio and video | 1325 |
| [Huashu Art Motion](docs/huashu-art-motion.md#english) | Coding-agent art-animation skill and Playwright/FFmpeg toolkit combining 36 visual styles, 9 explanatory grammars (whiteboard, Vox, 3Blue1Brown), and 8 parametric clips. | Images, audio and video | 6941 |
| [Huashu Design](docs/huashu-design.md#english) | HTML-native design skill for coding agents producing interactive web/app prototypes, slide decks with editable PPTX export, infographics, and MP4/GIF motion graphics. | Images, audio and video | 29538 |
| [huashu-motion](docs/huashu-motion.md#english) | Agent skill and om CLI/studio for beat-locked HTML/GSAP/Three.js product launch films with point-at-frame annotations, visual QA, and parallel Chrome/FFmpeg rendering. | Images, audio and video | 3858 |
| [Hunyuan3D 2](docs/hunyuan3d-2.md#english) | Two-stage image-to-3D asset pipeline (Hunyuan3D-DiT shape generation and Hunyuan3D-Paint texturing) offering Python APIs, Gradio UI, HTTP server, and a Blender add-on. | Images, audio and video | 15462 |
| [Hunyuan3D-1](docs/hunyuan3d-1.md#english) | Create 3D assets from a single image or text by generating multiple views and reconstructing a mesh. | Images, audio and video | 3520 |
| [Hunyuan3D-2.1](docs/hunyuan3d-2-1.md#english) | Generate a mesh from a reference image and apply physically based material maps in a second stage. | Images, audio and video | 4982 |
| [HunyuanDiT](docs/hunyuandit.md#english) | Generate images at multiple resolutions from Chinese or English prompts and compare inference settings. | Images, audio and video | 4290 |
| [HunyuanVideo](docs/hunyuanvideo.md#english) | Generate videos from prompts with optional FP8 weights or parallel inference across GPUs. | Images, audio and video | 13012 |
| [HunyuanWorld-Mirror](docs/hunyuanworld-mirror.md#english) | Recover camera parameters and scene geometry from multiple views and export COLMAP data or Gaussian representations. | Images, audio and video | 1256 |
| [HunyuanWorld-Voyager](docs/hunyuanworld-voyager.md#english) | Generate RGBD video along a camera path from a still image and convert the result to a point cloud. | Images, audio and video | 1637 |
| [HY-Motion 1.0](docs/hy-motion-1-0.md#english) | Tencent Hunyuan billion-scale DiT and Flow Matching text-to-3D human motion generation models (1.0B and 0.46B) with local CLI inference, Gradio UI, and FBX skeletal animation support. | Images, audio and video | 2931 |
| [HY-WorldPlay](docs/hy-worldplay.md#english) | Generate explorable video sequences from a scene and camera actions with custom trajectories. | Images, audio and video | 1651 |
| [Hyperframes](docs/hyperframes.md#english) | Programmatic video engine with CLI, agent skills, and desktop studio that turns seekable HTML/CSS animations into deterministic MP4 renders via Chromium and FFmpeg. | Images, audio and video | 85034 |
| [Ian Xiaohei Illustrations](docs/ian-xiaohei-illustrations.md#english) | Codex agent skill that plans article shot lists and generates 16:9 white-background hand-drawn Xiaohei metaphor PNG illustrations with concise Chinese callout checks. | Images, audio and video | 13217 |
| [Immich](docs/immich.md#english) | Self-hosted Docker photo and video library with web and mobile backup apps, supporting RAW/LivePhoto media, EXIF maps, face clustering, and local CLIP visual search. | Images, audio and video | 119440 |
| [IndexTTS](docs/index-tts.md#english) | Local Python SDK, CLI, and WebUI (IndexTTS-2.5) for multilingual voice cloning (ZH/EN/JA/ES/AR) with decoupled voice and emotion controls and speaking-speed adjustment. | Images, audio and video | 25665 |
| [Infinigen](docs/infinigen.md#english) | Blender-backed procedural 3D generator and infinigen CLI creating seeded materials, furniture, and indoor rooms with matched RGB, depth, and normal passes for CV. | Images, audio and video | 7829 |
| [inksight](docs/inksight.md#english) | Recover stroke trajectories from handwriting images and generate digital ink sequences. | Images, audio and video | 1034 |
| [InvokeAI](docs/invokeai.md#english) | Local AI image studio for Windows, macOS, and Linux combining an inpainting/outpainting canvas, composable node workflows, upscaling, and diffusion model management. | Images, audio and video | 29105 |
| [KittenTTS](docs/kittentts.md#english) | Lightweight Python TTS library (from kittenml import KittenTTS) running CPU ONNX models for multilingual voiceovers, streaming generation, and speed-adjusted WAV export. | Images, audio and video | 17336 |
| [Kokoro](docs/kokoro.md#english) | Python inference library (from kokoro import KPipeline) for Kokoro-82M that synthesizes Mandarin, English, and multilingual narration segments on CPU into 24 kHz WAVs. | Images, audio and video | 11014 |
| [Kokoro-FastAPI](docs/kokoro-fastapi.md#english) | Docker and local FastAPI server for Kokoro-82M offering OpenAI-compatible /v1/audio/speech, word-timestamped /dev/captioned_speech, and voice blending on CPU/GPU/MPS. | Images, audio and video | 5836 |
| [LatentSync](docs/latentsync.md#english) | Supply a portrait video and a voice track through the CLI or Gradio. LatentSync uses audio-conditioned latent diffusion to produce an MP4 with lip movements matched to the new speech. | Images, audio and video | 6478 |
| [Lemo-Opuscar](docs/lemo-opuscar.md#english) | Motion-design skill and code-rendered video library offering 99 visual styles (whiteboard, pixel, ink-wash), prompts, and browser/FFmpeg frame-rendered film examples. | Images, audio and video | 16446 |
| [libpag](docs/libpag.md#english) | Render PAG animations in a browser to preview exported motion graphics. | Images, audio and video | 5850 |
| [line-art-animation](docs/line-art-animation.md#english) | Multi-client coding-agent skill, local stdio MCP server, and dependency-free TypeScript SVG library for interactive ink line-art animations with gait solving, day/night cycles, and video capture. | Images, audio and video | 1820 |
| [LivePortrait](docs/liveportrait.md#english) | Portrait-animation CLI (inference.py) and Gradio WebUI that animates human or animal still portraits and videos using driving footage or reusable motion templates. | Images, audio and video | 19514 |
| [LongLive](docs/longlive.md#english) | Track story entities with an agent and generate visual references to maintain consistency across long videos. | Images, audio and video | 2992 |
| [LosslessCut](docs/lossless-cut.md#english) | LosslessCut is a desktop FFmpeg editor for lossless audio and video trimming, merging and remuxing. Its CLI opens edit projects and its local HTTP API triggers clip export. | Images, audio and video | 47770 |
| [Lottie Web](docs/lottie-web.md#english) | JavaScript browser animation library (lottie-web) rendering Lottie JSON via SVG, Canvas, or HTML with frame-accurate seeking for web and agent video compositions. | Images, audio and video | 33391 |
| [LTX-2](docs/ltx-2.md#english) | Python pipelines and LoRA training toolkit (LTX-2) for synchronized text/image/audio-to-video generation, IC-LoRA video transformations, and Retake segment regeneration. | Images, audio and video | 10280 |
| [LTX-Video](docs/ltx-video.md#english) | CLI and Python inference for legacy LTX-Video v0.9.x models, supporting text-to-video, image-to-video, multi-keyframe animation and bidirectional video extension to MP4. | Images, audio and video | 11905 |
| [lumenx](docs/lumenx.md#english) | Turn prose into scripts, characters and shots, then generate narration and motion comic videos. | Images, audio and video | 1581 |
| [Mac Duo](docs/mac-duo.md#english) | macOS 14+ menu-bar app using ScreenCaptureKit, Metal, and the MacBook lid-angle sensor to apply real-time perspective tilt, blur, and dimming to live desktop displays. | Images, audio and video | 1236 |
| [Mage](docs/mage.md#english) | Interpret images and videos with a compact multimodal model and stream descriptions. | Images, audio and video | 1827 |
| [maker.js](docs/maker-js.md#english) | Model parametric shapes in JavaScript and generate vector drawings for cutting. | Images, audio and video | 2091 |
| [Manim Community](docs/manim.md#english) | Community-maintained open-source Python programmatic math and explainer animation engine with free local video and still-frame rendering via the manim CLI. | Images, audio and video | 44864 |
| [ManimGL (3b1b/manim)](docs/manimgl.md#english) | OpenGL-accelerated Python programmatic animation engine created by 3Blue1Brown for real-time interactive preview and local video rendering via the manimgl CLI. | Images, audio and video | 98147 |
| [MASt3R](docs/mast3r.md#english) | PyTorch framework for 3D-grounded dense image matching, multi-view metric 3D reconstruction, unconstrained Structure-from-Motion (MASt3R-SfM), and visual localization. | Images, audio and video | 3208 |
| [Material Maker](docs/material-maker.md#english) | MIT-licensed Godot-based desktop application for node-graph procedural texture authoring and interactive 3D model painting, enabling local PBR material and brush creation for game and 3D asset pipelines. | Images, audio and video | 6860 |
| [MCP for Blender](docs/mcp-for-blender.md#english) | Blender add-on and local Python MCP server enabling AI agents to inspect and build 3D scenes, edit meshes and materials, execute scripts, and trigger renders. | Images, audio and video | 34616 |
| [MediaPipe](docs/mediapipe.md#english) | MediaPipe provides cross-platform SDKs for on-device machine learning. Its Python ObjectDetector returns bounding boxes, categories and confidence scores for images, video frames and camera streams. | Images, audio and video | 38442 |
| [MG Styles 15](docs/mg-styles-15.md#english) | Reference suite of 15 ten-second motion-graphics films with prompts, SVG/Canvas/WebGL/Three.js/Blender visual code, Python audio scripts, and FFmpeg pipelines. | Images, audio and video | 3540 |
| [MixedRealityToolkit-Unity](docs/mixedrealitytoolkit-unity.md#english) | Build mixed reality scenes in Unity and reuse spatial interaction controls. | Images, audio and video | 6076 |
| [MLT Framework](docs/mlt.md#english) | Open-source C/C++ multimedia timeline framework and melt CLI for scripted multi-track video/audio assembly, transitions, filters, and reproducible XML/CLI rendering. | Images, audio and video | 1905 |
| [MLX Audio](docs/mlx-audio.md#english) | Apple Silicon MLX speech library providing a local TTS/STT/STS CLI (mlx_audio.tts.generate) and OpenAI-compatible HTTP server for Kokoro, Qwen3-TTS, and KittenTTS. | Images, audio and video | 8512 |
| [MMAudio](docs/mmaudio.md#english) | PyTorch CLI and inference toolkit (demo.py) synthesizing synchronized Foley and ambient sound effects from silent video clips and text prompts into FLAC and MP4. | Images, audio and video | 2519 |
| [model-viewer](docs/model-viewer.md#english) | Embed interactive 3D models on web pages and offer augmented reality previews. | Images, audio and video | 8501 |
| [modelscope](docs/modelscope.md#english) | Load pretrained pipelines by task name, for example to separate portrait foregrounds and return an alpha matte. | Images, audio and video | 9277 |
| [MoGe](docs/moge.md#english) | Microsoft's PyTorch monocular 3D geometry CLI and library (moge infer) estimating per-pixel depth, surface normals, and camera FOV from one photo with GLB/PLY export. | Images, audio and video | 3331 |
| [MoneyPrinterTurbo](docs/moneyprinterturbo.md#english) | Python short-video automation pipeline (WebUI, REST API, CLI, and Docker) turning topics or scripts into TTS voiceovers, subtitles, matched footage, and MP4 videos. | Images, audio and video | 144052 |
| [monster-mash](docs/monster-mash.md#english) | Inflate sketches into deformable 3D characters and preview animated motion. | Images, audio and video | 1335 |
| [MOSS-TTS](docs/moss-tts.md#english) | Multilingual long-form text-to-speech toolkit (31 languages) with pinyin/IPA pronunciation and duration controls, supporting local GGUF + ONNX inference via llama.cpp. | Images, audio and video | 4495 |
| [MOSS-TTS-Nano](docs/moss-tts-nano.md#english) | Lightweight 20-language text-to-speech CLI and local server (moss-tts-nano) running on CPU via ONNX for Chinese/multilingual WAV voiceovers and authorized voice cloning. | Images, audio and video | 4823 |
| [Motion](docs/motion.md#english) | MIT-licensed hybrid web animation library for JavaScript, React (motion/react), and Vue (motion-v) supporting springs, gestures, layout transitions, scroll timelines, npx motion-ai skill, and MCP docs search. | Images, audio and video | 37804 |
| [Motion Canvas](docs/motion-canvas.md#english) | Open-source TypeScript generator-based 2D vector programmatic animation library and real-time Vite editor for audio-synced motion graphics and explainer videos. | Images, audio and video | 21637 |
| [Motion Design Skill](docs/motion-design-skill.md#english) | LottieFiles' open-source Agent Skill guiding coding agents on easing curves, staggered entrances, pacing, and micro-interactions across CSS, GSAP, and Lottie. | Images, audio and video | 5009 |
| [motion-skills](docs/motion-skills.md#english) | Open-source motion-graphics skill suite and npx iart-motion preview studio enabling coding agents to produce explainers, animated charts, and Remotion videos. | Images, audio and video | 3685 |
| [motionbricks](docs/motionbricks.md#english) | Fill in motion between target poses to animate characters and robots continuously. | Images, audio and video | 2112 |
| [MoviePy](docs/moviepy.md#english) | FFmpeg-backed Python library for programmatic video editing, compositing, titles, subtitles, and voiceover/audio-video merging via the v2 API. | Images, audio and video | 15417 |
| [MovieRoll](docs/movieroll.md#english) | Generate long videos through rolling inference with quantization and decoding modes for different memory budgets. | Images, audio and video | 1134 |
| [MPFB](docs/mpfb2.md#english) | Blender 4.2+ add-on and Python operator (bpy.ops.mpfb.create_human) generating editable parametric 3D human base meshes with adjustable proportions and scene scale. | Images, audio and video | 1030 |
| [MyGo Music](docs/mygo-music.md#english) | Native Go desktop music player for macOS, Windows, and Linux supporting local audio playback, lyrics, catalog/podcast plugins, and on-device Qwen3-ASR podcast captioning. | Images, audio and video | 1408 |
| [NeonClipping](docs/neonclipping.md#english) | Find highlight clips in long videos or stream recordings, trim at sentence boundaries and export captioned vertical videos in batches. | Images, audio and video | 3911 |
| [Nerfstudio](docs/nerfstudio.md#english) | Modular Python framework and studio for end-to-end Neural Radiance Field (NeRF) 3D scene reconstruction, training, and novel-view synthesis with COLMAP parsing, Open3D/PyMeshLab geometry processing, a live web 3D viewer, and Docker/Pixi support. | Images, audio and video | 12426 |
| [neuroglancer](docs/neuroglancer.md#english) | View volumetric data in browsers and control slices and annotations from Python. | Images, audio and video | 1604 |
| [oboe](docs/oboe.md#english) | Create low-latency Android audio streams across API versions. | Images, audio and video | 4154 |
| [Open Generative AI](docs/open-generative-ai.md#english) | Self-hostable web and desktop multimodal studio for image/video generation, lip-sync, and node workflows via MuAPI cloud models or local sd.cpp and Wan2GP engines. | Images, audio and video | 35058 |
| [OpenCreator](docs/opencreator.md#english) | Electron desktop and web creative studio powered by Codex CLI, combining chat, skills, MCP tools, subtitle transcription/editing, and versioned image/video workflows. | Images, audio and video | 14380 |
| [OpenDesign](docs/open-design.md#english) | Agentic design studio (desktop app, web UI, and MCP server) extracting DESIGN.md rules from screenshots to generate and preview HTML/CSS prototypes, decks, and videos. | Images, audio and video | 113471 |
| [OpenMontage](docs/openmontage.md#english) | OpenMontage gives coding agents tools to turn prompts into scripts, animation, narration and edited video. Its Remotion CLI demo renders JSON scene descriptions to H.264 MP4. | Images, audio and video | 91919 |
| [OpenMotion](docs/openmotion.md#english) | Open-source agentic video studio, skill, and MCP service that codes editable video projects in HTML and Motion.md, reconstructs reference videos, and renders MP4s. | Images, audio and video | 16254 |
| [OpenUSD](docs/openusd.md#english) | Pixar's C++/Python Universal Scene Description (OpenUSD) SDK and CLI tools (usdcat, usdview) for composing, inspecting, flattening, and exchanging 3D scenes. | Images, audio and video | 7837 |
| [OpenVoice](docs/openvoice.md#english) | MIT-licensed instant voice cloning Python library (OpenVoice V1 and V2) supporting tone-color cloning, emotion/accent/rhythm control, zero-shot cross-lingual synthesis, and native EN/ES/FR/ZH/JA/KO speech. | Images, audio and video | 38515 |
| [p5.js](docs/p5-js.md#english) | Open-source JavaScript creative-coding library for 2D, WebGL, and WebGPU generative sketches via setup()/draw(), with saveGif() and headless browser video export. | Images, audio and video | 24609 |
| [PaddleClas](docs/paddleclas.md#english) | Train or fine-tune a flower classifier and predict a label for a single image. | Images, audio and video | 5869 |
| [PaddleX](docs/paddlex.md#english) | Load a named vision pipeline, run image recognition and export structured predictions. | Images, audio and video | 6325 |
| [Papercraft](docs/papercraft.md#english) | Agent Skill and Playwright/FFmpeg capture pipeline (xikhar/papercraft) for building and rendering animated 3D pop-up paper-folding scenes in Three.js or Canvas. | Images, audio and video | 5244 |
| [personaplex](docs/personaplex.md#english) | Condition full-duplex spoken dialogue on a persona and voice and save offline audio and text replies. | Images, audio and video | 12883 |
| [PhotoPrism](docs/photoprism.md#english) | Self-hosted Docker photo and video manager with Web UI, WebDAV, and a read-only MCP server for visual tagging, face recognition, EXIF/RAW indexing, and AI search. | Images, audio and video | 40456 |
| [Piper](docs/piper1-gpl.md#english) | Fast local ONNX neural text-to-speech CLI (python3 -m piper_tts) and Python API (PiperVoice) for offline multilingual WAV synthesis and line-by-line script export. | Images, audio and video | 6747 |
| [PixelDiT](docs/pixeldit.md#english) | Generate images directly in pixel space from text using resolution-specific configurations and checkpoints. | Images, audio and video | 1039 |
| [pixelfx](docs/pixelfx.md#english) | JavaScript library of 244 procedural pixel-art animations with a Node sprite-sheet exporter (Aseprite JSON + PNG) and Claude Code skill for game and canvas VFX. | Images, audio and video | 9876 |
| [Pocket TTS](docs/pocket-tts.md#english) | Kyutai's local CPU text-to-speech CLI (pocket-tts generate / serve) and Python SDK synthesizing offline WAV narration in 7 languages with authorized voice cloning. | Images, audio and video | 10737 |
| [Popost](docs/popost.md#english) | AI agent skill, TypeScript CLI, and local React/Vite canvas editor compatible with 20+ coding agents (including Codex and Claude Code) that remakes links from 10+ social platforms into editable videos and image carousels across 200+ templates. | Images, audio and video | 13326 |
| [Prism](docs/prism.md#english) | Use dynamic sparse attention in video diffusion to generate high-resolution clips from conditioning inputs. | Images, audio and video | 1327 |
| [PyAV](docs/pyav.md#english) | Pythonic FFmpeg library bindings supporting frame-accurate video encoding from NumPy/Pillow arrays, audio muxing, and animation export via av.open and add_stream. | Images, audio and video | 3363 |
| [PySceneDetect](docs/pyscenedetect.md#english) | Detect cuts in a video and return start and end timecodes through the Python API, or use the scenedetect CLI to split footage into shots and save sample frames. | Images, audio and video | 5942 |
| [Qwen-Image](docs/qwen-image.md#english) | Diffusers-compatible Python models and multi-GPU Gradio/API examples for text-to-image synthesis, accurate in-image text rendering, and multi-image instruction editing. | Images, audio and video | 8487 |
| [Qwen-Image-2.1](docs/qwen-image-2-1.md#english) | Generate an image from a prompt or edit a reference image using Qwen diffusion models. | Images, audio and video | 2412 |
| [Qwen-Image-Layered](docs/qwen-image-layered.md#english) | Split a single image into editable RGBA layers and recombine them after changes. | Images, audio and video | 2261 |
| [Qwen3-TTS](docs/qwen3-tts.md#english) | Local Python speech-synthesis SDK (qwen-tts) generating voiceovers in ten languages with preset speakers, prosody instructions, voice design, cloning, and batch WAV export. | Images, audio and video | 15474 |
| [RADIO](docs/radio.md#english) | Extract global and spatial representations at different resolutions for matching and downstream vision models. | Images, audio and video | 2023 |
| [rea-video](docs/rea-video.md#english) | Apache-2.0 video reverse-engineering CLI and Agent Skill (`rea-video`) performing shot-by-shot live/AI/code production forensics, audio stem separation, and remake planning into layered VIDEO.md and HTML/PDF reports. | Images, audio and video | 22865 |
| [React Three Fiber](docs/react-three-fiber.md#english) | Declarative React renderer for Three.js usable by coding agents inside React and Remotion to build frame-deterministic 3D product animations, particles, and lighting. | Images, audio and video | 34649 |
| [Real-ESRGAN](docs/real-esrgan.md#english) | PyTorch inference script and portable NCNN Vulkan CLI for batch restoring and upscaling low-resolution photos and anime assets with pretrained super-resolution models. | Images, audio and video | 38382 |
| [rembg](docs/rembg.md#english) | CLI, Python library, and HTTP service using ONNX segmentation models to batch-remove image backgrounds, watch folders, and export transparent PNGs or foreground masks. | Images, audio and video | 26376 |
| [Remotion](docs/remotion.md#english) | React and TypeScript programmatic video engine with Remotion Studio preview, CLI/server batch rendering, and official Agent Skills for coding-agent video production. | Images, audio and video | 73840 |
| [Remotion Agent Skills](docs/remotion-skills.md#english) | Use /remotion-create in a coding agent to arrange a brief or video clips into a React composition, add captions and export video, stills or an editable timeline with /remotion-render. | Images, audio and video | 10594 |
| [Revideo](docs/revideo.md#english) | TypeScript generator-based headless programmatic video rendering engine whose scenes can be generated by Claude or Codex and rendered via renderVideo(). | Images, audio and video | 4313 |
| [Rhubarb Lip Sync](docs/rhubarb-lip-sync.md#english) | Command-line C++ tool that analyzes voice recordings offline to generate 2D character lip-sync timelines across 6-9 standard mouth shapes in JSON, TSV, XML, and Moho/OpenToonz .dat formats, with integrations for After Effects, Spine, and Vegas Pro. | Images, audio and video | 2977 |
| [Sa2VA](docs/sa2va.md#english) | Locate objects described in text and produce pixel masks for images or video. | Images, audio and video | 1714 |
| [SALMONN](docs/salmonn.md#english) | Answer questions about recordings with a multimodal language model and process audio prompts in batches. | Images, audio and video | 1598 |
| [SAM 2 (Segment Anything Model 2)](docs/sam2.md#english) | Python library for promptable image and video segmentation. Generate masks from clicks or boxes, segment images automatically and track multiple objects with per-frame masks. | Images, audio and video | 20448 |
| [SAM 3](docs/sam3.md#english) | PyTorch image and video segmentation SDK returning instance masks, boxes, and multi-frame object tracking from open-vocabulary text concepts, points, boxes, or masks. | Images, audio and video | 12319 |
| [SAM 3D Objects](docs/sam-3d-objects.md#english) | PyTorch Python inference pipeline reconstructing 3D object shape, texture, pose, and multi-object layout from a single photo and masks, exporting PLY 3D Gaussian splats. | Images, audio and video | 7991 |
| [Sana](docs/sana.md#english) | Generate images from text with SANA and compare compositions across guidance scales and seeds. | Images, audio and video | 10101 |
| [Scarlet](docs/scarlet.md#english) | Edit interviews and talking-head videos with AI, trim pauses and retakes, then compare each cut with the original before exporting video or captions. | Images, audio and video | 2259 |
| [SCM](docs/scm.md#english) | Apple Silicon macOS desktop app indexing local photos, screenshots, and videos offline for visual search, OCR text matching, Whisper dialogue lookup, and scene jumps. | Images, audio and video | 529 |
| [SFX Kit](docs/sfx-kit.md#english) | Choose from 320 CC0 sound effects in 28 categories for transitions, animation and UI feedback. Use sync points and gain guidance to align effects with motion and narration. | Images, audio and video | 1098 |
| [sherpa-onnx](docs/sherpa-onnx.md#english) | Offline ONNX speech toolkit with Python/C++ SDKs and CLI scripts for local Mandarin and English TTS, speech recognition, speaker diarization, and forced alignment. | Images, audio and video | 16874 |
| [Shorts Studio Skills](docs/shorts-studio-skills.md#english) | Shorts Studio Skills gives Claude Code, Codex and Gemini CLI four skills for scripting vertical shorts, rendering 3D animation with Remotion and three.js, and exporting separate word-synced caption clips. | Images, audio and video | 1272 |
| [skia](docs/skia.md#english) | Draw primitives on a 2D canvas and compose images with paint styles. | Images, audio and video | 11130 |
| [Spectral.js](docs/spectral-js.md#english) | Simulate pigment mixing for paint tools, palettes and gradients. | Images, audio and video | 1394 |
| [Speech](docs/speech.md#english) | Transcribe recordings with pretrained models and reuse speech synthesis and training components. | Images, audio and video | 18887 |
| [Stickman Video Director](docs/stickman-video-director.md#english) | MIT-licensed AI agent skill for Claude Code, Codex, and compatible coding agents that turns prompts or scripts into animated stickman videos across 20+ styles with voiceover, captions, and sound effects. | Images, audio and video | 15487 |
| [Subvox](docs/subvox.md#english) | Experimental macOS desktop prototype testing whether AirPods head-motion telemetry can classify small-vocabulary silently mouthed words via dynamic time warping. | Images, audio and video | 838 |
| [SwarmUI](docs/swarmui.md#english) | Extensible local web UI and ComfyUI node-graph frontend for running image, video, and audio generative models, interactive image editing, and parameter-grid comparisons. | Images, audio and video | 4791 |
| [Sweety Handdraw Video](docs/sweety-handdraw-video.md#english) | Coding-agent skill and local Python/FFmpeg pipeline turning narrated scripts and storyboards into stroke-traced, color-filled hand-drawn MP4 videos and SRT subtitles. | Images, audio and video | 1218 |
| [swiftshader](docs/swiftshader.md#english) | Render Vulkan graphics on the CPU for machines without dedicated GPUs. | Images, audio and video | 2602 |
| [Synfig Studio](docs/synfig.md#english) | Open-source 2D vector and tweening animation studio and headless synfig CLI renderer turning XML .sif/.sifz scene files into PNG sequences, GIFs, and video. | Images, audio and video | 2582 |
| [tapnet](docs/tapnet.md#english) | Track selected video points and estimate positions and visibility across frames. | Images, audio and video | 2316 |
| [Teardown](docs/teardown.md#english) | Claude Code skill and Three.js/Playwright pipeline building interactive 3D mechanical explainers with exploded/section views, offline HTML bundles, and 60 fps MP4 capture. | Images, audio and video | 3534 |
| [tgfx](docs/tgfx.md#english) | Draw vector graphics and images on mobile GPUs and compare rendering backends in platform demos. | Images, audio and video | 1635 |
| [Three.js](docs/three-js.md#english) | JavaScript WebGL/WebGPU 3D graphics library for programmatic scenes, GLTF assets, camera animations, and shaders in interactive web apps or headless MP4 pipelines. | Images, audio and video | 122594 |
| [tinyasr](docs/tinyasr.md#english) | Zero-dependency Rust crate and C static library (with WebAssembly support) for offline on-device speech recognition across 75 languages using ~30-38 MiB INT4 Zipformer models, featuring streaming + second-pass decoding, Silero VAD, word timestamps, punctuation, and 78-language identification. | Images, audio and video | 7360 |
| [Tone.js](docs/tone-js.md#english) | MIT-licensed TypeScript Web Audio framework (`tone`) for browser-based interactive music, procedural sound effects, synthesizers, tempo-relative note scheduling, and DAW-style Transport orchestration. | Images, audio and video | 15209 |
| [TRELLIS](docs/trellis.md#english) | Generate structured 3D latents from one image and export meshes or Gaussian representations. | Images, audio and video | 14762 |
| [TRELLIS.2](docs/trellis-2.md#english) | Microsoft's 4B-parameter image-to-3D and shape-conditioned texturing model using O-Voxel sparse structured latents to generate arbitrary-topology 3D meshes with full PBR materials (base color, roughness, metallic, opacity) via Python scripts and web UI. | Images, audio and video | 14204 |
| [Turbo Kart Rally](docs/turbo-kart-rally.md#english) | Buildless WebGL2 Three.js browser kart-racing game demonstrating in-code procedural 3D geometry, textures, sound synthesis, drifting physics, and AI opponents. | Images, audio and video | 50 |
| [Two.js](docs/two-js.md#english) | Renderer-agnostic 2D vector drawing and animation JavaScript/TypeScript library unifying WebGL, Canvas2D, and SVG scenegraph rendering with sanitized SVG import and coding-agent prompt guidance. | Images, audio and video | 9251 |
| [unilm](docs/unilm.md#english) | Select a pretrained multimodal model and extract image and text features for cross-modal retrieval. | Images, audio and video | 22259 |
| [UniRig](docs/unirig.md#english) | Unified autoregressive 3D model rigging framework (SIGGRAPH 2025) that automatically predicts skeleton hierarchies and per-vertex skinning weights for human, animal, and general 3D meshes. | Images, audio and video | 3056 |
| [Unlimited-SVG](docs/unlimited-svg.md#english) | Trace raster images into editable SVG paths and compare vectorization results on benchmark images. | Images, audio and video | 6330 |
| [Upscayl](docs/upscayl.md#english) | A desktop tool that enlarges low-resolution images with AI super-resolution models, supporting batch processing and model selection. | Images, audio and video | 52784 |
| [vap](docs/vap.md#english) | Composite transparent video animations on the web and control playback using frame events. | Images, audio and video | 4188 |
| [VGGT](docs/vggt.md#english) | Feed-forward Visual Geometry Grounded Transformer (CVPR 2025) that infers camera intrinsics/extrinsics, depth maps, 3D point maps, and 3D point tracks from 1 to hundreds of views in seconds, with COLMAP export for NeRF/3DGS and Gradio/Viser demos. | Images, audio and video | 14873 |
| [VHS](docs/vhs.md#english) | Declarative CLI terminal demo recorder that turns plain-text .tape scripts into GIF, MP4, and WebM videos locally or via Docker. | Images, audio and video | 21669 |
| [VibeVoice](docs/vibevoice.md#english) | Transcribe long recordings and distinguish speakers in the transcript. | Images, audio and video | 57978 |
| [Video Shotcraft](docs/video-shotcraft.md#english) | Product-video agent skill and Remotion pipeline capturing real webpage assets into 124 shot-recipe timelines with Motion Workbench editing, MP4 export, and CapCut drafts. | Images, audio and video | 19790 |
| [video-use](docs/video-use.md#english) | Video editing skill for Claude Code and Codex that cuts fillers, retakes and pauses using word timestamps, then renders the edit list to a captioned MP4 with Python and FFmpeg. | Images, audio and video | 32896 |
| [Video2X](docs/video2x.md#english) | Windows and Linux CLI for GPU video upscaling and frame interpolation. Enlarge frames with Real-ESRGAN or Real-CUGAN, or use RIFE to produce higher-frame-rate video on Vulkan. | Images, audio and video | 23341 |
| [VideoLingo](docs/videolingo.md#english) | Streamlit and local HTTP API for word-level transcription of video and audio, subtitle segmentation, SRT translation and optional video dubbing. | Images, audio and video | 19876 |
| [vision_transformer](docs/vision-transformer.md#english) | Load vision transformers in a notebook and compare image classification predictions. | Images, audio and video | 12804 |
| [Voicebox](docs/voicebox.md#english) | MIT-licensed local AI voice studio with desktop/web apps, Docker support, and an OpenAI-compatible HTTP TTS API (`POST /v1/audio/speech`) for voice cloning, text-based voice design, dictation, and M4B/MP3 export. | Images, audio and video | 64079 |
| [VoiceMode](docs/voicemode.md#english) | Open-source MCP server and CLI for coding agents combining local offline Kokoro TTS and Whisper.cpp STT for interactive two-way voice conversations. | Images, audio and video | 1545 |
| [VoiceStudio](docs/voicestudio.md#english) | Local multi-engine voice desktop app, HTTP API, and MCP server for reference voice cloning, text-prompted voice design, transcription, batch audiobooks, and video dubbing. | Images, audio and video | 110994 |
| [VoxCPM](docs/voxcpm.md#english) | Open-source voxcpm CLI and Python SDK for 30-language 48 kHz voice design, reference voice cloning, batch narration with JSON word timestamps, and vLLM-Omni serving. | Images, audio and video | 44623 |
| [Wan2.2](docs/wan2-2.md#english) | PyTorch, Diffusers, and ComfyUI video-generation model suite supporting text-to-video, image-to-video (TI2V-5B), audio-driven speech-to-video, and character animation. | Images, audio and video | 18725 |
| [WeVisOne-VL](docs/wevisone-vl.md#english) | Locate objects with text queries and generate an alpha matte for a selected foreground. | Images, audio and video | 1455 |
| [Whisper](docs/whisper.md#english) | OpenAI MIT-licensed whisper CLI and Python SDK (load_model, transcribe) for local multilingual speech transcription, language detection, and translation into English. | Images, audio and video | 112864 |
| [whisper.cpp](docs/whisper-cpp.md#english) | MIT-licensed dependency-free C/C++ port of OpenAI Whisper on ggml offering `whisper-cli` and a C API (`whisper.h`) with integer quantization, VAD, and CPU, Apple Silicon Metal/Core ML, CUDA, ROCm, Vulkan, mobile, and Wasm inference. | Images, audio and video | 56579 |
| [WhisperX](docs/whisperx.md#english) | Python library and whisperx CLI extending Whisper with VAD batch transcription, phoneme forced alignment for word-level timestamps, speaker diarization, and subtitles. | Images, audio and video | 25405 |
| [wuffs](docs/wuffs.md#english) | Parse binary formats and decode compressed images into pixels. | Images, audio and video | 4932 |
| [xgplayer](docs/xgplayer.md#english) | Bind a video URL to an HTML5 player to preview generated clips and add streaming support. | Images, audio and video | 9323 |
| [YuE](docs/yue.md#english) | Staged Python song-generation SDK and creative Agent Skill producing vocals and accompaniment from editable melody and chord plans (Apache-2.0 YuE2 code; CC BY-NC weights). | Images, audio and video | 13534 |

</details>

<a id="included-productivity"></a>

<details>
<summary><strong>Documents and productivity</strong> · 65 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [Aerial TV](docs/aerial-tv.md#english) | Android TV home-screen launcher APK providing customizable app grids, folders, HDMI input shortcuts, aerial video screensavers, and phone remote config. | Documents and productivity | 12155 |
| [AirCursor](docs/aircursor.md#english) | Local macOS menu-bar desktop utility converting head-tracking motion from AirPods or Beats headphones into hands-free pointer movement, dwell clicks, and nod gestures. | Documents and productivity | 226 |
| [anarlog](docs/anarlog.md#english) | Local-first open-source AI meeting notepad with bot-free device audio capture, on-device transcription, local SQLite notes, and a CLI/MCP server for agents. | Documents and productivity | 13343 |
| [Anki Desktop](docs/anki.md#english) | Cross-platform desktop flashcard application implementing spaced-repetition review scheduling, multimedia card templates, extensible add-ons, and optional AnkiWeb sync. | Documents and productivity | 32834 |
| [Answer me with HTML](docs/answer-me-with-html.md#english) | An AI agent skill and local rendering CLI that turn Markdown answers into single-page HTML with diagrams, code and reader feedback. | Documents and productivity | 6390 |
| [Anthropic Skills](docs/anthropic-skills.md#english) | Anthropic’s agent-skill example repository; this entry focuses on the currently Apache-2.0-licensed Word, PDF, PowerPoint and spreadsheet skills and helper scripts. | Documents and productivity | 196194 |
| [arxiv-latex-cleaner](docs/arxiv-latex-cleaner.md#english) | Clean LaTeX projects and prepare smaller source bundles for arXiv submission. | Documents and productivity | 7213 |
| [best-skills](docs/best-skills.md#english) | `SKILL.md` coding-agent skill collection and helper scripts covering academic papers, Chinese patents, presentations, Draw.io/Excalidraw diagrams, and Office/PDF processing. | Documents and productivity | 3176 |
| [budoux](docs/budoux.md#english) | Predict phrase boundaries and improve line breaks in East Asian text. | Documents and productivity | 1829 |
| [CCBaga](docs/ccbaga.md#english) | Cross-platform desktop app and CLI tool managing restorable local Claude identity profiles, region settings, environment diagnostics, and an isolated companion Chromium browser. | Documents and productivity | 3618 |
| [cherry-markdown](docs/cherry-markdown.md#english) | Embed Markdown editing and live preview in a web app to review model-generated documents. | Documents and productivity | 4954 |
| [China Patent Disclosure Skill](docs/patent-disclosure-skill.md#english) | Agent Skill suite and Python helper scripts for drafting Chinese patent disclosures and applications, comparing claims, and exporting LaTeX math to Word OMML. | Documents and productivity | 13513 |
| [Chinese Independent Developer Directory](docs/chinese-independent-developer.md#english) | Curated Markdown directory cataloging websites, apps, programmer CLI tools, and indie games built by Chinese independent developers by date, author, and live maintenance status. | Documents and productivity | 62115 |
| [Cicada](docs/cicada.md#english) | Cross-platform desktop and Android app capturing system audio for live bilingual captions, in-call speech-to-speech interpreting, searchable transcripts, and meeting-note exports. | Documents and productivity | 2347 |
| [Clash Client Directory (clashbk)](docs/clash.md#english) | Curated Markdown reference directory indexing Clash-compatible proxy clients across desktop and mobile OSes with download links, tutorials, and historical repository backups. | Documents and productivity | 11389 |
| [Claude PowerPoint Skill](docs/claude-powerpoint-skill.md#english) | An AI coding-agent skill for building, linting and visually reviewing PowerPoint decks, with cross-platform PPTX generation and live PowerPoint automation on Windows. | Documents and productivity | 6 |
| [cn-math-taxonomy](docs/cn-math-taxonomy.md#english) | Offline-capable static PWA and JSON knowledge graph mapping Chinese K-12 school subjects, hard/soft prerequisites, curriculum standards, question banks, and adaptive diagnostics. | Documents and productivity | 8095 |
| [ColaMD](docs/colamd.md#english) | Cross-platform desktop Markdown editor application offering dual WYSIWYG and source views, live external file sync, document outlines, themes, and common format exports. | Documents and productivity | 1303 |
| [Docling](docs/docling.md#english) | Cross-platform Python SDK and CLI document parser extracting PDF layout, tables, formulas, code, scanned OCR, Office files, and audio ASR into Markdown, HTML, and JSON. | Documents and productivity | 70696 |
| [Echo Loop](docs/echo-loop.md#english) | Mobile app for iOS and Android structuring English listening and speaking practice around sentence playback, shadowing, retelling, flashcards, and AI explanations. | Documents and productivity | 4772 |
| [Filee](docs/filee.md#english) | Desktop and CLI file converter combining batch format conversion with local Ollama document translation, Whisper SRT transcription, and Vulkan AI image upscaling. | Documents and productivity | 28180 |
| [Frontend Slides](docs/frontend-slides.md#english) | Frontend Slides is a coding agent skill that turns a talk outline or PowerPoint deck into a fixed 16:9 HTML presentation with inline CSS and JavaScript. | Documents and productivity | 35286 |
| [GenOffice](docs/genoffice.md#english) | Cross-platform office suite with desktop UI, genoffice CLI, agent skill, and MCP server for editing, converting, and searching DOCX, XLSX, PPTX, PDF, Markdown, and HTML. | Documents and productivity | 12376 |
| [Goutoujunshi](docs/goutoujunshi.md#english) | Interpersonal communication agent skill analyzing narratives, chat screenshots, and exported logs by stage, reciprocity, and risk to draft replies and action options. | Documents and productivity | 9693 |
| [Guizang PPT Skill](docs/guizang-ppt-skill.md#english) | Agent skill and Node.js layout/contrast validators for generating single-file HTML slide decks in magazine or Swiss-grid styles with a synced browser presenter view. | Documents and productivity | 29911 |
| [Horizon](docs/horizon.md#english) | Multi-source tech and news aggregator with CLI (uv run horizon), MCP server, and agent skill that scores, deduplicates, and delivers bilingual Markdown daily briefings. | Documents and productivity | 14389 |
| [HowToCook](docs/howtocook.md#english) | Structured Chinese Markdown recipe corpus and kitchen handbook providing quantified ingredients, cookware prep notes, and deterministic step-by-step cooking procedures. | Documents and productivity | 103951 |
| [HowToGetAlong](docs/howtogetalong.md#english) | Structured Chinese interpersonal guide (10 chapters, 77 entries in Markdown/PDF) and agent skill for cooperation, requests, refusals, money boundaries, and conflict. | Documents and productivity | 2048 |
| [HowToLiveBetter](docs/howtolivebetter.md#english) | Chinese practical-life reference corpus (Markdown, PDF, EPUB, HTML, Anki) and life-decision-guide skill covering expenses, emergencies, health, social benefits, and law. | Documents and productivity | 75865 |
| [HowToLiveLonger](docs/howtolivelonger.md#english) | Longevity research digest (64 study summaries and data/evidence.json) paired with the howtolivelonger agent skill for source-cited diet, sleep, and exercise queries. | Documents and productivity | 36107 |
| [i-have-adhd](docs/i-have-adhd.md#english) | Prompt rule pack and multi-host coding-agent plugin (including OpenCode) that formats agent responses to lead with immediate actions and concise, scannable steps. | Documents and productivity | 61361 |
| [Investing for Beginners](docs/investing-for-beginners.md#english) | Structured Chinese financial glossary and beginner's guide covering valuation, order types, trading risks, US equities, options, crypto assets, and on-chain security. | Documents and productivity | 4539 |
| [Joplin](docs/joplin.md#english) | Cross-platform Markdown note and task app with desktop, mobile, CLI, and web-clipper clients, full-text search, encrypted sync, plugins, and MCP note-reading support. | Documents and productivity | 57204 |
| [KISS Translator](docs/kiss-translator.md#english) | Browser extension and userscript for bilingual web reading, selection translation, and YouTube subtitle summaries via translation APIs, cloud LLMs, or local WebGPU AI. | Documents and productivity | 13389 |
| [Knowledge Work Plugins](docs/knowledge-work-plugins.md#english) | Installable role-based plugins for Claude Cowork and Claude Code bundling agent skills, commands, references, and connectors for document, analytics, and ops workflows. | Documents and productivity | 36258 |
| [Logics-Parsing](docs/logics-parsing.md#english) | Parse images and multi-page PDFs into Markdown content, hierarchical outlines and raw labels. | Documents and productivity | 1459 |
| [Marketing Skills](docs/marketingskills.md#english) | Agent Skills pack and optional Node.js CLIs guiding AI agents through product positioning, copywriting, SEO, conversion audits, cold outreach, and directory listings. | Documents and productivity | 60867 |
| [MarkItDown](docs/markitdown.md#english) | Microsoft's Python CLI and SDK converting Office documents, PDFs, HTML, and media files into structured Markdown preserving headings, tables, lists, and links. | Documents and productivity | 195977 |
| [MarkText](docs/marktext.md#english) | Cross-platform desktop Markdown editor for macOS, Windows, and Linux featuring real-time live preview, code blocks, tables, math formulas, themes, and file search. | Documents and productivity | 64049 |
| [MiaoYan](docs/miaoyan.md#english) | Native Swift macOS Markdown notebook app for local files and folders with bidirectional links, math formulas, Mermaid diagrams, version history, and presentation mode. | Documents and productivity | 8781 |
| [MinerU](docs/mineru.md#english) | Multi-tier document parsing CLI (mineru parse), Python SDK, API, and Web UI converting complex PDFs, scans, Office files, and ebooks into page-referenced Markdown/JSON. | Documents and productivity | 83808 |
| [MonkeyAI](docs/monkeycode.md#english) | Turn spreadsheets and notes into slide decks in a shared AI workspace. Administrators control access to models, knowledge bases and MCP tools. | Documents and productivity | 5606 |
| [NewsNow](docs/newsnow.md#english) | Self-hostable real-time news aggregator web app and stdio MCP server (newsnow-mcp-server) supplying trending headlines and source links across tech and finance feeds. | Documents and productivity | 22489 |
| [OpenLogi](docs/openlogi.md#english) | Native Rust cross-platform desktop utility configuring Logitech mice, keyboards, and webcams over HID++/UVC, including buttons, DPI, scrolling, and cross-PC Flow. | Documents and productivity | 25783 |
| [OpenWhispr](docs/openwhispr.md#english) | Cross-platform desktop dictation and meeting-transcription app inserting local Whisper speech recognition at the cursor, with speaker diarization and AI notes. | Documents and productivity | 11669 |
| [PaddleOCR](docs/paddleocr.md#english) | Multilingual Python OCR and document-parsing toolkit (PaddleOCR / PP-StructureV3) extracting text, tables, formulas, and layouts from scans into Markdown or JSON. | Documents and productivity | 92809 |
| [PaperOrchestra](docs/paper-orchestra.md#english) | Google Research's multi-agent Python CLI (paper_writing_cli.py) turning ideas and experiment logs into submission-ready LaTeX papers with citations and plots. | Documents and productivity | 3837 |
| [PlayCover](docs/playcover.md#english) | Native Apple Silicon macOS 12+ desktop utility wrapping compatible ARM64 iOS applications to run on Mac with touch-to-keyboard, mouse, gamepad, and resolution controls. | Documents and productivity | 12156 |
| [PowerToys](docs/powertoys.md#english) | Extract text from screen regions and supply editable input to document and agent workflows. | Documents and productivity | 143273 |
| [PPT Master](docs/ppt-master.md#english) | Agent Skill (skills/ppt-master) and Python pipeline converting documents or web pages into SVG slide designs and exporting editable native PowerPoint (.pptx) decks. | Documents and productivity | 77626 |
| [Prosyo GTM Skills](docs/gtm-skill.md#english) | Agent Skills pack for go-to-market teams covering prospect research, source-grounded cold-email drafting, follow-ups, deliverability checks, and interview synthesis. | Documents and productivity | 12 |
| [Read Frog](docs/read-frog.md#english) | Chrome, Edge, and Firefox language-learning browser extension combining webpage and video-subtitle translation, custom AI text actions, and FSRS spaced vocabulary review. | Documents and productivity | 10456 |
| [Tendedero](docs/tendedero.md#english) | macOS 14+ top-of-screen desktop shelf app for staging screenshots, copied text, Markdown notes, and links with markup, pinning, and multi-item drag-and-drop. | Documents and productivity | 3263 |
| [Tolaria](docs/tolaria.md#english) | Manage knowledge bases as Markdown files and Git repositories, with a desktop AI panel and MCP integration for models and coding agents to search, discuss or edit notes. | Documents and productivity | 20559 |
| [TrendRadar](docs/trendradar.md#english) | Python/Docker news ranking and RSS aggregator with an MCP server, tracking topic rank trends with AI filtering, translation, and Feishu/Telegram/email briefings. | Documents and productivity | 63753 |
| [Unlimited-OCR](docs/unlimited-ocr.md#english) | Transcribe scanned pages and process long documents in page windows to produce continuous text. | Documents and productivity | 33936 |
| [Unstructured](docs/unstructured.md#english) | Python library and Docker toolkit that automatically detects file types and partitions PDFs, Office documents, HTML, and images into structured elements for RAG pipelines. | Documents and productivity | 15755 |
| [Up](docs/up.md#english) | Bilingual open-content handbook (Markdown, EPUB, PDF) with diagnostic worksheets and review templates for English mastery, AI-assisted study, and project-based learning. | Documents and productivity | 70565 |
| [VNote](docs/vnote.md#english) | Cross-platform Qt desktop note manager for local notebook directories, providing Markdown editing and preview, live Typst PDF rendering, native mind maps, and PDF reading. | Documents and productivity | 13048 |
| [Window Sweaters](docs/window-sweaters.md#english) | macOS desktop utility that renders knitted-style borders around application windows with per-app color themes, app exclusions, and active-window visual distinction. | Documents and productivity | 1495 |
| [Word Atlas](docs/word-atlas.md#english) | WebGL2 browser vocabulary-learning web app presenting word definitions, examples, British and American audio pronunciations, illustrations, and local FSRS spaced review. | Documents and productivity | 4915 |
| [Yank Note](docs/yank-note.md#english) | Cross-platform Monaco-based desktop Markdown editor storing plain local files with diagrams, KaTeX math, version history, executable code blocks, plugins, and optional AI. | Documents and productivity | 6784 |
| [YiShu5 Agent Skills](docs/yishu5-claude-skills.md#english) | A collection of AI agent workflows for Chinese office work and content creation, covering meeting notes, work reports, presentations, writing and WeChat publishing. | Documents and productivity | 130 |
| [Yogurt](docs/yogurt.md#english) | Local desktop meeting recorder capturing mic and system audio offline to produce transcripts, Markdown notes, source-cited cross-meeting Q&A, and optional MCP read access. | Documents and productivity | 1788 |
| [Zettlr](docs/zettlr.md#english) | Cross-platform desktop Markdown editor for academic research and Zettelkasten notes, featuring bibliography citations, linked notes, Mermaid diagrams, and multi-format export. | Documents and productivity | 13922 |

</details>

<a id="included-automation"></a>

<details>
<summary><strong>Automation</strong> · 50 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [Activepieces](docs/activepieces.md#english) | Self-hosted or cloud visual AI workflow automation platform with TypeScript integration pieces exposed as MCP tools, branching, retries, and human approvals. | Automation | 25581 |
| [Agent Autoloop](docs/agent-autoloop.md#english) | Local event-driven daemon and CLI scheduler that dispatches cron, GitHub, and HTTP tasks to CLI coding agents with Feishu/human approval cards and retries. | Automation | 5427 |
| [agent-desktop](docs/agent-desktop.md#english) | Cross-platform CLI and MCP server exposing OS accessibility window/control trees as referenced JSON snapshots so AI agents can click, type, and capture screens. | Automation | 24668 |
| [agentes.chat](docs/agentes-chat.md#english) | Self-hosted web and desktop team-chat workspace where humans and AI agents collaborate in channels/DMs with per-agent models, budgets, routines, approvals, and MCP. | Automation | 1597 |
| [artemis](docs/artemis.md#english) | Translate natural language into phone actions and run cross-app Android tests. | Automation | 19928 |
| [AWS MCP Servers](docs/mcp.md#english) | Connect agents to AWS documentation tools and retrieve service guidance. | Automation | 10085 |
| [AX](docs/google-ax.md#english) | Kubernetes-based declarative CLI and orchestrator for provisioning code workspaces, configuring model profiles, and running or debugging sandboxed AI agent tasks. | Automation | 14733 |
| [azure-devops-mcp](docs/azure-devops-mcp.md#english) | Expose Azure DevOps work items and repositories to agents for project queries. | Automation | 2128 |
| [Browser Use](docs/browser-use.md#english) | Python SDK, CLI, and hosted Agent API enabling LLMs to automate real web workflows across local or cloud browsers via a persistent Python REPL and Chrome DevTools Protocol. | Automation | 121292 |
| [BrowserSkill](docs/browserskill.md#english) | Inspect page structure in an authorized browser session, list interactive elements and capture screenshots for an agent. | Automation | 11286 |
| [cc-connect](docs/cc-connect.md#english) | Go CLI daemon (`cc-connect`) and web config UI bridging local coding agents (Claude Code, Codex, Cursor, ACP) to Feishu, DingTalk, Slack, Telegram, and Discord with cron and files. | Automation | 16376 |
| [Chrome DevTools MCP](docs/chrome-devtools-mcp.md#english) | Official MCP server, standalone CLI, and agent skills enabling AI coding agents to automate Chrome, inspect live DOM/network/console DevTools state, and analyze performance traces. | Automation | 57952 |
| [compileflow](docs/compileflow.md#english) | Run dependent workflows from the CLI and compare pricing rule outcomes as inputs change. | Automation | 1995 |
| [Composio](docs/composio.md#english) | Composio connects agents to external apps through Python and TypeScript SDKs, a CLI and hosted MCP. Agents discover tools and perform authorized actions in user-specific sessions. | Automation | 31823 |
| [Cua (MIT Desktop Automation Components)](docs/cua-mit-components.md#english) | MIT-licensed Python SDK, CLI, cross-platform OS Driver, and Apple Silicon Lume VM manager from Cua for AI agent screenshots, mouse/keyboard control, and virtual desktops. | Automation | 32442 |
| [CUAWright](docs/cuawright.md#english) | Translate web tasks into Playwright scripts and reuse verified browser steps. | Automation | 6137 |
| [ESP32 iPhone Agent](docs/esp32-iphone-agent.md#english) | Hardware-assisted iOS automation stack combining ESP32-S3 USB firmware, an iPhone app, and screen vision so AI agents can inspect and operate a physical iPhone. | Automation | 5022 |
| [flowgram.ai](docs/flowgram-ai.md#english) | Build visual workflow editors with nodes, ports and edges to represent agent tool calls. | Automation | 8664 |
| [Freefall](docs/freefall.md#english) | Voice-and-screen agent for Apple Silicon macOS exposing a freefall mcp server and CLI so coding agents can stream screen changes, click UIs, and verify app behavior. | Automation | 24111 |
| [Google MCP](docs/google-mcp.md#english) | Connect remote MCP services in ADK and combine Maps and BigQuery results. | Automation | 4811 |
| [LoopForge](docs/loopforge.md#english) | Self-hosted web, Docker, and HTTP/MCP platform orchestrating coding agents (Codex, Claude Code, CodeBuddy) through visual SOPs, sandboxes, and human approval gates. | Automation | 3731 |
| [MagenticLite](docs/magentic-ui.md#english) | Run browser and file tasks with MagenticLite and review execution in an interactive interface. | Automation | 10147 |
| [Maitian](docs/mdldm-maitian.md#english) | Agent-driven creator publishing workstation combining a coding-agent skill, Node.js hub CLI, and Chrome extension to draft copy, autofill video uploads, and track stats. | Automation | 2398 |
| [Microsoft MCP Servers](docs/microsoft-mcp.md#english) | Connect Microsoft MCP servers and query Azure resources through agent tools. | Automation | 3966 |
| [Mobile MCP](docs/mobile-mcp.md#english) | Node.js MCP server letting AI agents inspect accessibility trees and screenshots, tap controls, and enter text across Android and iOS simulators and real devices. | Automation | 10616 |
| [MoveIt 2](docs/moveit2.md#english) | ROS 2 robotic manipulation framework (move_group) combining kinematics solvers, joint constraints, and 3D collision checking to plan and preview arm trajectories in RViz. | Automation | 2189 |
| [n8n](docs/n8n.md#english) | Self-hostable visual workflow and AI agent automation platform (Docker and Web UI) connecting business APIs, LLMs, custom JS/Python code nodes, and human approval steps. | Automation | 210807 |
| [Nav2](docs/nav2.md#english) | ROS 2 mobile robot navigation framework (Navigation2 / NavigateToPose) coordinating costmaps, global/local path planners, obstacle avoidance, and behavior-tree recovery. | Automation | 5275 |
| [NOCA](docs/noca.md#english) | NVIDIA's experimental Go CLI and OpenShell-sandboxed computer-use agent toolkit operating isolated desktop, browser, and terminal targets with approvals and audit logs. | Automation | 7794 |
| [ODrive](docs/odrive.md#english) | Open-source firmware build tree and host interface generator for legacy ODrive v3.x brushless motor controllers, compiling Arm ELF binaries and Python/CAN definitions. | Automation | 3909 |
| [OmniParser](docs/omniparser.md#english) | Parse desktop screenshots and label interactive regions with icon descriptions. | Automation | 25717 |
| [OpenCLI](docs/opencli.md#english) | Browser-automation CLI (opencli), Chrome bridge extension, and Agent Skills turning a logged-in Chrome session into deterministic JSON commands across 170+ websites. | Automation | 32854 |
| [page-agent](docs/page-agent.md#english) | Translate natural language into DOM actions to operate a web interface through conversation. | Automation | 29834 |
| [pg_durable](docs/pg-durable.md#english) | Start durable workflows inside PostgreSQL and persist SQL step progress. | Automation | 2883 |
| [PhoneBox](docs/phonebox.md#english) | Desktop host and Android touch-console app displaying PC metrics, local Claude Code/Codex session status and quotas, shortcut decks, and mobile permission approvals. | Automation | 2004 |
| [playwright](docs/playwright.md#english) | Run end-to-end tests across browsers and capture assertions and screenshots. | Automation | 103873 |
| [Playwright MCP](docs/playwright-mcp.md#english) | Microsoft's Node.js and Docker MCP server (@playwright/mcp) giving AI agents Playwright browser navigation, accessibility-tree snapshots, clicking, and form-input tools. | Automation | 39780 |
| [playwright-cli](docs/playwright-cli.md#english) | Drive a browser from coding agents and interact with elements through page snapshots. | Automation | 16287 |
| [playwright-dotnet](docs/playwright-dotnet.md#english) | Control Chromium, Firefox and WebKit through .NET and test browser behavior. | Automation | 3048 |
| [playwright-java](docs/playwright-java.md#english) | Control browsers in Java and verify page interactions across engines. | Automation | 1581 |
| [playwright-python](docs/playwright-python.md#english) | Launch browsers through the Python sync API and automate page interactions and assertions. | Automation | 15212 |
| [powerbi-modeling-mcp](docs/powerbi-modeling-mcp.md#english) | Connect agents to Power BI semantic models and inspect model definitions. | Automation | 1356 |
| [PX4 Autopilot](docs/px4-autopilot.md#english) | Open-source flight-control autopilot stack with uORB messaging, DDS-to-ROS 2 connectivity, flight telemetry logging, and make px4_sitl Gazebo vehicle simulation. | Automation | 13361 |
| [Reason Network](docs/reason-network.md#english) | Background daemon and MCP bridge connecting Claude Code, Codex, Cursor, and Gemini CLI sessions across teammates, devices, and repositories over P2P or encrypted relays. | Automation | 1748 |
| [ros2_control](docs/ros2-control.md#english) | ROS 2 real-time robot control framework, C++ hardware-interface plugins, and ros2 control CLI for loading, switching, and inspecting joint state and command controllers. | Automation | 1111 |
| [RTAB-Map](docs/rtabmap.md#english) | Real-Time Appearance-Based Mapping (RTAB-Map) C++ SLAM library, standalone desktop GUI, and CLI tools for loop-closure detection and 3D mapping across desktop, mobile, Docker, and ROS 2. | Automation | 4190 |
| [Stagehand](docs/stagehand.md#english) | Browser-automation framework providing TypeScript, Python, and Go SDKs (act, observe, extract) plus a local browse CLI for agent web control and structured extraction. | Automation | 26077 |
| [UFO](docs/ufo.md#english) | Coordinate desktop agents across applications and select actions from screen state. | Automation | 10274 |
| [work-iq](docs/work-iq.md#english) | Query workplace context through CLI or MCP and summarize authorized organizational information. | Automation | 1092 |
| [XiaoZhi ESP32](docs/xiaozhi-esp32.md#english) | ESP-IDF C++ voice-assistant firmware for ESP32 boards featuring offline wake words, Opus WebSocket/MQTT audio transport, camera input, and on-device MCP GPIO control. | Automation | 33330 |

</details>

<a id="included-operations"></a>

<details>
<summary><strong>Deployment and operations</strong> · 43 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [1Panel](docs/1panel.md#english) | Web-based Linux server management panel for Docker containers, databases, websites, SSL certificates, GPU monitoring, and local vLLM model services. | Deployment and operations | 37458 |
| [3FS (Fire-Flyer File System)](docs/3fs.md#english) | A high-performance distributed file system for AI training and inference, covering data preparation, dataloaders, parallel checkpointing, and inference KVCache storage. | Deployment and operations | 12221 |
| [android-emulator-container-scripts](docs/android-emulator-container-scripts.md#english) | Start Android emulators in containers and provision isolated mobile test environments. | Deployment and operations | 2123 |
| [Anthropic Sandbox Runtime](docs/anthropic-sandbox-runtime.md#english) | CLI wrapper (`srt`) and TypeScript library applying OS-level filesystem path and network domain restrictions (`sandbox-exec`/`bubblewrap`) to agents, MCP servers, and commands. | Deployment and operations | 7155 |
| [Arize Phoenix](docs/phoenix.md#english) | Self-hostable OpenTelemetry AI observability and eval platform (Python SDK, Web UI, Docker, and MCP) for tracing LLM/RAG/tool calls, dataset evals, and prompts. | Deployment and operations | 12325 |
| [arthas](docs/arthas.md#english) | Attach to a running JVM to inspect threads and memory and diagnose Java inference gateway performance. | Deployment and operations | 37668 |
| [aspire](docs/microsoft-aspire.md#english) | Describe application dependencies in code and observe running services. | Deployment and operations | 6503 |
| [AWS CLI](docs/aws-cli.md#english) | Call AWS services from the terminal and project S3 keys and sizes with query expressions. | Deployment and operations | 17438 |
| [AWS SAM CLI](docs/aws-sam-cli.md#english) | Build serverless projects and debug Lambda packages locally. | Deployment and operations | 6734 |
| [aws-cdk](docs/aws-cdk.md#english) | Define cloud resources in TypeScript and synthesize CloudFormation templates for review. | Deployment and operations | 13030 |
| [cadvisor](docs/cadvisor.md#english) | Collect container CPU and memory usage and inspect local resource trends. | Deployment and operations | 19627 |
| [Clash Verge Rev](docs/clash-verge-rev.md#english) | Cross-platform Tauri desktop GUI proxy client built around Mihomo (Clash.Meta) with profile merge/script editing, visual routing rules, system proxy, TUN mode, and WebDAV sync. | Deployment and operations | 158520 |
| [Claude Cage](docs/claude-cage.md#english) | Desktop VM and SSH workbench for Claude Code managing isolated guest terminals/browsers, shared project folders, dedicated proxy egress health checks, and mobile session approvals. | Deployment and operations | 6137 |
| [CleanYourTV](docs/cleanyourtv.md#english) | ADB backup/restore script toolkit and lightweight native Android TV/Google TV home launcher for reversibly disabling preinstalled bloatware packages and customizing TV themes. | Deployment and operations | 58509 |
| [Cloudflare Workers SDK](docs/workers-sdk.md#english) | Run a local Cloudflare Workers development server with Wrangler and test request handlers with Miniflare. | Deployment and operations | 4868 |
| [dcgm-exporter](docs/dcgm-exporter.md#english) | Expose GPU utilization and memory telemetry as Prometheus metrics for monitoring training workloads. | Deployment and operations | 1972 |
| [deepops](docs/deepops.md#english) | Provision Kubernetes or Slurm clusters for GPU training with reusable Ansible roles and configuration. | Deployment and operations | 1504 |
| [enroot](docs/enroot.md#english) | Import images and start user-space containers to reuse training dependencies and compute tools. | Deployment and operations | 1136 |
| [go-containerregistry](docs/go-containerregistry.md#english) | Retrieve image layers from registries and export local archives. | Deployment and operations | 4201 |
| [gpu-operator](docs/gpu-operator.md#english) | Coordinate GPU driver, runtime and device plugin deployments through a Kubernetes operator. | Deployment and operations | 3024 |
| [Helicone](docs/helicone.md#english) | Cloud or Docker-hosted LLM gateway and observability platform offering provider routing, fallbacks, agent session traces, prompt versioning, and cost/latency metrics. | Deployment and operations | 6286 |
| [JumpServer](docs/jumpserver.md#english) | Self-hosted Linux privileged access management and bastion platform unifying RBAC permissions, session recording, and auditing across SSH, RDP, Kubernetes, and databases. | Deployment and operations | 31970 |
| [k8s-device-plugin](docs/k8s-device-plugin.md#english) | Advertise GPU resources in Kubernetes and allocate devices to container workloads. | Deployment and operations | 3956 |
| [Langfuse](docs/langfuse.md#english) | Open-source AI observability platform (Docker Compose or Helm) for OpenTelemetry LLM and agent tracing, prompt versioning, dataset evaluation scorers, and cost tracking. | Deployment and operations | 37546 |
| [LangWatch](docs/langwatch.md#english) | Self-hosted AI observability and gateway platform recording agent and coding-assistant traces, running simulated multi-turn tests, and enforcing virtual-key budgets. | Deployment and operations | 5042 |
| [libnvidia-container](docs/libnvidia-container.md#english) | Configure NVIDIA devices and driver libraries for GPU workloads in Linux containers. | Deployment and operations | 1142 |
| [loongcollector](docs/loongcollector.md#english) | Collect logs, metrics and traces and forward filtered inference telemetry through plugins. | Deployment and operations | 2230 |
| [mountpoint-s3](docs/mountpoint-s3.md#english) | Mount S3 buckets at local paths and read training data through file operations. | Deployment and operations | 5827 |
| [NemoClaw](docs/nemoclaw.md#english) | Declare sandboxed agents, model endpoints and policies in YAML and preview deployment changes. | Deployment and operations | 23353 |
| [Netdata Agent](docs/netdata.md#english) | Real-time host, container, and application monitoring daemon (Netdata Agent) offering per-second metric collection, local storage, anomaly detection, and alerting. | Deployment and operations | 81435 |
| [nsjail](docs/nsjail.md#english) | Run isolated Linux processes and limit resource and filesystem access. | Deployment and operations | 4261 |
| [nvidia-container-toolkit](docs/nvidia-container-toolkit.md#english) | Integrate the NVIDIA runtime with container engines and preview configuration changes for GPU workloads. | Deployment and operations | 4698 |
| [Omarchy](docs/omarchy.md#english) | Preconfigured developer Linux distribution ISO bundling tiling and traditional desktop modes, terminal tooling, shortcuts, themes, disk encryption, and a management CLI. | Deployment and operations | 47063 |
| [OpenBao](docs/openbao.md#english) | Open-source secrets and key management server, HTTP API, and CLI providing encrypted secret storage, dynamic credentials, PKI certificates, leases, and revocation. | Deployment and operations | 9049 |
| [OpenSandbox](docs/open-sandbox.md#english) | Self-hosted Docker and Kubernetes sandbox runtime (opensandbox-server) exposing SDKs, CLI, and MCP tools for isolated AI agent command execution, file I/O, and browsers. | Deployment and operations | 17391 |
| [OpenShell](docs/openshell.md#english) | Run AI agents in sandboxes, restrict file access, network requests and credential use, and inspect logs for denied requests. | Deployment and operations | 22863 |
| [OpenSRE](docs/opensre.md#english) | Self-hostable AI SRE agent CLI (opensre ask) and Python API investigating CI/CD failures and alerts across 60+ integrations to isolate root causes and propose PR fixes. | Deployment and operations | 13853 |
| [Portkey AI Gateway](docs/gateway.md#english) | HTTP AI gateway deployable on Node.js, Docker, or Cloudflare that unifies multi-provider LLM APIs with load balancing, conditional routing, retries, and guardrails. | Deployment and operations | 13390 |
| [TelemetryCleaner](docs/telemetrycleaner.md#english) | Uses Shizuku to inspect Android carrier packages across user spaces and manage removal, restoration and disabling after failed uninstalls. | Deployment and operations | 807 |
| [Triton Inference Server](docs/server.md#english) | Production HTTP/gRPC and Docker inference server deploying TensorRT, PyTorch, ONNX, and Python models with dynamic batching, model ensembles, and runtime metrics. | Deployment and operations | 11146 |
| [wifit3](docs/wifit3.md#english) | Cross-platform CLI wireless auditing tool with a userspace USB adapter driver stack for multi-card capture, channel scanning, AP/client discovery, and packet inspection. | Deployment and operations | 3593 |
| [WindowsDeveloperConfig](docs/windowsdeveloperconfig.md#english) | Detect local hardware and configure matching PyTorch builds and optional model runtimes. | Deployment and operations | 3664 |
| [winget-cli](docs/winget-cli.md#english) | Find packages in configured sources and install Windows software from the command line. | Deployment and operations | 26782 |

</details>

<a id="included-data"></a>

<details>
<summary><strong>Data processing</strong> · 103 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [AI Berkshire](docs/ai-berkshire.md#english) | Claude Code slash commands and Codex skill suite for multi-perspective equity research, primary financial-statement analysis, intrinsic/DCF/SOTP valuation, and thesis tracking. | Data processing | 17140 |
| [aistore](docs/aistore.md#english) | Store training data as objects and shards and retrieve files, archive members or byte ranges by key. | Data processing | 1989 |
| [AliSQL](docs/alisql.md#english) | Index embedding columns with HNSW and retrieve neighbors by cosine or Euclidean distance in SQL. | Data processing | 5996 |
| [amazon-redshift-utils](docs/amazon-redshift-utils.md#english) | Query Redshift diagnostic views and analyze warehouse performance. | Data processing | 2801 |
| [auto-ontology](docs/auto-ontology.md#english) | Link tables, columns and business terms in a semantic graph to turn questions into SQL and query results. | Data processing | 21176 |
| [automatic-graph-layout](docs/automatic-graph-layout.md#english) | Compute node positions and route edges to lay out relationship graphs. | Data processing | 1503 |
| [AWS Open Data Registry](docs/open-data-registry.md#english) | Locate public datasets from YAML metadata and extract access paths and instructions. | Data processing | 1854 |
| [aws-icons-for-plantuml](docs/aws-icons-for-plantuml.md#english) | Reference AWS resource macros in PlantUML and generate versioned architecture diagrams. | Data processing | 1057 |
| [aws-sdk-pandas](docs/aws-sdk-pandas.md#english) | Transfer pandas data to and from S3 Parquet datasets and query with Athena. | Data processing | 4128 |
| [bf-tree](docs/bf-tree.md#english) | Embed a concurrent B-tree and serve key-value datasets larger than memory. | Data processing | 1095 |
| [brotli](docs/brotli.md#english) | Compress and restore files with Brotli for smaller transfers. | Data processing | 15262 |
| [Chroma](docs/chroma.md#english) | Open-source vector retrieval database with Python and JS/TS SDKs (embedded or client-server HTTP) for collection storage, automatic embeddings, semantic search, and metadata filters. | Data processing | 29704 |
| [clarity](docs/clarity.md#english) | Capture DOM mutations and analyze user interactions on web pages. | Data processing | 2832 |
| [Claude for Financial Services](docs/financial-services.md#english) | Claude plugins, agent skills, data connectors, and Office add-in deployment scripts for financial research, valuation modeling, meeting prep, and reconciliation. | Data processing | 41340 |
| [Claude SEO](docs/claude-seo.md#english) | Claude Code plugin and `/seo` slash-command suite with Python and browser scripts auditing crawlability, sitemaps, page performance, Schema.org markup, and AI-search readiness. | Data processing | 30107 |
| [clusterdata](docs/clusterdata.md#english) | Analyze anonymized inference traces to compare GPU allocation for online services and offline jobs. | Data processing | 2303 |
| [communitynotes](docs/communitynotes.md#english) | Recompute Community Notes scores from notes, ratings and contributor data to study ranking behavior. | Data processing | 1906 |
| [Crawl4AI](docs/crawl4ai.md#english) | Python SDK, CLI (`crawl4ai-setup`), and self-hosted Docker or cloud HTTP API crawling webpages via headless browsers into LLM-ready Markdown and structured JSON extractions. | Data processing | 87470 |
| [cudf](docs/cudf.md#english) | Clean and aggregate tabular data on GPUs and accelerate existing pandas scripts through a compatibility layer. | Data processing | 9847 |
| [cudf-spark](docs/cudf-spark.md#english) | Offload supported Spark SQL operations to GPUs for tabular training data preparation. | Data processing | 1026 |
| [cuml](docs/cuml.md#english) | Cluster feature vectors on GPUs with DBSCAN and retrieve a label for each sample. | Data processing | 5346 |
| [cuopt](docs/cuopt.md#english) | Model variables, constraints and objectives and retrieve solutions to linear or mixed-integer programs. | Data processing | 1227 |
| [Curator](docs/curator.md#english) | Compose repeatable pipelines to load, filter, deduplicate and export model training corpora. | Data processing | 1979 |
| [DALI](docs/dali.md#english) | Decode, crop and normalize training images into batches of tensors and labels. | Data processing | 5817 |
| [data-formulator](docs/data-formulator.md#english) | Describe an analysis goal and transform tables into interactive charts. | Data processing | 17854 |
| [DataDesigner](docs/datadesigner.md#english) | Define columns, samplers and model generation rules for synthetic datasets and preview sample records. | Data processing | 2491 |
| [Datasets](docs/datasets.md#english) | Hugging Face Python library (`datasets`) backed by Apache Arrow for loading, mapping, caching, and streaming (`IterableDataset`) text, audio, image, and agent-trace datasets. | Data processing | 22151 |
| [DataX](docs/datax.md#english) | Transfer batches between heterogeneous sources to prepare training and analytics tables. | Data processing | 17432 |
| [deequ](docs/deequ.md#english) | Declare completeness and uniqueness constraints and verify Spark dataset quality. | Data processing | 3675 |
| [diagram-as-code](docs/diagram-as-code.md#english) | Render AWS architecture diagrams from YAML and export PNG images. | Data processing | 1602 |
| [differential-privacy](docs/differential-privacy.md#english) | Run differentially private aggregates and return noisy statistics. | Data processing | 3387 |
| [DiskANN](docs/diskann.md#english) | Embed vector indexes in storage systems and run filtered neighbor searches. | Data processing | 1990 |
| [earth2studio](docs/earth2studio.md#english) | Run a weather model from initial conditions, store forecasts in Zarr and plot a temperature field. | Data processing | 1303 |
| [earthengine-api](docs/earthengine-api.md#english) | Filter remote sensing imagery and compute regional statistics in Earth Engine. | Data processing | 3524 |
| [Elasticsearch](docs/elasticsearch.md#english) | Distributed search, analytics, and vector database engine with REST APIs and Docker deployment for full-text search, vector similarity, observability, and RAG. | Data processing | 79257 |
| [Faiss](docs/faiss.md#english) | C++ library and Python SDK for dense-vector similarity search and clustering with exact and ANN indexes, vector compression, L2/cosine metrics, and CPU/GPU execution. | Data processing | 41767 |
| [FASTER](docs/faster.md#english) | Embed concurrent key-value caches and persistent logs to retrieve application state. | Data processing | 6638 |
| [fhir-server](docs/fhir-server.md#english) | Ingest and query structured health records through standardized FHIR interfaces. | Data processing | 1408 |
| [FiftyOne](docs/fiftyone.md#english) | Python SDK and visual app (fo.launch_app()) for curating image and video datasets, running CLIP similarity search, inspecting frame views, and evaluating CV models. | Data processing | 11315 |
| [Firecrawl](docs/firecrawl.md#english) | Web search, scraping, crawling, and document-parsing API with Python, Node.js, and Go SDKs that turns webpages into clean Markdown, structured JSON, and screenshots. | Data processing | 202520 |
| [flint-chart](docs/flint-chart.md#english) | Specify charts with structured agent output and render interactive data views. | Data processing | 4676 |
| [garnet](docs/garnet.md#english) | Access a remote cache over RESP and manage keys and shards. | Data processing | 12149 |
| [gctoolkit](docs/gctoolkit.md#english) | Parse JVM garbage collection logs and extract events and pause metrics. | Data processing | 1296 |
| [GlobalMLBuildingFootprints](docs/globalmlbuildingfootprints.md#english) | Load regional building footprints derived from satellite images and inspect height estimates. | Data processing | 2056 |
| [Google Research (ScaNN)](docs/google-research.md#english) | Use the ScaNN module in Google Research for large-scale similarity search. | Data processing | 39964 |
| [googlesql](docs/googlesql.md#english) | Analyze SQL statements and test queries in a local interface. | Data processing | 2653 |
| [havenask](docs/havenask.md#english) | Index Markdown and PDF documents for a retrieval-backed chat endpoint that returns answers and source files. | Data processing | 1851 |
| [Hiring Without Whiteboards](docs/hiring-without-whiteboards.md#english) | Find companies and teams by location and practical interview formats such as pair programming and take-home projects. | Data processing | 54967 |
| [LanceDB](docs/lancedb.md#english) | Embedded vector and multimodal database on the Lance columnar format with Python, TypeScript, and Rust SDKs for vector search, full-text search, SQL, and versioning. | Data processing | 11913 |
| [langextract](docs/langextract.md#english) | Extract structured records from text and trace values back to source spans. | Data processing | 40139 |
| [leveldb](docs/leveldb.md#english) | Persist ordered key-value pairs and retrieve or delete records by key. | Data processing | 39645 |
| [librealsense](docs/librealsense.md#english) | Cross-platform RealSense SDK with C++ APIs and pyrealsense2 Python bindings for streaming RGB-D color and Z16 depth frames, querying calibration, and 3D vision/robotics. | Data processing | 9152 |
| [magika](docs/magika.md#english) | Classify files from their contents and select parsers for ingestion. | Data processing | 19161 |
| [mangle](docs/mangle.md#english) | Join facts across sources and derive relationships with recursive logic queries. | Data processing | 3007 |
| [MarS](docs/mars.md#english) | Simulate market order sequences and examine stylized facts in statistical reports. | Data processing | 1909 |
| [meridian](docs/meridian.md#english) | Fit marketing mix models and compare channel contributions and budget scenarios. | Data processing | 2318 |
| [Milvus](docs/milvus.md#english) | Open-source vector database (Lite, standalone, and distributed modes with PyMilvus SDK) supporting dense/sparse vector indexing, metadata filters, and hybrid RAG search. | Data processing | 46677 |
| [MMKV](docs/mmkv.md#english) | Persist app preferences and tool state as typed key-value pairs on mobile devices. | Data processing | 18784 |
| [msphpsql](docs/msphpsql.md#english) | Query SQL Server through PHP drivers and read result sets in applications. | Data processing | 1894 |
| [mssql-jdbc](docs/mssql-jdbc.md#english) | Connect Java to SQL Server through JDBC and retrieve query results. | Data processing | 1139 |
| [msticpy](docs/msticpy.md#english) | Query security logs in notebooks and correlate unusual events. | Data processing | 2021 |
| [NeMo-Retriever](docs/nemo-retriever.md#english) | Extract PDF content and metadata into a table of chunks and export page-level Markdown for retrieval. | Data processing | 3157 |
| [Ontology-Playground](docs/ontology-playground.md#english) | Explore ontology modeling and inspect entities and relations in an interactive graph. | Data processing | 3218 |
| [open-location-code](docs/open-location-code.md#english) | Encode coordinates as Plus Codes and recover the corresponding geographic area. | Data processing | 4383 |
| [Open3D](docs/open3d.md#english) | Open-source C++ and Python 3D data processing library (open3d) for point-cloud downsampling, normal estimation, ICP registration, reconstruction, and visualization. | Data processing | 14409 |
| [OpenCV](docs/opencv.md#english) | General-purpose C++ and Python (cv2) computer-vision library for image/video processing, camera calibration, lens undistortion, marker detection, and DNN preprocessing. | Data processing | 92247 |
| [OpenSEO](docs/open-seo.md#english) | Self-hostable SEO research and technical site-audit web workspace (Docker/Cloudflare) with an MCP server exposing keyword research, rankings, backlinks, and Lighthouse. | Data processing | 27897 |
| [or-tools](docs/or-tools.md#english) | Express scheduling constraints with integer variables and find feasible solutions with CP-SAT. | Data processing | 16962 |
| [osv.dev](docs/osv-dev.md#english) | Read OSV advisory data and group affected dependencies by package and version. | Data processing | 3186 |
| [PowerBI-JavaScript](docs/powerbi-javascript.md#english) | Embed Power BI reports in web applications and control interactions in JavaScript. | Data processing | 1140 |
| [Qdrant](docs/qdrant.md#english) | Vector similarity search database with Docker deployment and REST/gRPC APIs, supporting dense, sparse, and multi-vector hybrid retrieval with JSON payload filtering. | Data processing | 35603 |
| [Qlib](docs/qlib.md#english) | Build market factors and backtest strategies using model predictions. | Data processing | 51730 |
| [raft](docs/raft.md#english) | Generate labeled clusters on a GPU and pass matrix views to distance computation primitives. | Data processing | 1061 |
| [Resource Radar (Freebie Radar)](docs/freebie-radar.md#english) | Resource Radar collects RSS feeds, GitHub updates and community posts, then uses rules and optional AI review to deduplicate, classify and score items for bots or Telegram delivery. | Data processing | 6575 |
| [s2geometry](docs/s2geometry.md#english) | Index spherical geometry and query geographic regions and locations. | Data processing | 2762 |
| [samples](docs/samples.md#english) | Run X API v2 examples in several languages to collect recent posts for text analysis. | Data processing | 3215 |
| [SandDance](docs/sanddance.md#english) | Map records to visual marks and compare groups with interactive filters. | Data processing | 7171 |
| [SearchCLI](docs/searchcli.md#english) | Infer dataset schemas from JSONL samples and configure and inspect Volcengine search and recommendation apps. | Data processing | 1203 |
| [Sentence Transformers](docs/sentence-transformers.md#english) | Python library built on PyTorch and Transformers for running and fine-tuning dense, sparse, and multi-vector embedding models plus Cross-Encoder rerankers for RAG. | Data processing | 19289 |
| [sirchmunk](docs/sirchmunk.md#english) | Search source trees and documents in natural language and return answers with linked evidence and retrieval traces. | Data processing | 1398 |
| [snappy](docs/snappy.md#english) | Compress and restore byte blocks for low-overhead data streams. | Data processing | 6639 |
| [SPTAG](docs/sptag.md#english) | Build approximate nearest-neighbor indexes and retrieve similar vectors. | Data processing | 5025 |
| [sql-server-samples](docs/sql-server-samples.md#english) | Load sample business databases and practice relational queries and analytics. | Data processing | 11343 |
| [Supabase](docs/supabase.md#english) | Build a PostgreSQL backend with authentication, file storage, realtime subscriptions and generated APIs for web apps. | Data processing | 116668 |
| [tensorstore](docs/tensorstore.md#english) | Read and write chunked arrays and load model and scientific data by slice. | Data processing | 1557 |
| [textfsm](docs/textfsm.md#english) | Parse semi-structured command output with state-machine templates and emit rows. | Data processing | 1263 |
| [tf-quant-finance](docs/tf-quant-finance.md#english) | Simulate financial processes with tensors and batch derivative pricing calculations. | Data processing | 5725 |
| [The Well](docs/the-well.md#english) | Python dataset and benchmark suite (the_well / WellDataset) providing PyTorch DataLoader and Hugging Face streaming access to spatiotemporal physics simulations. | Data processing | 4577 |
| [timesketch](docs/timesketch.md#english) | Import events into shared timelines and inspect their order in notebooks. | Data processing | 3499 |
| [TradingAgents](docs/tradingagents.md#english) | Python framework and CLI organizing multi-agent financial research across fundamental, sentiment, and technical analysts, bull/bear debates, risk reviews, and backtesting. | Data processing | 122872 |
| [TradingAgents-CN](docs/tradingagents-cn.md#english) | A multi-agent A-share research assistant with screening, courses and paper trading; its Community Edition includes a proprietary application layer. | Data processing | 32957 |
| [Umami](docs/umami.md#english) | Measure traffic sources, page views and custom events to analyze the path from a visit to a conversion. | Data processing | 41149 |
| [Unity Catalog](docs/unitycatalog.md#english) | Open multimodal catalog for lakehouse tables and AI assets with Hive/Iceberg REST APIs, a bin/uc CLI, and an HTTP MCP ontology endpoint for governed agent context. | Data processing | 4075 |
| [Vibe Research](docs/vibe-research.md#english) | Local web, CLI, and MCP equity research workspace for A-share, US, and HK stocks with watchlists, holdings, company/sector studies, PDF/Word report Q&A, and backtesting. | Data processing | 3720 |
| [Vibe-Trading](docs/vibe-trading.md#english) | Personal trading agent with web chat, CLI, REST API, and MCP tools for price charting, factor/cost backtesting, paper/shadow accounts, and multi-agent Desk research. | Data processing | 42541 |
| [wcdb](docs/wcdb.md#english) | Map mobile app objects to SQLite tables and retrieve local records using typed WINQ predicates. | Data processing | 11680 |
| [Weaviate](docs/weaviate.md#english) | Docker and Kubernetes vector search database combining dense embeddings, keyword queries, metadata filtering, built-in model vectorization, reranking, and multi-tenant RAG. | Data processing | 16952 |
| [WeMM-Embedding](docs/wemm-embedding.md#english) | Embed text, images, video and audio in a shared space for cosine similarity retrieval. | Data processing | 2004 |
| [woff2](docs/woff2.md#english) | Convert font files to and from WOFF2 for web delivery. | Data processing | 1837 |
| [Workout Guide](docs/workout-guide.md#english) | A visual exercise reference and npm dataset covering 302 movements, with illustrated frames, typed lookups, search and a static gallery for exercise-content interfaces. | Data processing | 1440 |
| [World Monitor](docs/worldmonitor.md#english) | A real-time data aggregation dashboard that exposes an MCP server, REST API, CLI, and multi-language SDKs so agents and scripts can query continuously updated feeds. | Data processing | 92392 |
| [zopfli](docs/zopfli.md#english) | Compress static assets and choose deflate, gzip or zlib output. | Data processing | 3627 |
| [zvec](docs/zvec.md#english) | Create an in-process vector collection, insert document embeddings and retrieve similar records. | Data processing | 16377 |

</details>

<a id="included-terminal"></a>

<details>
<summary><strong>Terminal and shell</strong> · 9 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [ccusage](docs/ccusage.md#english) | Read local Claude Code, Codex and other agent logs from the CLI and summarize token usage and estimated costs by day, week, month or session in tables or JSON. | Terminal and shell | 20100 |
| [coreutils](docs/coreutils.md#english) | Install text and file utilities on Windows and manage command aliases. | Terminal and shell | 5474 |
| [Ghostty](docs/ghostty.md#english) | GPU-accelerated native terminal emulator for macOS and Linux with tabs, splits, modern escape protocols, AppleScript hooks, and the embeddable C/Zig libghostty library. | Terminal and shell | 64125 |
| [inshellisense](docs/inshellisense.md#english) | Parse shell commands and suggest subcommands and arguments. | Terminal and shell | 10823 |
| [ipatool](docs/ipatool.md#english) | Cross-platform CLI and MCP server for searching the Apple App Store, listing account purchases and app versions, and downloading entitled iOS IPA or macOS PKG files. | Terminal and shell | 12352 |
| [node-pty](docs/node-pty.md#english) | Spawn pseudoterminals in Node.js and exchange input and output with interactive processes. | Terminal and shell | 2076 |
| [terminal](docs/terminal.md#english) | Organize command sessions in tabs and monitor development output and agent logs. | Terminal and shell | 105793 |
| [terminal-mac](docs/terminal-mac.md#english) | Runs an isolated macOS virtual machine for computer-use agents, streaming its display into a terminal and exposing input controls. | Terminal and shell | 2795 |
| [WSL](docs/wsl.md#english) | Install a Linux subsystem on Windows and run Linux development and build tools. | Terminal and shell | 34762 |

</details>

<a id="included-knowledge"></a>

<details>
<summary><strong>Knowledge and learning</strong> · 55 projects</summary>

| Project | Purpose | Category | Stars |
| --- | --- | --- | ---: |
| [accelerated-computing-hub](docs/accelerated-computing-hub.md#english) | Study GPU programming in notebooks that progress from arrays and kernels to a 2D Ising simulation. | Knowledge and learning | 2358 |
| [ADK Documentation](docs/adk-docs.md#english) | Follow the ADK Python quickstart and test an agent with a mock tool. | Knowledge and learning | 1576 |
| [agent-academy](docs/agent-academy.md#english) | Build Copilot Studio agents in a staged course and test conversations. | Knowledge and learning | 3884 |
| [agentcore-samples](docs/agentcore-samples.md#english) | Configure AgentCore for a customer support agent and practice deployment and invocation. | Knowledge and learning | 3610 |
| [AI Agent Engineering Book](docs/ai-agent-book.md#english) | Open online/e-book textbook, runnable Python chapter experiments, and 22 companion agent skills covering context, memory, tool use, evaluation, and continual learning. | Knowledge and learning | 58306 |
| [AI Engineering from Scratch](docs/ai-engineering-from-scratch.md#english) | 542-lesson open AI engineering curriculum across Python, TS, Rust, Julia, and Go with a web reader, coding-agent tutor skill (`npx skills add`), labs, and local graders. | Knowledge and learning | 82505 |
| [ai-agents-for-beginners](docs/ai-agents-for-beginners.md#english) | Connect models and tools and build agents that plan and execute tasks. | Knowledge and learning | 84455 |
| [AI-For-Beginners](docs/ai-for-beginners.md#english) | Explore neural networks through beginner exercises and compare training and inference results. | Knowledge and learning | 72337 |
| [amazon-sagemaker-examples](docs/amazon-sagemaker-examples.md#english) | Practice SageMaker training and deployment in notebooks and inspect model endpoints. | Knowledge and learning | 11042 |
| [aws-graviton-getting-started](docs/aws-graviton-getting-started.md#english) | Review Arm64 migration requirements and compare builds and profiles on Graviton. | Knowledge and learning | 1073 |
| [Claude Cookbooks](docs/claude-cookbooks.md#english) | Claude Cookbooks uses Python notebooks to show how Claude calls tools, classifies text, answers questions with retrieval-augmented generation (RAG), summarizes documents and interprets charts. | Knowledge and learning | 57013 |
| [code-with-engineering-playbook](docs/code-with-engineering-playbook.md#english) | Review experiments and delivery conditions with a production readiness checklist for ML models. | Knowledge and learning | 2772 |
| [codeworld](docs/codeworld.md#english) | Draw graphics with Haskell and study functional programming through interactive exercises. | Knowledge and learning | 1275 |
| [Companion-Space](docs/companion-space.md#english) | Apache-2.0 local 1-on-1 AI interactive whiteboard tutoring and FSRS spaced-review app supporting page/PDF/PPT sentence highlighting, misconception unpacking, double-checked practice problems, and local CLI or Ollama models. | Knowledge and learning | 1005 |
| [comprehensive-rust](docs/comprehensive-rust.md#english) | Study Rust ownership and check borrowing rules by compiling exercises. | Knowledge and learning | 33792 |
| [cuda-samples](docs/cuda-samples.md#english) | Build and test CUDA teaching examples to study kernel execution, memory access and parallel computation. | Knowledge and learning | 9885 |
| [CUDALibrarySamples](docs/cudalibrarysamples.md#english) | Learn cuBLAS matrix multiplication with small matrices and verify input layouts and output values. | Knowledge and learning | 2585 |
| [Data-Science-For-Beginners](docs/data-science-for-beginners.md#english) | Clean sample data and explore field distributions with charts in a data science course. | Knowledge and learning | 38523 |
| [dgx-spark-playbooks](docs/dgx-spark-playbooks.md#english) | Follow DGX Spark playbooks to compare pandas workflows with GPU-accelerated analytics in notebooks. | Knowledge and learning | 1569 |
| [Earthworm](docs/earthworm.md#english) | AGPL-3.0 open-source English-learning web app built around active whole-sentence typing, translation drills, and recall, shipping a pnpm full-stack monorepo with sentence-pack upload scripts and Docker Compose self-hosting. | Knowledge and learning | 11388 |
| [edgeai-for-beginners](docs/edgeai-for-beginners.md#english) | Study small language models on edge devices and inspect local inference results. | Knowledge and learning | 1987 |
| [formal-conjectures](docs/formal-conjectures.md#english) | Build a formal conjecture corpus and check Lean statement types. | Knowledge and learning | 1591 |
| [formal-papers](docs/formal-papers.md#english) | Reuse formalized research and inspect machine-checked results and axiom dependencies. | Knowledge and learning | 1735 |
| [Game-Anything](docs/game-anything.md#english) | Agent skill, ga CLI, and Python/JS SDK that builds rule-driven educational browser games from prompts and exposes JSONL training and arena evaluation environments. | Knowledge and learning | 4276 |
| [Gemini API Cookbook](docs/cookbook.md#english) | Explore Gemini API notebooks and generate responses from example requests. | Knowledge and learning | 18351 |
| [generative-ai-for-beginners](docs/generative-ai-for-beginners.md#english) | Study prompt design and build generative AI applications from lesson samples. | Knowledge and learning | 126267 |
| [Generative-AI-for-beginners-dotnet](docs/generative-ai-for-beginners-dotnet.md#english) | Connect a local model in .NET lessons and build a generative chat application. | Knowledge and learning | 3364 |
| [generative-ai-with-javascript](docs/generative-ai-with-javascript.md#english) | Configure model services in JavaScript lessons and build generative applications. | Knowledge and learning | 1309 |
| [Hanzi Writer](docs/hanzi-writer.md#english) | MIT-licensed JavaScript/TypeScript library for simplified and traditional Chinese character stroke-order animations and interactive stroke practice quizzes, shipping ESM/CJS builds and TypeScript types. | Knowledge and learning | 5116 |
| [Human Atlas](docs/human-atlas.md#english) | Interactive browser 3D human anatomy atlas built on BodyParts3D meshes for searching, toggling, rotating, isolating, and exploding anatomical systems and structures. | Knowledge and learning | 4571 |
| [IoT-For-Beginners](docs/iot-for-beginners.md#english) | Follow a farm-to-table IoT curriculum and connect sensors to actuators. | Knowledge and learning | 17263 |
| [Kolibri](docs/kolibri.md#english) | MIT-licensed offline-first teaching and learning platform (Python/PyPI, Docker, and standalone installers) providing local courseware hosting, classroom coaching, device content management, and EPUB viewing. | Knowledge and learning | 1226 |
| [Llama Tutor](docs/llamatutor.md#english) | Next.js AI personal tutor web app powered by Meta Llama 3.1 70B on Together AI and Exa search with webpage Readability extraction and streaming Markdown conversational lessons. | Knowledge and learning | 2056 |
| [Many PPT Skills](docs/many-ppt-skills.md#english) | Python query CLI (scripts/pick.py) and AI slide-tool registry helping agents filter HTML and PPTX presentation skills by editability, notes, templates, and styles. | Knowledge and learning | 81 |
| [mcp-for-beginners](docs/mcp-for-beginners.md#english) | Implement MCP clients and servers and inspect tool discovery and calls with Inspector. | Knowledge and learning | 17972 |
| [ML-For-Beginners](docs/ml-for-beginners.md#english) | Study classical machine learning by fitting and evaluating regression models on tables. | Knowledge and learning | 93128 |
| [Oppia](docs/oppia.md#english) | With Oppia’s web editor, teachers turn questions, answer rules and feedback into shareable interactive lessons. In math exercises such as fractions, learners submit answers and get feedback and a next step based on their response. | Knowledge and learning | 7090 |
| [PageLM](docs/pagelm.md#english) | NotebookLM-inspired open-source AI study platform (Node.js/React/LangChain) supporting local Ollama and cloud LLMs to transform PDFs, DOCX, Markdown, and YouTube transcripts into quizzes, flashcards, notes, debates, and TTS podcasts. | Knowledge and learning | 2098 |
| [PhiCookBook](docs/phicookbook.md#english) | Set up local inference for Phi language models and generate chat responses. | Knowledge and learning | 3917 |
| [PonyNote (wrong-notebook)](docs/wrong-notebook.md#english) | MIT-licensed self-hosted AI wrong-question notebook (Web, Docker, NAS, desktop, and Android) supporting photo question recognition, narrated step-by-step SVG animations, variant drills, spaced repetition, and printable/Markdown worksheets. | Knowledge and learning | 1145 |
| [PowerApps-Samples](docs/powerapps-samples.md#english) | Use shopper intent data in AI Builder and predict purchases from visit behavior. | Knowledge and learning | 2017 |
| [Project NOMAD](docs/project-nomad.md#english) | Apache-2.0 offline-first knowledge, education, and local AI server orchestrating Ollama/OpenAI-compatible RAG chat (Qdrant), offline Wikipedia/e-books (Kiwix), Khan Academy courses (Kolibri), and offline maps (ProtoMaps) via Docker. | Knowledge and learning | 46374 |
| [Qwerty Learner](docs/qwerty-learner.md#english) | Choose a textbook dictionary or import an English word list in the browser. Qwerty Learner plays pronunciations for dictation, records misspellings, schedules reviews and exports missed words. | Knowledge and learning | 24376 |
| [RustTraining](docs/rusttraining.md#english) | Build the Rust training books and practice ownership and type-system concepts. | Knowledge and learning | 15218 |
| [Scientific Agent Skills](docs/scientific-agent-skills.md#english) | Composable Agent Skills collection with instructions and helper Python scripts for scientific computing libraries, research database queries, and structured data analysis. | Knowledge and learning | 57421 |
| [Security-101](docs/security-101.md#english) | Practice access control in a library scenario and assess how assistants handle private records. | Knowledge and learning | 7188 |
| [trt-samples-for-hackathon-cn](docs/trt-samples-for-hackathon-cn.md#english) | Learn to build TensorRT networks, manage buffers and run inference with equivalent Python and C++ examples. | Knowledge and learning | 1679 |
| [TypeScript-Website](docs/typescript-website.md#english) | Experiment with TypeScript syntax in an interactive editor and inspect compiler output. | Knowledge and learning | 2575 |
| [TypeWords](docs/typewords.md#english) | Import an English passage into TypeWords to type along, take sentence-by-sentence dictation or study with a bilingual text. The web app tracks spelling errors during vocabulary drills and saves missed words for review. | Knowledge and learning | 12852 |
| [vscode-docs](docs/vscode-docs.md#english) | Choose models and tools in VS Code and review cross-file edits from coding agents. | Knowledge and learning | 6727 |
| [Web-Dev-For-Beginners](docs/web-dev-for-beginners.md#english) | Practice layout and event handling by building an interactive terrarium. | Knowledge and learning | 97372 |
| [WeSmartFlow](docs/wesmartflow.md#english) | Turn study questions into interactive explanations, review cards and rendered 2D or 3D lessons. | Knowledge and learning | 1068 |
| [WhatTheHack](docs/whatthehack.md#english) | Organize Azure OpenAI challenges and build generative applications against acceptance criteria. | Knowledge and learning | 1913 |
| [WindowsAppSDK-Samples](docs/windowsappsdk-samples.md#english) | Run local ONNX inference with Windows ML samples and compare hardware acceleration paths. | Knowledge and learning | 1041 |
| [WinUI-Gallery](docs/winui-gallery.md#english) | Find WinUI examples in a machine-readable catalog and preview their implementations. | Knowledge and learning | 3809 |

</details>

[Back to categories](#categories)

<a id="contributing"></a>

## Add or update an entry

Maintain one bilingual page in `docs/<project>.md`. Include the repository, AI task use, features, requirements, limitations, getting started and sources, and record Star snapshots, recent maintenance activity and the assessment date. Update both indexes so purposes, categories and Star snapshots stay consistent.

Before submitting, run the offline checks (Python 3.10+, standard library only):

```bash
python3 scripts/check_catalog.py
python3 -m unittest discover -s tests
```

These checks cover index consistency, local links and evidence structure. They do not replace review of AI task use, activity sources, Star data or external link availability. GitHub Actions runs the same checks.

| Location | Contents |
| --- | --- |
| [README.md](README.md) / [README.zh-CN.md](README.zh-CN.md) | English (default) and Simplified Chinese guides and indexes |
| [docs/](docs/) | One bilingual entry per project |
| [assets/readme/](assets/readme/) | Homepage illustrations |

## License

This repository uses [Apache License 2.0](LICENSE). Listed projects retain their own licenses; consult their entries and upstream terms.

[Back to top](#ai-station) · [Browse categories](#categories) · [简体中文](README.zh-CN.md)
