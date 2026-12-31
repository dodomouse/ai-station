<p align="center">
  <img src="assets/readme/logo.svg" alt="ai-station" width="96" />
</p>

<a id="ai-station"></a>

<h1 align="center">ai-station</h1>

<p align="center">AI 时代开源工程双语字典。按任务查找，先看入口、环境与限制。</p>

<p align="center">
  <a href="#included"><img src="https://img.shields.io/badge/included-1272-2563eb?style=flat-square" alt="1272 included projects" /></a>
  <a href="#categories"><img src="https://img.shields.io/badge/categories-9-0f766e?style=flat-square" alt="9 categories" /></a>
  <img src="https://img.shields.io/badge/languages-English%20%2F%20%E4%B8%AD%E6%96%87-7c3aed?style=flat-square" alt="English and Chinese" />
</p>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

<p align="center"><a href="#featured">精选入口</a> · <a href="#categories">分类浏览</a> · <a href="#criteria">收录标准</a> · <a href="#contributing">参与贡献</a></p>

<p align="center">
  <img src="assets/readme/hero.zh-CN.svg" alt="AI 时代开源工程字典：覆盖 AI 工具、开发、音视频、文档、数据、自动化与运维" width="960" />
</p>

现有 **1272 个已收录项目**，覆盖九类用途。每个项目用一份双语字典词条说明用途、可调用入口、功能、环境要求、使用限制、入门方式和可核验来源。

可将其作为 AI 时代的开源工程速查字典：既覆盖 AI 原生项目，也涵盖 Codex、Claude Code、Gemini 可直接调用的 CLI/MCP/SDK 与基础工程工具。先在词条中确认环境与限制，再按上游官方说明开始使用。

<a id="start"></a>

## 如何查找

使用 Claude Code、Codex 或 Gemini 时，可加载仓库根目录的 [SKILL.md](SKILL.md)，让智能体根据任务选择工具。

**能使用 Shell 的智能体**可在仓库根目录运行 [query_catalog.py](scripts/query_catalog.py)。先按任务和接口搜索，再把结果中的 `id` 传给 `--tool`，查看调用入口、使用限制和关联工具。

```sh
python3 scripts/query_catalog.py --q "跨会话记忆" --interface cli,mcp-server,agent-skill --json
python3 scripts/query_catalog.py --tool hindsight --json
```

**无法使用 Shell 时**，先读 [llms.txt](llms.txt)，从[本体定义](knowledge-graph/ontology.json)查找可用的筛选值，再用 [knowledge-graph/catalog-graph.json](knowledge-graph/catalog-graph.json) 中的 `indexes.by_capability` 或 `indexes.by_interface` 查找工具 ID。按工具的 `doc_path` 打开词条，核对环境与限制。

**手动浏览**

1. **从任务出发。** 先看[精选入口](#featured)，或进入[九类目录](#categories)。
2. **缩小范围。** 展开分类后，用 Ctrl/⌘+F 搜索名称或用途；也可用 GitHub 仓库内搜索查找 `docs/` 中的词条。
3. **判断是否适合。** 打开词条，查看环境要求与使用限制，再前往上游官方文档。

<p align="center">
  <img src="assets/readme/workflow.zh-CN.svg" alt="选择用途、阅读词条，再按上游说明开始使用" width="960" />
</p>

<a id="featured"></a>

## 精选入口

从常见任务中挑选六个入口，依据已记录的用途展示，不作排名，也不代表经过实机测试。

| 想做什么 | 项目入口 | 使用前先看 |
| --- | --- | --- |
| 看看本机能跑哪些模型 | [llmfit](docs/llmfit.md#中文) | 估算内存与显存适配；估算结果不等于实测速度。 |
| 把技术栈画成架构图 | [Stack Diagram](docs/stack-diagram.md#中文) | 导出 SVG、HTML 或 PNG；PNG 需额外浏览器依赖。 |
| 用网页技术制作视频 | [Hyperframes](docs/hyperframes.md#中文) | HTML/CSS 动画渲染为 MP4；需 Node.js、FFmpeg 与 Chromium。 |
| 整理研究笔记与长文 | [Zettlr](docs/zettlr.md#中文) | Markdown 写作、引用与导出；文献库及导出环境需配置。 |
| 观察主机与服务指标 | [Netdata Agent](docs/netdata.md#中文) | 收录开源 Agent 核心；Web 界面与 Cloud 许可独立。 |
| 把移动设备接入智能体 | [Mobile MCP](docs/mobile-mcp.md#中文) | 操作 Android/iOS 应用；需 MCP 客户端与平台设备工具。 |

<a id="criteria"></a>

## 收录标准

新增或复核项目时采用以下三条标准（`policy_id: ai-dictionary-2026-12-25`）：

1. **AI 时代任务可用性（排除空壳）。** 项目属于 AI 原生工程（模型、智能体、MCP、Skill、RAG、评测），或属于可被开发者/智能体高频调用的通用开源基石（CLI、SDK、协议、媒体/动画引擎、数据集、基准与教材），且必须明确可复用的任务、可核验的调用入口或示例与产出。排除仅含宣传或纯链接列表的仓库。
2. **近 3 个日历月内有可追溯的维护活动。** 如 commit、PR、issue 或 release 链接与日期；文档更新与机器人提交同样计入，不以 `pushed_at` 代替活动证据。
3. **达到关注度或增速门槛（满足其一即可）：**
   - **通道 A（成熟项目）：** 当前 Star 总数 **≥ 1,000**；
   - **通道 B（月度高增长）：** 近 **1 个日历月净增 ≥ 500**（`star_growth_evidence.window = "1m"`，须提供起止总 Star 快照）；
   - **通道 C（7 天快涨新星）：** 精确连续 **7×24 小时（7 天 UTC）净增 ≥ 200**（`star_growth_evidence.window = "7d"`，须提供起止总 Star 快照，并绑定 `repo_node_id`、仓库内真实产物链接 `artifact_url`（同仓 40 位 SHA `blob` 或 `release`）、调用入口 `entrypoint` 及双语 `reusable_artifact` 说明）。
   - **GitHub Trending**（日榜/周榜）仅作为发现渠道，可在来源中记录榜单信息与快照链接，不直接替代双快照净增证据。

时间窗口以评估日（UTC）为终点向前推算。许可不作为准入条件。目录中的 Star 为某一时点的快照，不作实时排名；收录不代表已完成性能、兼容性或安全实测，使用前请查看词条中的环境要求与限制。

[收录策略](catalog-policy.json)中，2026-11-17 迁移保留的历史词条（`legacy_admissions`）与用户明确授权的豁免项（`explicit_admissions`）均保留原评估时点的快照，重新评估时按现行标准核验。

经用户授权，专业音效库 [SFX Kit](docs/sfx-kit.md#中文) 收录及后续复核时免除活动时限。该豁免只适用于此仓库，仍须提供带日期的活动链接并满足 AI 任务用途和 Star 条件。

### 常见端到端任务链路

| 任务链路 | 推荐浏览顺序 |
| --- | --- |
| 写脚本旁白 → 合成配音 → 渲染动画画面 → 剪辑导出 | [AI 工具](#included-ai) → [图像与音视频](#included-media) |
| 代码检索 → 编写与审查 → 沙箱执行 → 部署监控 | [开发辅助](#included-development) → [部署与运维](#included-operations) |
| 抓取解析资料 → 向量/图谱索引 → 评测 RAG 与 Agent | [数据处理](#included-data) → [AI 工具](#included-ai) |
| 学习架构原理 → 运行配套实验 → 构建智能体技能 | [知识与学习](#included-knowledge) → [开发辅助](#included-development) |
| 设计机器人 → 处理传感器数据 → 仿真训练 → 验证运动控制 | [开发辅助](#included-development) → [数据处理](#included-data) → [AI 工具](#included-ai) → [自动化](#included-automation) |

<a id="categories"></a>

## 分类导航

选择分类后展开列表。1272 个项目按主要用途各列一次。

| 分类 | 可以找到 | 数量 |
| --- | --- | ---: |
| [AI 工具](#included-ai) | 模型、智能体、记忆与知识库 | [316](#included-ai) |
| [开发辅助](#included-development) | 编码、审查、界面与工程工具 | [391](#included-development) |
| [图像与音视频](#included-media) | 图像、动画、音频与视频制作 | [240](#included-media) |
| [文档与效率](#included-productivity) | 写作、笔记、办公与日常工具 | [65](#included-productivity) |
| [自动化](#included-automation) | 任务调度、设备与应用控制 | [50](#included-automation) |
| [部署与运维](#included-operations) | 部署、监控、系统与服务管理 | [43](#included-operations) |
| [数据处理](#included-data) | 数据查询、研究与分析流程 | [103](#included-data) |
| [终端与 Shell](#included-terminal) | 终端环境与命令行工具 | [9](#included-terminal) |
| [知识与学习](#included-knowledge) | 教材、图谱与交互学习材料 | [55](#included-knowledge) |

<a id="included"></a>

## 已收录（1272）

点击名称查看双语介绍。下表 Star 为某一时点的快照，不作实时排名。

<a id="included-ai"></a>

<details>
<summary><strong>AI 工具</strong> · 316 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [acme](docs/acme.md#中文) | 将策略、学习器和环境组合成强化学习实验，比较智能体表现。 | AI 工具 | 4121 |
| [ADK for Go](docs/adk-go.md#中文) | 用 Go 定义智能体工作流，编排模型与工具调用。 | AI 工具 | 9150 |
| [ADK for Java](docs/adk-java.md#中文) | 在 Java 中定义语言模型智能体，集成工具与对话逻辑。 | AI 工具 | 1841 |
| [ADK for Python](docs/adk-python.md#中文) | 用 Python 定义根智能体与工具，从终端运行并评估会话。 | AI 工具 | 22889 |
| [ADK for TypeScript](docs/adk-js.md#中文) | 用 TypeScript 定义智能体和工具，运行交互式开发会话。 | AI 工具 | 1593 |
| [adk-recipes](docs/adk-recipes.md#中文) | 复用可执行的 ADK 智能体示例，为零售商品搜索接入工具。 | AI 工具 | 10852 |
| [adk-web](docs/adk-web.md#中文) | 用可视化工作区调试智能体会话，查看工具调用与事件。 | AI 工具 | 1093 |
| [AG-UI](docs/ag-ui.md#中文) | 标准化 AI 智能体与前端界面双向事件流的协议规范及 Python/TS/.NET SDK，支持流式输出、共享状态增量同步与人工中断确认。 | AI 工具 | 21514 |
| [Agency Agents](docs/agency-agents.md#中文) | 按专业角色组织的 AI 智能体指令集与宿主转换安装脚本，为工程、设计、测试等领域定义标准任务流程与交付模板。 | AI 工具 | 168864 |
| [Agensh](docs/agensh.md#中文) | 将复杂开发任务拆给多个智能体，通过任务链接观察协作进度。 | AI 工具 | 2257 |
| [Agent Beacon](docs/agent-beacon.md#中文) | 面向编程智能体的 CLI、MCP 服务与技能工具（beacon），将多智能体会话轨迹采集为本地 JSONL，并将审阅后的项目经验供后续智能体复用。 | AI 工具 | 3543 |
| [Agent Governance Toolkit](docs/agent-governance-toolkit.md#中文) | 为智能体操作应用策略，依据规则判断工具调用是否允许。 | AI 工具 | 6877 |
| [Agent Reach](docs/agent-reach.md#中文) | 通过 uv 安装的命令行搜索与阅读工具集，支持导入本地浏览器会话，为命令行 Agent 提供网页、视频、论坛及多个中文平台的内容获取能力。 | AI 工具 | 112225 |
| [agent-lightning](docs/agent-lightning.md#中文) | 收集智能体执行轨迹，用训练后端优化策略或提示。 | AI 工具 | 19387 |
| [agent-toolkit-for-aws](docs/agent-toolkit-for-aws.md#中文) | 为编程助手安装 AWS 插件和 MCP 工具，查询服务并准备云资源配置。 | AI 工具 | 3880 |
| [Agenta](docs/agenta.md#中文) | 支持自托管或云端的团队智能体 Web 平台，可通过对话创建智能体并接入 Slack/Telegram/WhatsApp，支持应用连接、读写权限与人工审批。 | AI 工具 | 4915 |
| [agentmesh](docs/agentmesh.md#中文) | 给智能体建立私有网络，发布和发现其他节点提供的工具与模型。 | AI 工具 | 2017 |
| [agents-cli](docs/agents-cli.md#中文) | 给编程助手配置智能体开发技能，辅助生成和测试代理工程。 | AI 工具 | 6666 |
| [agentscope](docs/agentscope.md#中文) | 用 Python 给智能体接入模型、工具与 MCP 服务，在交互控制台观察执行过程。 | AI 工具 | 38166 |
| [agentscope-java](docs/agentscope-java.md#中文) | 在 Java 服务中创建智能体，以普通调用或流式事件读取模型回复和工具执行过程。 | AI 工具 | 6767 |
| [AgentTeams](docs/agentteams.md#中文) | 由管理智能体分派任务，在共享工作区跟踪多个执行者的消息、文件和任务回放。 | AI 工具 | 6454 |
| [Agno](docs/agno.md#中文) | Python 多智能体框架与 AgentOS 运行时，将具备记忆、知识库与工具编排的智能体团队和工作流部署为带 HTTP API、MCP、审批与追踪界面的服务。 | AI 工具 | 43216 |
| [ai-app-lab](docs/ai-app-lab.md#中文) | 用火山方舟 Arkitect SDK 编排模型和工具调用，将对话处理函数封装为本地服务。 | AI 工具 | 2459 |
| [AI-Infra-Guard](docs/ai-infra-guard.md#中文) | 用本地合规评测页面检查模型对测试集的拒答表现，供团队复核异常结果。 | AI 工具 | 8128 |
| [ai-memory](docs/ai-memory.md#中文) | 面向 AI 编码助手的跨会话记忆 CLI、MCP 服务与生命周期钩子，以 Git 管理的 Markdown 存储项目知识、跨工具任务交接与 Office/PDF 导入索引。 | AI 工具 | 15919 |
| [aidlc-workflows](docs/aidlc-workflows.md#中文) | 按开发阶段引导编程助手，把需求拆分为可验证的交付步骤。 | AI 工具 | 7632 |
| [AIOpsLab](docs/aiopslab.md#中文) | 在隔离集群中复现服务故障，评估智能体的诊断与恢复能力。 | AI 工具 | 1064 |
| [AirLLM](docs/airllm.md#中文) | 基于 PyTorch 与 Apple Silicon MLX 的 Python 推理库（AutoModel），逐层流式加载权重以降低显存占用，含流式 LoRA 示例。 | AI 工具 | 42524 |
| [alpasim](docs/alpasim.md#中文) | 把传感器渲染、车辆运动和驾驶模型连接成闭环仿真，记录每次行驶的轨迹。 | AI 工具 | 1360 |
| [alphafold3](docs/alphafold3.md#中文) | 根据结构化输入预测分子复合物的三维结构，查看模型置信度。 | AI 工具 | 8932 |
| [alphagenome](docs/alphagenome.md#中文) | 通过模型接口读取基因组区间的功能预测，比较不同信号轨迹。 | AI 工具 | 2286 |
| [amazon-q-developer-cli](docs/amazon-q-developer-cli.md#中文) | 在终端启动 Amazon Q 编程会话，根据项目上下文生成代码改动。 | AI 工具 | 1984 |
| [amplifier](docs/amplifier.md#中文) | 在 AI 工作区组织项目，通过桌面或终端与助手协作。 | AI 工具 | 3130 |
| [android_env](docs/android-env.md#中文) | 向学习智能体提供 Android 屏幕观测，执行触控动作并读取反馈。 | AI 工具 | 1273 |
| [android_world](docs/android-world.md#中文) | 在 Android 模拟器中运行标准任务，按设备状态评估自主智能体。 | AI 工具 | 1068 |
| [AngelSlim](docs/angelslim.md#中文) | 用训练后量化将语言模型转换为动态 FP8 权重并保存压缩结果。 | AI 工具 | 1879 |
| [apex](docs/apex.md#中文) | 在 PyTorch 训练中融合 Adam 更新与归一化运算，减少独立内核调用。 | AI 工具 | 9018 |
| [apm](docs/apm.md#中文) | 解析智能体项目清单，安装技能依赖并生成锁文件。 | AI 工具 | 4683 |
| [ARTEX](docs/artex.md#中文) | 基于 Docker/Go 自托管的 LLM 自主渗透测试平台，通过规划器/工作器、MITM 流量录制代理、资产图与范围审批闸门产出绑定证据的安全发现。 | AI 工具 | 39386 |
| [ASPIRE](docs/aspire.md#中文) | 让智能体在仿真任务中发现并改进机器人技能，用验证计划复查执行结果。 | AI 工具 | 1161 |
| [aspire-samples](docs/aspire-samples.md#中文) | 复用 Aspire 的 Python 智能体样例，将 OpenAI 请求接入 FastAPI 服务。 | AI 工具 | 1211 |
| [AstrBot](docs/astrbot.md#中文) | 支持 uv 或 Docker 部署的多平台即时通讯大模型机器人与 Web 管理面板，连接 Telegram、飞书、企业微信，集成知识库、插件、MCP、Skills 与沙箱。 | AI 工具 | 47065 |
| [aurora](docs/aurora.md#中文) | 用地球系统基础模型处理气象场，预测后续时刻的大气状态。 | AI 工具 | 1060 |
| [AutoFA](docs/autofa.md#中文) | 从智能体执行轨迹中归纳反复出现的错误，用报告和高亮证据追溯失败步骤。 | AI 工具 | 1058 |
| [Automodel](docs/automodel.md#中文) | 从 YAML 配置启动语言与视觉语言模型微调，按设备资源安排分布式训练。 | AI 工具 | 1194 |
| [autoresearch](docs/autoresearch.md#中文) | autoresearch 让智能体按 Markdown 指令修改单卡 GPT 预训练脚本，用每轮五分钟的训练预算比较验证集指标和显存占用，并将实验记录写入 TSV。 | AI 工具 | 103363 |
| [Axolotl](docs/axolotl.md#中文) | 基于 YAML 配置的 Python 语言与多模态模型微调框架，支持全参数微调、LoRA、量化微调与偏好对齐，串联数据预处理、多机多卡训练与评测导出。 | AI 工具 | 12735 |
| [azure-skills](docs/azure-skills.md#中文) | 调用 Azure 部署技能分析工程，准备配置并在部署前校验。 | AI 工具 | 1736 |
| [Basalt](docs/basalt.md#中文) | 面向 NVIDIA Blackwell 显卡的本地推理服务端（basalt serve），支持 MoE 系统内存卸载、低比特量化与 OpenAI/Anthropic 兼容 API。 | AI 工具 | 4666 |
| [BettaFish](docs/bettafish.md#中文) | 基于 Python/Flask 与 Docker 的多智能体舆情研究系统，协同网页社媒检索、情感分析与数据库查询，生成 HTML/PDF/Markdown 报告。 | AI 工具 | 42701 |
| [big_vision](docs/big-vision.md#中文) | 配置视觉模型训练，使用图文对进行对比学习。 | AI 工具 | 3593 |
| [bitsandbytes](docs/bitsandbytes.md#中文) | 面向 PyTorch 的低位宽量化与优化器 Python 库，提供 8 位优化器、LLM.int8() 混合精度推理及用于 QLoRA 微调的 4 位线性层。 | AI 工具 | 8543 |
| [Brainmaxxing](docs/brainmaxxing.md#中文) | 将 Claude Code 会话中的纠错记录和工程经验保存为 Markdown 笔记，供后续会话、任务规划和代码评审查阅。 | AI 工具 | 1303 |
| [brax](docs/brax.md#中文) | 并行模拟刚体运动，比较不同物理管线中的轨迹。 | AI 工具 | 3293 |
| [bsuite](docs/bsuite.md#中文) | 用标准化小型任务评测强化学习算法，观察学习速度与策略变化。 | AI 工具 | 1570 |
| [Cherry Studio](docs/cherry-studio.md#中文) | 跨平台桌面 AI 工作台，整合云端与本地模型对话（Ollama/LM Studio）、支持 MCP/Skills 的智能体及 PDF/Office 本地知识库。 | AI 工具 | 53595 |
| [chronos-forecasting](docs/chronos-forecasting.md#中文) | 把历史序列交给预训练 Chronos 模型，生成未来时间点的概率预测。 | AI 工具 | 6653 |
| [Claude Skills by Alireza Rezvani](docs/alirezarezvani-claude-skills.md#中文) | 跨工程、产品、营销、财务与合规领域的 AI 编码智能体技能包与标准库 Python 脚本集，含 DCF 估值、预算差异分析、国际化校验与 FMEA 计算。 | AI 工具 | 29928 |
| [Claude-Mem](docs/claude-mem.md#中文) | 由宿主生命周期钩子、本地后台 worker、观察器与搜索界面组成的编码智能体记忆插件，自动记录工作观察并在后续 Claude Code/Codex 会话中检索恢复上下文。 | AI 工具 | 117552 |
| [cli-agent-orchestrator](docs/cli-agent-orchestrator.md#中文) | 在独立终端会话中协调多个编程助手，分发和跟踪开发任务。 | AI 工具 | 2071 |
| [Codex ChatGPT Web Bridge](docs/codex-chatgpt-web.md#中文) | 第三方跨平台桌面启动器与 MCP 桥接工具，通过内置独立浏览器中已登录的本机 ChatGPT 网页会话为 Codex 提供流式模型对话、文件工具访问与审批续接。 | AI 工具 | 15746 |
| [colibri](docs/colibri.md#中文) | 基于 C 的本地大模型推理引擎与 CLI（coli serve），在显存、内存与磁盘间按需流式加载 MoE 权重，支持 CPU/Vulkan/CUDA 与兼容 API。 | AI 工具 | 51605 |
| [concordia](docs/concordia.md#中文) | 设置模拟社会环境，记录生成式智能体之间的多轮互动。 | AI 工具 | 2040 |
| [context-ontology-accelerator](docs/context-ontology-accelerator.md#中文) | 将业务本体与数据源组织成知识图谱，通过 MCP 返回语义上下文。 | AI 工具 | 1552 |
| [CrewAI](docs/crewai.md#中文) | Python 多智能体协作与编排框架，结合角色化自治协作团队（Crews）与事件驱动状态流（Flows），在应用中组合大模型调用与外部工具执行多步任务。 | AI 工具 | 61025 |
| [cudnn-frontend](docs/cudnn-frontend.md#中文) | 把卷积和张量描述组合为 cuDNN 运算图，构建执行计划并运行前向计算。 | AI 工具 | 1038 |
| [curobo](docs/curobo.md#中文) | 从机器人关节角批量计算末端位姿，对位置误差求导以辅助运动规划。 | AI 工具 | 2119 |
| [cutlass](docs/cutlass.md#中文) | 用 CUDA 模板组织矩阵乘法与卷积内核，筛选并测量不同实现的性能。 | AI 工具 | 10883 |
| [CyberBattleSim](docs/cyberbattlesim.md#中文) | 比较抽象网络模拟中防御智能体的回合步数与累计奖励，复核强化学习实验。 | AI 工具 | 1808 |
| [Decepticon](docs/decepticon.md#中文) | 基于 Docker 双网沙箱的授权红队自主测试代理，提供 CLI（decepticon）、MCP 服务、技能、Web 工作区与 Python SDK 执行安全测试链。 | AI 工具 | 9285 |
| [deep-learning-containers](docs/deep-learning-containers.md#中文) | 使用预构建深度学习容器启动 vLLM 服务，向模型发送推理请求。 | AI 工具 | 1216 |
| [DeepInfer](docs/deepinfer.md#中文) | 面向 DeepSeek 模型（如 V4.1 Flash）的离线分布式推理引擎，提供高性能执行核心及 Linux 下 NVIDIA CUDA 与华为昇腾 CANN 路径。 | AI 工具 | 26102 |
| [DeepSeek chat-demo](docs/deepseek-chat-demo.md#中文) | 直连 DeepSeek API 的纯前端静态网页聊天应用，支持流式输出、对话分支树、文件附件、语音输入、中英双语界面以及 IndexedDB 本地历史导入导出。 | AI 工具 | 3890 |
| [DeepSpeed](docs/deepspeed.md#中文) | 面向 PyTorch 大模型训练与推理的分布式系统优化库与启动器，提供 ZeRO/ZeRO-Infinity 状态分片、CPU/NVMe 内存卸载以及数据、流水线与序列并行。 | AI 工具 | 43332 |
| [DeepTutor](docs/deeptutor.md#中文) | 支持 PyPI、Docker 与桌面预览部署的 AI 学习工作区，整合基于知识库来源引用的 RAG 辅导对话、测验练习、学习路径与笔记，并提供 CLI、技能与 MCP 扩展。 | AI 工具 | 59827 |
| [deepvariant](docs/deepvariant.md#中文) | 对已有测序比对数据进行变异判定，输出带置信信息的变异记录。 | AI 工具 | 3865 |
| [DeerFlow](docs/deer-flow.md#中文) | 支持 Docker 或本地部署的多智能体工作台与 Gateway 服务（DeerFlow 2.0），组合子智能体分工、记忆、技能与沙箱命令/文件处理以执行长流程任务。 | AI 工具 | 85439 |
| [Diffusion Policy](docs/diffusion-policy.md#中文) | 基于条件动作扩散的视觉运动机器人策略学习库（diffusion_policy），支持状态与图像输入的模仿学习训练、MuJoCo 仿真评测及 UR5 实机控制。 | AI 工具 | 4796 |
| [Dify](docs/dify.md#中文) | 支持 Docker 自托管的大模型应用可视化开发平台，集成工作流编排、RAG 知识库检索管线、沙箱工具调用 Agent、应用发布 HTTP API 与运行日志管理。 | AI 工具 | 161353 |
| [dm-haiku](docs/dm-haiku.md#中文) | 把有状态网络模块转成纯函数，在 JAX 中管理初始化与推理。 | AI 工具 | 3316 |
| [dm_control](docs/dm-control.md#中文) | 加载物理控制环境，模拟动作并读取状态和奖励。 | AI 工具 | 4770 |
| [DNS-Challenge](docs/dns-challenge.md#中文) | 合成含噪与干净语音配对样本，用于降噪训练与评测。 | AI 工具 | 1494 |
| [dopamine](docs/dopamine.md#中文) | 快速搭建强化学习实验，比较智能体与基线的训练表现。 | AI 工具 | 10946 |
| [DSH Desktop](docs/dsh-desktop.md#中文) | DeepSeek Harness 桌面工作台，组织模型、Office 模板、技能和插件，可生成或处理文档、表格与演示文稿。 | AI 工具 | 19341 |
| [dsh-superagent Prototype](docs/dsh-superagent-prototype.md#中文) | 基于 DeepSeek Harness 的单 GitHub 仓库主动编码智能体研究原型与 Web 人工面板，监听 GitHub/飞书请求并在隔离会话目录中执行授权工作项。 | AI 工具 | 23202 |
| [DSPy](docs/dspy.md#中文) | 斯坦福声明式 Python 语言模型编程框架（dspy），以可组合模块描述分类、RAG 与智能体流程，并依据评测指标与样本自动编译优化提示词与模型参数。 | AI 工具 | 39107 |
| [elephant-goldfish-model](docs/elephant-goldfish-model.md#中文) | 分开软件规格设计与独立评审，循环修订设计文档。 | AI 工具 | 28710 |
| [ERNIE](docs/ernie.md#中文) | 用 FastDeploy 离线运行 ERNIE 4.5，通过温度和 top-p 控制回答采样。 | AI 工具 | 7740 |
| [evalscope](docs/evalscope.md#中文) | 按数据集批量评测模型回答，比较任务分数并测试推理服务性能。 | AI 工具 | 3883 |
| [EwokOS](docs/ewokos.md#中文) | 面向边缘与端侧 AI 的自研微内核操作系统，内置兼容 CUDA 驱动接口的 KUDA 计算层、kudacc 编译器与量化大模型本地推理服务。 | AI 工具 | 4505 |
| [fast-agent](docs/fast-agent.md#中文) | 支持多模型提供商的 Python 终端智能体与声明式工作流框架，集成 MCP 工具连接、技能管理、Shell 执行及回放模型评测。 | AI 工具 | 3972 |
| [FastGen](docs/fastgen.md#中文) | 训练蒸馏后的扩散模型，用更少采样步骤生成图片并评估质量。 | AI 工具 | 1180 |
| [FLAML](docs/flaml.md#中文) | 在时间预算内搜索学习器和超参数，训练分类或回归模型。 | AI 工具 | 4446 |
| [flax](docs/flax.md#中文) | 用 Flax NNX 组合可训练层，在 JAX 中管理网络状态。 | AI 工具 | 7395 |
| [Freehand](docs/freehand.md#中文) | 面向前沿模型的极简智能体运行框架，提供 CLI、Web、桌面端与 ACP 接口，仅用约 200 词提示词、单个 bash 工具及模型自管上下文执行任务。 | AI 工具 | 11675 |
| [FreeLLM API](docs/freellmapi.md#中文) | 基于 Node.js 与 Docker 的本地大模型网关，聚合个人多平台模型账号并提供 OpenAI 兼容接口、自动路由、故障切换与额度跟踪。 | AI 工具 | 53227 |
| [FreeToken](docs/freetoken.md#中文) | 支持 GPU、CPU 与系统内存混合专家卸载及专家缓存的本地 MoE 推理引擎，提供 CLI、桌面端以及兼容 OpenAI 与 Anthropic 的服务接口。 | AI 工具 | 17244 |
| [fully-homomorphic-encryption](docs/fully-homomorphic-encryption.md#中文) | 用已编译的模型演示加密输入上的手写数字分类，对照推理结果。 | AI 工具 | 3794 |
| [fuzzbench](docs/fuzzbench.md#中文) | 读取 FuzzBench 公开基准报告，使用原始 CSV 数据复核统计差异。 | AI 工具 | 1218 |
| [Gemini CLI](docs/gemini-cli.md#中文) | 面向企业 Gemini Code Assist 的终端编程智能体（gemini），支持交互与脚本模式、代码编辑、GEMINI.md 规则及 MCP 工具。 | AI 工具 | 108884 |
| [gemini-api-cli](docs/gemini-api-cli.md#中文) | 从命令行向 Gemini 提交提示，获取文本或图像结果。 | AI 工具 | 6024 |
| [gemma](docs/gemma.md#中文) | 在 Python 中加载 Gemma 模型，按聊天上下文采样回复。 | AI 工具 | 5981 |
| [gemma.cpp](docs/gemma-cpp.md#中文) | 在原生 C++ 环境加载 Gemma 权重，执行本地文本推理。 | AI 工具 | 7123 |
| [genai-processors](docs/genai-processors.md#中文) | 组合异步多模态处理器，流式处理生成模型的输入与响应。 | AI 工具 | 2146 |
| [GenerativeAIExamples](docs/generativeaiexamples.md#中文) | 搭建本地文档检索问答示例，在网页中验证模型如何利用检索内容回答问题。 | AI 工具 | 4262 |
| [Genesis World](docs/genesis.md#中文) | 基于 Python 的具身智能与多物理求解器仿真引擎，支持刚体、布料与流体交互、批量并行环境，以及深度相机、激光雷达与触觉传感器模拟。 | AI 工具 | 30578 |
| [Geo Sleuth](docs/geo-sleuth.md#中文) | 面向智能体的照片地理定位工具流，综合地形、天际线、道路特征、反向识图与行政边界检索，输出可复核的候选坐标、观察朝向与证据。 | AI 工具 | 7109 |
| [gluonts](docs/gluonts.md#中文) | 训练 DeepAR 等时序模型，输出未来观测值的概率分布。 | AI 工具 | 5279 |
| [Google Skills](docs/google-skills.md#中文) | 为编程智能体安装 Google 产品技能，按项目上下文生成集成代码。 | AI 工具 | 27985 |
| [GR00T-WholeBodyControl](docs/gr00t-wholebodycontrol.md#中文) | 获取人形机器人全身控制策略，在仿真中研究姿态跟踪和动作响应。 | AI 工具 | 4047 |
| [Graphiti](docs/graphiti.md#中文) | 面向智能体记忆的 Python 时序知识图谱框架，在 Neo4j/FalkorDB 等上保留事实有效期与来源，支持语义、关键词与图遍历混合检索。 | AI 工具 | 32877 |
| [Graphormer](docs/graphormer.md#中文) | 对分子图进行 Transformer 建模，训练材料性质预测模型。 | AI 工具 | 2493 |
| [GraphRAG](docs/graphrag.md#中文) | 从文档中提取实体关系并建立图索引，用社区摘要回答跨文档问题。 | AI 工具 | 37578 |
| [Guardrails](docs/guardrails.md#中文) | 在智能体执行工具前验证参数结构，并按业务规则拦截超额退款请求。 | AI 工具 | 7899 |
| [Gym](docs/gym.md#中文) | 让智能体在任务环境中执行操作，保存轨迹并用验证器给每次尝试评分。 | AI 工具 | 1466 |
| [Harness²](docs/harness2.md#中文) | Harness² 是递归优化智能体运行配置的 Python 框架。命令行工具比较同一任务的多次执行轨迹，改进提示词、工具指引与脚本，同时保持模型权重不变。 | AI 工具 | 34014 |
| [Haystack](docs/haystack.md#中文) | 模块化大模型应用 Python 框架（haystack-ai），支持以分支与循环流水线组合文档索引、向量检索、路由记忆、工具调用智能体与评测组件。 | AI 工具 | 27027 |
| [Heretic](docs/heretic.md#中文) | Heretic 无需重新训练即可修改语言模型权重，评估回答长度、迎合和拒答行为。上游仓库已归档，只读。 | AI 工具 | 50399 |
| [Hermes Agent](docs/hermes-agent.md#中文) | 内置学习闭环的自改进智能体（hermes），支持从经验生成技能、FTS5 跨会话记忆、定时调度、多平台 IM 网关及本地/容器/云沙箱多后端执行。 | AI 工具 | 270331 |
| [Hindsight](docs/hindsight.md#中文) | Hindsight 为智能体跨会话保存事实和经历，按语义、关键词、关系和时间检索记忆，也能结合检索结果生成回答。 | AI 工具 | 77126 |
| [hpc-ops](docs/hpc-ops.md#中文) | 为混合专家推理执行分组 FP8 矩阵乘法，并按组应用缩放因子。 | AI 工具 | 1212 |
| [hummingbird](docs/hummingbird.md#中文) | 把传统机器学习模型转换为张量计算图，复用 PyTorch 推理后端。 | AI 工具 | 3557 |
| [hve-core](docs/hve-core.md#中文) | 组合工程智能体和技能，将需求转成实施计划与代码改动。 | AI 工具 | 1720 |
| [Hy-Memory](docs/hy-memory.md#中文) | 提取聊天中的长期偏好，按用户标识召回与当前问题相关的记忆。 | AI 工具 | 1937 |
| [Hy-MT2](docs/hy-mt2.md#中文) | 按指定目标语言翻译文本，支持本地生成及服务化推理。 | AI 工具 | 1875 |
| [hyperflare-inference](docs/hyperflare-inference.md#中文) | 检查本机显存预算并启动预编译的模型运行包，提供本地推理服务。 | AI 工具 | 1132 |
| [Isaac Lab](docs/isaac-lab.md#中文) | 基于 Isaac Sim 与 Newton 物理后端的 GPU 机器人学习 Python 框架，模拟相机、IMU 与接触传感器训练强化学习与模仿策略。 | AI 工具 | 8996 |
| [jaxopt](docs/jaxopt.md#中文) | 在 JAX 中批量求解优化问题，对求解过程进行微分。 | AI 工具 | 1076 |
| [Jev Chat Jarvis](docs/jev-chat-jarvis.md#中文) | 基于无障碍服务与本地截图 OCR 的 Android 聊天辅助浮窗应用，读取当前对话上下文并调用所配模型生成关系分析与可选插入的回复草稿。 | AI 工具 | 8409 |
| [KBLaM](docs/kblam.md#中文) | 训练知识库编码组件，将外部知识作为向量接入语言模型。 | AI 工具 | 1454 |
| [kda](docs/kda.md#中文) | 让编程智能体优化 GPU 内核，独立评测程序检查数值结果并对比基线速度。 | AI 工具 | 1991 |
| [Kronos](docs/kronos.md#中文) | 面向金融 K 线序列的开源基础模型与 KronosPredictor Python 接口，支持 OHLCV 概率时序预测及 Qlib 微调与回测流程。 | AI 工具 | 49135 |
| [kvpress](docs/kvpress.md#中文) | 在语言模型预填充阶段压缩键值缓存，比较不同保留比例下的长文问答表现。 | AI 工具 | 1290 |
| [labs-molt](docs/labs-molt.md#中文) | 用智能体生成训练轨迹，将奖励反馈和分布式策略更新结合起来。 | AI 工具 | 1453 |
| [labs-OO-Agents](docs/labs-oo-agents.md#中文) | 把智能体状态保存在 Python 对象中，通过方法调用模型分析用户反馈。 | AI 工具 | 2486 |
| [LangBot](docs/langbot.md#中文) | 把大模型接入飞书、企微、钉钉、微信、Slack 等平台的智能体 IM 机器人平台，内置 RAG、工作流、Web 面板、lbctl CLI 与 /mcp 接口。 | AI 工具 | 20764 |
| [LangChain](docs/langchain.md#中文) | 连接多模型供应商、工具调用、嵌入向量、检索器与第三方外部服务的 Python 开发框架，可与 LangGraph 组合编排有状态智能体应用。 | AI 工具 | 149768 |
| [Langflow](docs/langflow.md#中文) | 可视化智能体与 RAG 工作流构建平台（含 Python 包、桌面版与 Docker），支持编辑组件、调试流程并发布为 HTTP API 或 MCP 服务。 | AI 工具 | 156718 |
| [LangGraph](docs/langgraph.md#中文) | 用于构建有状态多步骤智能体的 Python 图编排框架，支持状态转移与分支控制、持久化检查点、中断恢复执行以及运行中人工介入检查或修改状态。 | AI 工具 | 45067 |
| [Last30Days Skill](docs/last30days-skill.md#中文) | 跨宿主智能体调研技能（/last30days），并行检索 Reddit、X、YouTube、HN、Polymarket 等并按真实互动评分生成引用简报。 | AI 工具 | 69671 |
| [Laya](docs/laya.md#中文) | 支持 CPU/GPU 的非自回归决策推理引擎（含 Python 库、HTTP 服务与 MCP 扩展），用于文本分类、选项判断、评分路由并输出置信度。 | AI 工具 | 35592 |
| [Laya-MLX](docs/laya-mlx.md#中文) | 面向 Apple Silicon 的原生 MLX 决策推理库与 CLI，通过单次双向前向计算在本地完成受约束文本分类、选项选择、真假判断、路由与校准评分。 | AI 工具 | 7107 |
| [LeRobot](docs/lerobot.md#中文) | Hugging Face 机器人学习库与 CLI（lerobot-train/eval），对齐视频与 Parquet 示范数据并在仿真中训练评估策略。 | AI 工具 | 29776 |
| [LibreChat](docs/librechat.md#中文) | 基于 Docker 自托管的多模型对话与智能体 Web 工作台，统一支持附件检索、代码执行工具、角色权限控制、上下文统计与调用轨迹追踪。 | AI 工具 | 47227 |
| [LightRAG](docs/lightrag.md#中文) | 结合实体关系知识图谱与向量检索的 Python RAG 框架，提供 Web UI、REST API 与 Docker 部署，支持增量索引、重排与多存储后端。 | AI 工具 | 40741 |
| [Linger](docs/linger.md#中文) | 运行在本机的开源个人智能体（桌面端与 Docker），内置 PolyStrata 分层本地推理、Wiki 长期记忆、桌面/浏览器自动化与多智能体协作。 | AI 工具 | 5377 |
| [llama.cpp](docs/llama-cpp.md#中文) | 基于 ggml 的 C/C++ 本地大模型与多模态推理引擎，提供 llama cli、OpenAI 兼容 llama serve 服务及多硬件后端加速。 | AI 工具 | 135378 |
| [LlamaFactory](docs/llamafactory.md#中文) | 统一的大模型微调套件（含 CLI、Docker 与 LlamaBoard 界面），支持 SFT、偏好训练、全参/LoRA/QLoRA 微调与适配器合并。 | AI 工具 | 76084 |
| [LlamaIndex Framework](docs/llama-index.md#中文) | 面向 RAG 与上下文增强智能体的 Python 数据框架，提供多源数据连接器、向量与结构化索引、检索器、查询引擎及重排序扩展接口。 | AI 工具 | 52926 |
| [llm.asm](docs/llm-asm.md#中文) | 纯 x86-64 汇编大模型推理与 Mini-GPT 训练实现（含 asm-llm 静态 ELF 与裸机镜像），零依赖运行 Qwen3-0.6B。 | AI 工具 | 5732 |
| [llmfit](docs/llmfit.md#中文) | 检测 CPU、内存与显存以估算本地模型及量化版本在 Ollama、llama.cpp、MLX 下的适配度，提供 TUI、Web、CLI/API 与基准入口。 | AI 工具 | 39014 |
| [LLMLingua](docs/llmlingua.md#中文) | 压缩长提示和上下文，减少送入模型的词元数。 | AI 工具 | 7182 |
| [LMDeploy](docs/lmdeploy.md#中文) | 面向语言模型与视觉语言模型的 Python 压缩与推理部署工具集，提供 TurboMind/PyTorch 双引擎、权重与 KV 量化及连续批处理服务。 | AI 工具 | 8149 |
| [LobeHub](docs/lobehub.md#中文) | 支持 Docker 自托管的 Web AI 工作台，集成多模型对话、自定义角色、多智能体团队协作以及 MCP 与 Skills 插件扩展。 | AI 工具 | 85696 |
| [Locally Uncensored](docs/locally-uncensored.md#中文) | 本地优先的跨平台桌面 AI 工作台，集成模型对话、本地文档问答、ComfyUI 图像视频生成、仓库级编码智能体与 MCP 工具调用。 | AI 工具 | 6487 |
| [Magnitude](docs/magnitude.md#中文) | 把稀疏 MoE GGUF 模型分层调度至 GPU、内存与 SSD 的本地推理引擎，提供桌面端、CLI、Docker 与 OpenAI 兼容 API。 | AI 工具 | 13364 |
| [Magpie](docs/magpie.md#中文) | 提供 CLI、TUI、Web 与桌面端的本地大模型网关，支持多协议转换、已登录订阅复用、多账号故障转移、用量统计与可选隐私脱敏。 | AI 工具 | 36740 |
| [mattergen](docs/mattergen.md#中文) | 按目标材料性质生成无机晶体候选结构，供后续计算筛选。 | AI 工具 | 1881 |
| [mctx](docs/mctx.md#中文) | 在 JAX 中批量执行蒙特卡洛树搜索，根据策略与价值估计选择动作。 | AI 工具 | 2701 |
| [MedicalNet](docs/medicalnet.md#中文) | 利用预训练三维 ResNet 做体数据迁移学习，训练分割模型并生成检查点。 | AI 工具 | 2294 |
| [Megatron-LM](docs/megatron-lm.md#中文) | 用张量和流水线并行分配 Transformer 预训练任务，生成分布式检查点。 | AI 工具 | 18931 |
| [Mem0](docs/mem0.md#中文) | 提供 Python/JS SDK 与自托管服务的智能体记忆层，支持在多轮大模型任务间提取、存储并检索用户偏好、会话事实与智能体记忆。 | AI 工具 | 69107 |
| [MemoraX Code](docs/memorax-code.md#中文) | 面向 Codex、Claude Code 等 11 款编码客户端的 CLI 与技能记忆插件，支持跨会话自动沉淀并检索仓库架构、流程记忆与工程经验。 | AI 工具 | 2306 |
| [micrograd](docs/micrograd.md#中文) | 紧凑的 Python 教学级标量反向自动微分引擎（Value 与 backward()），附带极简多层感知机模块与 Graphviz 计算图可视化示例。 | AI 工具 | 18968 |
| [Microsoft 365 Agents SDK](docs/microsoft-agents.md#中文) | 为多个对话渠道接入智能体，处理会话事件和答复。 | AI 工具 | 1135 |
| [Microsoft Copilot SDK](docs/copilot-sdk.md#中文) | 在应用中启动 Copilot 会话，委托规划、工具调用和文件编辑。 | AI 工具 | 10809 |
| [Microsoft Skills](docs/microsoft-skills.md#中文) | 给编程智能体安装微软 SDK 技能，按服务接口生成接入代码。 | AI 工具 | 3395 |
| [microsoft-ui-reactor](docs/microsoft-ui-reactor.md#中文) | 让编程助手按 Reactor 技能生成原生 Windows 界面，检查构建诊断。 | AI 工具 | 1035 |
| [MInference](docs/minference.md#中文) | 对长上下文应用稀疏注意力，减少模型预填充计算量。 | AI 工具 | 1233 |
| [MiniCPM](docs/minicpm.md#中文) | 面向端侧智能体的开源稀疏 MoE 大模型系列（提供 GGUF、MLX、GPTQ 权重与部署技能），可在手机与电脑本地驱动工作与编码智能体。 | AI 工具 | 12127 |
| [MiniMax Code](docs/minimax-code.md#中文) | 开源编码智能体运行时，提供 mcode 终端 TUI、无头 CLI、TS/Python SDK 与 ACP 服务，支持程序化工具调用与多工作流协调。 | AI 工具 | 3376 |
| [MiniMind](docs/minimind.md#中文) | 原生 PyTorch 小参数语言模型全流程实现，涵盖数据处理、从零预训练、SFT、LoRA、偏好对齐、工具调用及 OpenAI 兼容流式推理服务。 | AI 工具 | 65498 |
| [MiroFish](docs/mirofish.md#中文) | 基于 Node.js、Python 与 Docker 的多智能体群体模拟平台，从种子资料抽取实体与角色设定，运行带记忆的多轮情景推演并生成分析报告。 | AI 工具 | 85784 |
| [MLX LM](docs/mlx-lm.md#中文) | 基于 Apple MLX 统一内存的 Python CLI 与开发包，支持在 Apple Silicon 上本地加载、量化、流式推理及微调语言模型。 | AI 工具 | 7671 |
| [MMdnn](docs/mmdnn.md#中文) | 在深度学习框架之间转换模型结构与权重，辅助迁移推理代码。 | AI 工具 | 5798 |
| [MNN](docs/mnn.md#中文) | 在移动设备上加载 MNN 模型，按后端配置建立推理会话并读取输出张量。 | AI 工具 | 16882 |
| [Model-Optimizer](docs/model-optimizer.md#中文) | 对模型执行训练后量化和校准，为部署导出低精度检查点。 | AI 工具 | 5892 |
| [morph-net](docs/morph-net.md#中文) | 根据算力预算正则化神经网络，调整层宽以降低计算成本。 | AI 工具 | 1043 |
| [ms-agent](docs/ms-agent.md#中文) | 把智能体任务嵌入 Python 脚本，也能在终端和网页工作区查看执行过程。 | AI 工具 | 4453 |
| [ms-swift](docs/ms-swift.md#中文) | 用统一命令行微调、部署和评测语言及多模态模型，加载检查点验证输出。 | AI 工具 | 16394 |
| [MuJoCo](docs/mujoco.md#中文) | 支持 C 与 Python 接口（mujoco.mj_step）及交互查看器的多关节接触动力学物理仿真引擎，用于机器人建模、控制策略测试与强化学习轨迹生成。 | AI 工具 | 19383 |
| [MuJoCo Playground](docs/mujoco-playground.md#中文) | 在机器人仿真场景中运行控制策略，观察动作与状态变化。 | AI 工具 | 2459 |
| [mujoco_menagerie](docs/mujoco-menagerie.md#中文) | 复用机器人场景和关节模型，在 MuJoCo 中查看结构与运动。 | AI 工具 | 4751 |
| [mujoco_mpc](docs/mujoco-mpc.md#中文) | 在物理仿真中滚动优化控制序列，实现实时运动控制。 | AI 工具 | 1802 |
| [mujoco_warp](docs/mujoco-warp.md#中文) | 在 GPU 上并行运行机器人仿真，通过基准脚本观察吞吐与场景。 | AI 工具 | 1773 |
| [nacos](docs/nacos.md#中文) | 通过注册中心列出、下载并合并团队共享的智能体技能。 | AI 工具 | 33622 |
| [nccl](docs/nccl.md#中文) | 提供跨 GPU 集合通信原语，用归约测试评估训练节点间的数据交换。 | AI 工具 | 5333 |
| [nccl-tests](docs/nccl-tests.md#中文) | 测量多 GPU 集合通信带宽和延迟，检查分布式训练节点上的归约结果。 | AI 工具 | 1728 |
| [ncnn](docs/ncnn.md#中文) | 将 PyTorch 网络转换为 ncnn 模型，在移动端 CPU 或 Vulkan GPU 上执行推理。 | AI 工具 | 24342 |
| [Nemotron](docs/nemotron.md#中文) | 把模型定制需求拆成有依赖关系的步骤，检查产物衔接并生成 YAML 配置。 | AI 工具 | 2900 |
| [Noodle](docs/noodle.md#中文) | 把待办事项分配给编码智能体，在独立的 Git 工作树中执行任务，并通过本地面板查看队列和提交。 | AI 工具 | 3185 |
| [Not Sandboxed (Prompt Injection Firewall)](docs/cybersecurity-projects.md#中文) | Cybersecurity Projects 中的提示注入防火墙子项目（Python 库、CLI 与实验代理），提供不可信数据边界标记、工具调用策略与密钥输出拦截。 | AI 工具 | 9554 |
| [NVFlare](docs/nvflare.md#中文) | 模拟多个客户端在本地训练并汇总更新，检查联邦学习的逐轮结果。 | AI 工具 | 1048 |
| [NVIDIA Isaac GR00T](docs/isaac-gr00t.md#中文) | NVIDIA 开源通用人形与双臂机器人视觉-语言-动作（VLA）基础模型栈（GR00T N1.7），结合 VLM 骨干与扩散动作头，提供 LeRobot 格式微调、零样本推理、基准评测及 TensorRT/Jetson Thor 部署。 | AI 工具 | 8549 |
| [NVIDIA PhysicsNeMo](docs/nvidia-physicsnemo.md#中文) | NVIDIA 开源的 PyTorch 物理 AI 与科学机器学习框架，提供 FNO、MeshGraphNet 等神经算子、多卡域并行与训练配方。 | AI 工具 | 3857 |
| [Obsidian Skills](docs/obsidian-skills.md#中文) | Obsidian 官方 Agent Skills 技能集，教 AI 智能体按专属语法读写双向链接笔记、Bases 视图、JSON Canvas 画布与知识库。 | AI 工具 | 56363 |
| [Octo](docs/octo.md#中文) | 基于 80 万条轨迹预训练的 JAX Transformer 扩散通用机器人策略库（Octo-Base/Small），支持语言与目标图像条件推理、新动作空间微调及 OpenX 数据加载。 | AI 工具 | 1884 |
| [Octop](docs/octop.md#中文) | 可自托管的多用户、多智能体协作助手平台，提供专家角色库、Web/CLI/消息渠道接入、定时任务、知识图谱与 MCP/ACP 接口。 | AI 工具 | 12113 |
| [Ollama](docs/ollama.md#中文) | 跨平台本地大模型运行时，提供 ollama 命令行、本地 REST API、桌面应用与 Docker 镜像，用于拉取、管理和服务化运行开源模型。 | AI 工具 | 187285 |
| [oMLX](docs/omlx.md#中文) | 面向 Apple Silicon（macOS 15+）的本地大模型推理服务与菜单栏管理工具，支持连续批处理、内存/SSD 分层 KV 缓存与按需加载。 | AI 工具 | 23663 |
| [Open Interpreter](docs/open-interpreter.md#中文) | 基于 Rust 重写的跨平台终端编码智能体（现行主线），支持多模型提供商接入、文件与命令工具调用、MCP/ACP 协议、技能扩展及原生系统沙箱。 | AI 工具 | 68895 |
| [Open WebUI](docs/open-webui.md#中文) | 支持 pip 与 Docker 自托管的 AI Web 交互界面，统一连接本地 Ollama 与 OpenAI 兼容模型接口并提供文档知识库对话。 | AI 工具 | 158918 |
| [open_spiel](docs/open-spiel.md#中文) | 在可复现的博弈环境中运行多智能体策略，比较各方收益。 | AI 工具 | 5696 |
| [open_x_embodiment](docs/open-x-embodiment.md#中文) | 加载多种机器人演示轨迹，对比 RT-1-X 动作预测与记录值。 | AI 工具 | 2142 |
| [OpenAI Agents SDK](docs/openai-agents-python.md#中文) | OpenAI 官方 Python 多智能体编排 SDK，提供工具调用、安全护栏、智能体交接（Handoffs）、会话历史管理、执行轨迹追踪及实时语音组件。 | AI 工具 | 30735 |
| [OpenBot Application Template](docs/copilotkit-openbot.md#中文) | 基于 Bun/Docker 的开源 AI 助手工作区 Web 应用模板，连接模型、AG-UI 智能体与 MCP 工具（运行需单独许可的 CopilotKit Intelligence）。 | AI 工具 | 12624 |
| [openclaw-weixin](docs/openclaw-weixin.md#中文) | 把微信消息接入 OpenClaw 网关，让智能体在聊天会话中收发文本和媒体。 | AI 工具 | 1141 |
| [OpenCode](docs/opencode.md#中文) | 开源终端 CLI/TUI 与桌面端 AI 编码智能体，提供只读规划（plan）与代码实施（build）双模式切换、命令权限确认及多步骤检索子代理。 | AI 工具 | 227359 |
| [OpenDots](docs/opendots.md#中文) | 持久化 AI 同事应用社区模板，支持通过 Web、移动端与消息渠道交互，并为每个 Agent 配备独立电脑工作区（依赖 CopilotKit 后端）。 | AI 工具 | 6624 |
| [OpenFuse](docs/openfuse.md#中文) | 提供 Web、React Native 移动端与任务后端的个人智能体应用模板，内置持久化浏览器、终端、可选 Linux 工作区、人工接管及邮件日历适配。 | AI 工具 | 6496 |
| [OpenHands](docs/openhands.md#中文) | 可自托管的软件工程智能体开发平台（提供 Web 界面、CLI 与隔离执行环境），支持多模型仓库代码修改、命令行工具执行与变更审查。 | AI 工具 | 93582 |
| [OpenJudge](docs/openjudge.md#中文) | 为模型回答配置评分规则或模型裁判，异步返回逐条评分与解释。 | AI 工具 | 1179 |
| [OpenMAIC](docs/openmaic.md#中文) | 支持 Docker 自托管的多智能体交互式课堂 Web 平台，可将主题或文档转化为含 AI 教师与同学互动的课件、白板、测验、语音讲解与项目活动。 | AI 工具 | 43722 |
| [OpenMausBot](docs/openmausbot.md#中文) | 跨平台桌面多智能体协作客户端，以联系人和群聊组织 Claude、Codex 等编码助手，集成独立工作区、审批卡片、定时任务与 MCP 控制。 | AI 工具 | 23982 |
| [openpi](docs/openpi.md#中文) | Physical Intelligence 开源的具身机器人视觉-语言-动作（VLA）模型库（含 π₀、π₀-FAST 与 π₀.₅），支持 JAX/PyTorch 策略推理、openpi-client 客户端及 DROID/LeRobot 数据集的 LoRA 与全量微调。 | AI 工具 | 15123 |
| [OpenRLHF](docs/openrlhf.md#中文) | 基于 Ray、vLLM 与 DeepSpeed 的分布式大模型后训练 Python 框架，支持 SFT、奖励建模、PPO/GRPO 强化学习与多轮智能体训练。 | AI 工具 | 10162 |
| [OpenViking](docs/openviking.md#中文) | 支持自托管的智能体虚拟文件系统上下文库（提供 SDK、API、CLI 与 Studio），支持目录分层摘要、子树检索、会话记忆与快照版本管理。 | AI 工具 | 42305 |
| [OpenVLA](docs/openvla.md#中文) | 开源通用机器人操作视觉-语言-动作（VLA）模型与 PyTorch FSDP 训练微调框架，支持通过 Hugging Face transformers 加载 openvla-7b 推理，以及在 RLDS / Open X-Embodiment 数据集上进行 LoRA 与全参数微调。 | AI 工具 | 7455 |
| [OpenVLA-OFT](docs/openvla-oft.md#中文) | 面向 OpenVLA 视觉-语言-动作模型的高速微调与连续动作块推理框架，支持多视角图像与本体状态输入、L1/扩散动作头、LoRA 微调及 LIBERO/ALOHA 部署。 | AI 工具 | 1459 |
| [OpenWorker](docs/openworker.md#中文) | 本地优先的桌面 AI 办公助手与 TypeScript/Rust 智能体 SDK，支持本地或云模型、MCP 连接器、分级人工审批治理与命令沙箱。 | AI 工具 | 22258 |
| [optax](docs/optax.md#中文) | 组合梯度变换和优化算法，在 JAX 训练循环更新参数。 | AI 工具 | 2390 |
| [Paddle](docs/paddle.md#中文) | 把数组转换为张量，用飞桨的自动微分和训练组件构建深度学习模型。 | AI 工具 | 24169 |
| [PaddleFormers](docs/paddleformers.md#中文) | 用统一的分词器和因果语言模型接口加载预训练权重，生成文本续写。 | AI 工具 | 12957 |
| [Paperclip](docs/paperclip.md#中文) | 自托管的 AI 团队协作控制平面，通过组织架构、目标拆解、权限边界、原生 Runner 与成本预算统一调度已有智能体并跟踪执行开销。 | AI 工具 | 114265 |
| [PARL](docs/parl.md#中文) | 把强化学习中的采样对象分配到远程工作进程，让本地学习器并行收集经验。 | AI 工具 | 3456 |
| [PEFT](docs/peft.md#中文) | Hugging Face 参数高效微调 Python 库，提供 LoRA、提示学习与量化适配器训练，无缝集成 Transformers 与 Diffusers。 | AI 工具 | 21899 |
| [Personal-AI-Router](docs/personal-ai-router.md#中文) | 发现局域网中的推理节点，根据模型可用性和负载把独立请求转发到合适的机器。 | AI 工具 | 1870 |
| [Pi](docs/pi.md#中文) | 极简可扩展的 AI 智能体框架与编码助手 CLI（pi），提供统一多模型 API、工具调用运行时、终端 TUI 与 TypeScript SDK。 | AI 工具 | 129474 |
| [PilotDeck](docs/pilotdeck.md#中文) | 支持桌面端、Web、CLI、消息渠道与 MCP 的多工作区智能体工作台，按独立工作区隔离文件与可编辑项目记忆，统一管理技能与长时任务。 | AI 工具 | 4998 |
| [pipcook](docs/pipcook.md#中文) | 按 JSON 流程配置训练 MobileNet 图像分类器，并从导出目录执行预测。 | AI 工具 | 2591 |
| [poml](docs/poml.md#中文) | 用标记语言组织提示模板，渲染上下文与示例供模型使用。 | AI 工具 | 4967 |
| [power-platform-skills](docs/power-platform-skills.md#中文) | 加载 Power Platform 插件，辅助生成 Dataverse 应用和数据操作代码。 | AI 工具 | 1272 |
| [Prime Agent](docs/prime-agent.md#中文) | 带后台守护进程与持久 Python 环境的智能体运行时，支持子智能体编排、会话记忆与长期编码和研究任务执行。 | AI 工具 | 22746 |
| [promptflow](docs/promptflow.md#中文) | 串联提示与 Python 工具，测试聊天流程并比较评测结果。 | AI 工具 | 11305 |
| [prompty](docs/prompty.md#中文) | 在提示文件中管理模型配置和模板，渲染并测试模型请求。 | AI 工具 | 1293 |
| [ProtoMotions](docs/protomotions.md#中文) | 在人形机器人仿真环境中回放动作数据，比较多个并行环境里的姿态轨迹。 | AI 工具 | 2544 |
| [Pydantic AI](docs/pydantic-ai.md#中文) | 基于类型校验的 Python 智能体框架，支持结构化输出、工具编排、子智能体、持久执行、多模型适配与 Pydantic Evals 评测。 | AI 工具 | 21255 |
| [PyRIT](docs/pyrit.md#中文) | 在图形界面复核已授权的生成式 AI 安全评测，比较模型输出与评分。 | AI 工具 | 5489 |
| [Qwen Code](docs/qwen-code.md#中文) | 跨 qwen 命令行、编辑器与桌面的 AI 编程智能体，支持多模型接口、子智能体、Skills、MCP 工具及无界面模式。 | AI 工具 | 30668 |
| [Qwen-MM-Plugins](docs/qwen-mm-plugins.md#中文) | 为智能体安装多模态技能，把教程视频整理成带插图的 PDF 笔记。 | AI 工具 | 3261 |
| [QwenPaw](docs/qwenpaw.md#中文) | 在本机启动个人助手，配置模型和消息渠道来处理跨会话任务。 | AI 工具 | 38829 |
| [RAGFlow](docs/ragflow.md#中文) | 支持 Docker 部署的 RAG 引擎与问答服务，整合深度文档解析分块、知识图谱组织、重排序及带引用溯源的智能体检索。 | AI 工具 | 94306 |
| [Rakazo](docs/rakazo.md#中文) | 基于 Docker 自托管的 AI 团队协作工作台，支持多智能体群聊委派、长期记忆、定时例行任务、浏览器操作与沙箱电脑。 | AI 工具 | 8776 |
| [RD-Agent](docs/rd-agent.md#中文) | 自动提出量化研究假设，运行因子实验并比较结果。 | AI 工具 | 16011 |
| [ReMe](docs/reme.md#中文) | 用文件服务保存和整理工作笔记，让后续智能体读取上次任务的交接内容。 | AI 工具 | 3977 |
| [ResearchStudio](docs/researchstudio.md#中文) | 按研究阶段组合技能，从问题定义推进到论文草稿。 | AI 工具 | 4120 |
| [responsible-ai-toolbox](docs/responsible-ai-toolbox.md#中文) | 在交互面板中比较模型误差，查看特征解释与群体差异。 | AI 工具 | 1874 |
| [RL](docs/rl.md#中文) | 对语言模型执行 GRPO、监督微调和偏好优化，用配置文件切换分布式训练后端。 | AI 工具 | 2226 |
| [RLax](docs/rlax.md#中文) | 用 JAX 组合强化学习更新函数，计算策略与价值学习目标。 | AI 工具 | 1455 |
| [RoboticsDiffusionTransformer (RDT-1B)](docs/roboticsdiffusiontransformer.md#中文) | 面向双臂与移动操作机器人的十亿参数扩散 Transformer 基座模型（RDT-1B/170M），从语言指令与多视角 RGB 图像预测 64 步动作序列并支持 ManiSkill 与 ALOHA 部署。 | AI 工具 | 1831 |
| [rrsi](docs/rrsi.md#中文) | 搜索智能体框架的候选改动，按任务表现筛选提示和工具配置。 | AI 工具 | 1928 |
| [Ruflo](docs/ruflo.md#中文) | 面向编码智能体的任务编排工具，提供 CLI、控制台、Claude Code 插件与 MCP 接口，支持多角色协作与持久向量记忆检索。 | AI 工具 | 81892 |
| [RULER](docs/ruler.md#中文) | 按上下文长度生成合成检索与推理任务，对比标称窗口和模型能有效利用的长度。 | AI 工具 | 1663 |
| [sagemaker-python-sdk](docs/sagemaker-python-sdk.md#中文) | 在 Python 中配置云端训练任务，通过 ModelBuilder 准备模型部署。 | AI 工具 | 2275 |
| [scenic](docs/scenic.md#中文) | 配置计算机视觉基线，在 JAX 中训练和比较图像模型。 | AI 工具 | 3857 |
| [science-skills](docs/science-skills.md#中文) | 为科研智能体加载任务技能，按说明组织分析步骤与代码。 | AI 工具 | 3913 |
| [Sellbird](docs/sellbird.md#中文) | 运行在 Claude/Codex 智能体内的开源外拓平台，完成客户发现、邮箱核验、邮件撰写发送与回复处理。 | AI 工具 | 9913 |
| [semantic-kernel](docs/semantic-kernel.md#中文) | 把模型和插件组合到应用中，用内核调度函数调用。 | AI 工具 | 28924 |
| [sentencepiece](docs/sentencepiece.md#中文) | 从原始语料学习子词词表，将句子编码为词元并解码还原。 | AI 工具 | 12251 |
| [SGLang](docs/sglang.md#中文) | 面向大语言模型、视觉语言模型与 SGLang Diffusion 图像音视频生成的高性能 Python/Docker 推理服务框架及强化学习采样后端。 | AI 工具 | 38977 |
| [skill-recorder](docs/skill-recorder.md#中文) | 录制屏幕操作并分析步骤，将工作流程整理成可编辑的技能文件。 | AI 工具 | 6066 |
| [skill-up](docs/skill-up.md#中文) | 按 YAML 测试用例评估智能体技能，检查答复、工具调用和文件改动并生成报告。 | AI 工具 | 1605 |
| [SkillOpt](docs/skillopt.md#中文) | 用任务样例优化自然语言技能，生成可反复使用的技能说明。 | AI 工具 | 20403 |
| [skills](docs/nvidia-skills.md#中文) | 给编程智能体安装 NVIDIA 工具技能，例如指导生成 cuOpt 优化模型代码。 | AI 工具 | 4669 |
| [Skills for Fabric](docs/skills-for-fabric.md#中文) | 安装 Fabric 数据技能，让智能体辅助处理分析项目。 | AI 工具 | 1461 |
| [smolagents](docs/smolagents.md#中文) | Hugging Face 轻量 Python 智能体库，提供代码驱动的 CodeAgent、MCP/Hub 工具接入及 Docker/E2B/Modal 沙箱执行。 | AI 工具 | 30404 |
| [SoL-Pi](docs/sol-pi.md#中文) | 为编程助手切换模型，另可安装多智能体协作模块来分配研究任务。 | AI 工具 | 3776 |
| [sonnet](docs/sonnet.md#中文) | 用 Sonnet 模块组装神经网络，复用 TensorFlow 参数和线性层。 | AI 工具 | 9981 |
| [spring-ai-alibaba](docs/spring-ai-alibaba.md#中文) | 把多个智能体编排成带状态的决策图，用离线退款样例检查路由与审批结果。 | AI 工具 | 11301 |
| [StarNet](docs/starnet.md#中文) | 支持 macOS 与 Windows 的多智能体桌面工作台，以像素空间站房间与通道管理本机智能体的工作区、模型、记忆与任务交接。 | AI 工具 | 1854 |
| [StarVLA](docs/starvla.md#中文) | 模块化视觉-语言-动作（VLA）具身机器人模型开发与微调框架，集成 MoE/λ0 扩展及 LIBERO、SIMPLE、HUMANO、RoboCasa365 仿真评测。 | AI 工具 | 4059 |
| [Strata](docs/strata.md#中文) | 免费开源的本地大模型推理工具，提供 OpenAI 与 Anthropic 兼容接口，可把 Claude Code、Codex 等编程工具接到本地模型。 | AI 工具 | 66223 |
| [Stream Agents](docs/getstream-agents.md#中文) | 基于 Go 的多模态文本、实时语音与视频 AI 智能体后端与多语言 SDK 平台，采用目录+YAML 编排模型路由、知识库、按需技能、电话语音、沙箱护栏与会话持久化。 | AI 工具 | 8277 |
| [Suparagent](docs/suparagent.md#中文) | 连接本地 CLI 或 API 模型引擎与可选 Docker 隔离电脑的多智能体桌面工作台，提供工作区、记忆、例行任务与人工审批控制。 | AI 工具 | 7087 |
| [Supermemory](docs/supermemory.md#中文) | 可自托管的长期记忆与上下文引擎，提供 HTTP API、助手插件与 MCP 接口以提取对话事实、构建画像并跨会话检索历史。 | AI 工具 | 31641 |
| [SuperMimic](docs/supermimic.md#中文) | 面向宇树 G1 人形机器人的 Python 动作跟踪研究代码库，使用可微世界模型训练与回放全身运动控制策略。 | AI 工具 | 1646 |
| [Switchyard](docs/switchyard.md#中文) | 根据请求内容与工具反馈在不同模型间路由，返回所选模型标识。 | AI 工具 | 3958 |
| [SynapseML](docs/synapseml.md#中文) | 在 Spark 数据上分布式训练 LightGBM，生成回归预测模型。 | AI 工具 | 5267 |
| [synthid-text](docs/synthid-text.md#中文) | 在生成文本中加入 SynthID 水印，并评测检测结果。 | AI 工具 | 1289 |
| [T-MAC](docs/t-mac.md#中文) | 通过查找表执行低比特模型计算，在 CPU 或 NPU 上运行语言模型推理。 | AI 工具 | 1018 |
| [tabfm](docs/tabfm.md#中文) | 在表格上下文中预测类别和概率，无需为每份数据重新训练模型。 | AI 工具 | 2890 |
| [teamai-cli](docs/teamai-cli.md#中文) | 从团队 Git 仓库同步智能体技能、规则和审阅配置，统一开发会话的工具设置。 | AI 工具 | 6117 |
| [TensorRT](docs/tensorrt.md#中文) | 将 ONNX 网络构建为 GPU 推理引擎，测量吞吐量和延迟。 | AI 工具 | 13562 |
| [TensorRT-LLM](docs/tensorrt-llm.md#中文) | 面向 NVIDIA GPU 的大模型与视觉生成推理优化库，提供 Python LLM API、融合注意力/MoE 算子、推测解码与多卡多节点部署。 | AI 工具 | 15084 |
| [text-to-text-transfer-transformer](docs/text-to-text-transfer-transformer.md#中文) | 把语言任务转换为文本到文本形式，训练和评估 T5 模型。 | AI 工具 | 6569 |
| [TextWorld](docs/textworld.md#中文) | 生成文字冒险环境，使用文本命令训练并评估决策智能体。 | AI 工具 | 1480 |
| [TimeCraft](docs/timecraft.md#中文) | 准备跨领域时序数据，用扩散模型生成合成序列。 | AI 工具 | 1101 |
| [TimesFM](docs/timesfm.md#中文) | Google Research 时间序列预测库（PyTorch/Flax/MLX），支持分位数预测与协变量，涵盖 Apache-2.0 代码及 ≤2.5 权重。 | AI 工具 | 35602 |
| [TinyTroupe](docs/tinytroupe.md#中文) | 定义具有不同人格的模拟角色，在共享环境中观察多轮互动。 | AI 工具 | 7802 |
| [TransformerEngine](docs/transformerengine.md#中文) | 将 Transformer 线性层和注意力替换为支持低精度计算的组件，训练时管理数值缩放。 | AI 工具 | 3645 |
| [Transformers](docs/transformers.md#中文) | Hugging Face Python 模型框架，通过统一的模型、处理器与 pipeline 接口支持文本、视觉、音频及多模态模型的加载、训练与推理。 | AI 工具 | 169089 |
| [Triton-distributed](docs/triton-distributed.md#中文) | 编写分布式 GPU 计算与通信内核，用 LittleKernel 基准比较矩阵乘法优化效果。 | AI 工具 | 1612 |
| [TRL](docs/trl.md#中文) | Hugging Face 大模型后训练 Python 库与 CLI，集成 PEFT/Accelerate，提供 SFT、DPO、KTO 及异步 GRPO 训练器。 | AI 工具 | 19750 |
| [tunix](docs/tunix.md#中文) | 对语言模型执行后训练，使用策略蒸馏改进模型行为。 | AI 工具 | 2566 |
| [Tutel](docs/tutel.md#中文) | 在多 GPU 训练中路由专家网络，执行稀疏混合专家层计算。 | AI 工具 | 1031 |
| [TypeChat](docs/typechat.md#中文) | 将自然语言指令转换为 JSON，按 TypeScript 类型校验模型响应。 | AI 工具 | 8777 |
| [Ultralytics YOLO](docs/ultralytics.md#中文) | 基于 PyTorch 的计算机视觉框架，提供 yolo CLI 与 Python SDK，支持目标检测、实例分割、姿态估计、跟踪、训练与 ONNX 导出。 | AI 工具 | 64619 |
| [uncertainty-baselines](docs/uncertainty-baselines.md#中文) | 复现不确定性估计基线，在 CIFAR 等任务上比较模型可靠性。 | AI 工具 | 1608 |
| [UniRL](docs/unirl.md#中文) | 为多模态生成模型配置奖励与采样策略，用强化学习更新扩散模型权重。 | AI 工具 | 1081 |
| [Unsloth](docs/unsloth.md#中文) | 面向语言、扩散、语音与嵌入模型的 Python 高效运行与微调工具库，并附带本地桌面/Studio 可视化工作流。 | AI 工具 | 79601 |
| [uzu](docs/uzu.md#中文) | 可嵌入应用的 Rust 本地推理引擎，提供 Swift、Python 与 TypeScript 绑定，支持结构化输出、工具调用及 OpenAI 兼容服务。 | AI 工具 | 3358 |
| [V-JEPA 2](docs/vjepa2.md#中文) | Meta FAIR 视频自监督编码器与动作条件世界模型 PyTorch 库（V-JEPA 2 / 2-AC / 2.1），支持稠密时空特征提取、动作预测及单目图像目标机械臂规划。 | AI 工具 | 5117 |
| [VeOmni](docs/veomni.md#中文) | 用 VeOmni 对 Qwen3 做多轮监督微调，按配置分配训练任务并生成检查点。 | AI 工具 | 2363 |
| [verl](docs/verl.md#中文) | 组合 FSDP/Megatron-LM 训练后端与 vLLM/SGLang 采样引擎的大模型强化学习后训练库，支持 PPO、GRPO 及多轮工具任务。 | AI 工具 | 24264 |
| [veScale](docs/vescale.md#中文) | 用 RaggedShard 表示不均匀张量分片，通过测试检查大模型并行训练的数据布局。 | AI 工具 | 1059 |
| [vizier](docs/vizier.md#中文) | 声明黑盒优化目标，按试验结果推荐下一组超参数。 | AI 工具 | 1685 |
| [vLLM](docs/vllm.md#中文) | 面向语言和多模态模型的推理与服务框架，提供请求批处理、分布式推理及兼容常见客户端的 API。 | AI 工具 | 97064 |
| [warp](docs/warp.md#中文) | 把 Python 物理仿真函数即时编译为并行内核，逐步更新粒子位置和速度。 | AI 工具 | 8978 |
| [waza](docs/waza.md#中文) | 用 YAML 定义智能体评测集，比较技能在测试任务上的表现。 | AI 工具 | 1571 |
| [weathernext](docs/weathernext.md#中文) | 加载全球大气场数据，生成中期天气和气旋预报。 | AI 工具 | 7795 |
| [Weave Router](docs/weave-router.md#中文) | 兼容 Anthropic、OpenAI 与 Gemini 接口的模型路由代理与 CLI，通过 HMM 分类器按请求动态选模以降低智能体调用成本。 | AI 工具 | 6339 |
| [WeKnora](docs/weknora.md#中文) | 支持 Docker 与 SQLite Lite 部署的企业文档知识库及 RAG 服务，整合文档解析、RRF 混合检索、智能体问答与 Wiki 工作流。 | AI 工具 | 37540 |
| [WePocketModel](docs/wepocketmodel.md#中文) | 在同一小型多模态模型上切换文本生成、向量提取和决策任务。 | AI 工具 | 1311 |
| [x-algorithm](docs/x-algorithm.md#中文) | xAI 开源的 X 平台 For You 信息流推荐与可见性过滤系统，含 Rust 候选编排流水线及支持本地合成数据单卡训练与 gRPC 推理的 JAX Phoenix 双塔召回与 Transformer 排序模型。 | AI 工具 | 35052 |
| [XERJ](docs/xerj.md#中文) | 基于本地 Rust 引擎（Apache-2.0 源码）的智能体搜索引擎，索引代码、文档与日志并通过 CLI、MCP 及 Elasticsearch 兼容接口提供混合检索。 | AI 工具 | 19162 |
| [XNNPACK](docs/xnnpack.md#中文) | 为机器学习框架接入优化算子，在多种处理器上加速神经网络推理。 | AI 工具 | 2557 |

</details>

<a id="included-development"></a>

<details>
<summary><strong>开发辅助</strong> · 391 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [100x Engineer Skill](docs/100x-engineer-skill.md#中文) | 面向 Claude Code、Cursor 与 Codex 的编码技能及 100x 验证 CLI，通过属性建模检查与二次模型复审交付可上线代码。 | 开发辅助 | 4195 |
| [2010 Rust Rewrite Mashup](docs/2010-rust-rewrite-mashup.md#中文) | 基于 Rust 的桌面游戏重实现与混搭实验项目，读取用户自有 MW2/Skate 3 资源与体素地图，用于研究引擎物理与资源兼容。 | 开发辅助 | 951 |
| [AdaptiveCards](docs/adaptivecards.md#中文) | 用共享 JSON 格式描述交互卡片，交给不同宿主渲染。 | 开发辅助 | 1977 |
| [affectUI](docs/affectui.md#中文) | 面向 AI 智能体交互界面的 MIT 开源单文件 React 19 组件库，覆盖工具调用、运行追踪、交接与审批视图，无需 Tailwind/CSS 配置并支持 shadcn、MCP 与 Agent Skill 安装。 | 开发辅助 | 3056 |
| [agent-browser](docs/agent-browser.md#中文) | 面向 AI 智能体的浏览器控制 CLI 与 MCP 服务，将网页无障碍树转为带引用编号的文本快照，并执行导航、点击、输入、截图与 CDP 会话管理。 | 开发辅助 | 52076 |
| [Agentic Awesome Skills](docs/agentic-awesome-skills.md#中文) | 面向 AI 编码代理的可安装技能库，包含 3,913 余个 SKILL.md 技能及 AAS Core 本地目录发现、技能组合校验与安装预览。 | 开发辅助 | 54274 |
| [agentrc](docs/agentrc.md#中文) | 分析代码仓库，生成编程智能体可读取的工程指引。 | 开发辅助 | 1135 |
| [AI Infra Book](docs/ai-infra-book.md#中文) | AI 基础设施教材与计算工具，覆盖硬件、模型架构、推理和训练，并提供在线版、PDF/EPUB 及容量估算脚本。 | 开发辅助 | 7897 |
| [AI Website Cloner Template](docs/ai-website-cloner-template.md#中文) | 基于 Next.js 16 与 `/clone-website` 编码智能体技能的网站复刻模板，采集目标网页结构与交互状态并通过浏览器视觉对照重建前端代码。 | 开发辅助 | 39159 |
| [ai-dev-gallery](docs/ai-dev-gallery.md#中文) | 浏览并运行本地 AI 模型示例，导出独立 C# 项目。 | 开发辅助 | 1535 |
| [AI-Engineering-Coach](docs/ai-engineering-coach.md#中文) | 解析本机 AI 编程会话日志，在面板中查看使用模式与反馈。 | 开发辅助 | 4483 |
| [Amagine3D](docs/amagine3d.md#中文) | 基于 build123d 与 OCP 的 3D 硬件外壳智能体与 Web 工作台，从自然语言、参考图和关键尺寸生成可编辑 Python CAD 源码并导出 STEP/STL/3MF。 | 开发辅助 | 5901 |
| [amis](docs/amis.md#中文) | 用 JSON 描述表单、表格和页面，让前端应用渲染工具生成的界面配置。 | 开发辅助 | 18890 |
| [Animate UI](docs/animate-ui.md#中文) | 基于 Motion 的开源动画 UI 原语与组件库，支持 Radix UI、Base UI、React Aria 与 Vue，可通过 CLI 一键动画化 shadcn/ui 组件并提供智能体技能。 | 开发辅助 | 5678 |
| [anneal](docs/anneal.md#中文) | 核验 Rust 程序与形式化规格的一致性，生成证明范围报告。 | 开发辅助 | 4926 |
| [AnyPS5](docs/anyps5.md#中文) | 实验性主机可执行文件桌面兼容重链接工具，提供二进制重链接器、系统库替代实现、着色器转换及按游戏/接口统计的兼容性清单。 | 开发辅助 | 54377 |
| [App Store Compliance Playbook](docs/app-store-compliance.md#中文) | 面向 AI 编码工具的 iOS/Android 上架合规手册、静态扫描 guard 脚本与 `/app-store-audit` 技能钩子，在提交前审计并阻断高风险拒绝项。 | 开发辅助 | 1965 |
| [ApplicationInspector](docs/applicationinspector.md#中文) | 扫描源码中的功能特征，生成代码行为与技术栈清单。 | 开发辅助 | 4402 |
| [Archify](docs/archify.md#中文) | 面向编码智能体的架构可视化技能与 Node.js CLI，将代码仓、方案或问题生成带提交源码引用的交互式单文件 HTML 架构图、时序图与变更对比页。 | 开发辅助 | 96538 |
| [assistant-ui](docs/assistant-ui.md#中文) | 面向 React 的 TypeScript AI 对话界面组件库与 CLI 脚手架，支持流式消息、附件、工具结果渲染与 Vercel AI SDK 接入。 | 开发辅助 | 13288 |
| [ast-grep](docs/ast-grep.md#中文) | 通过命令行用代码样式匹配抽象语法树，定位跨文件的同构代码，按重写模板生成修改或用 YAML 规则检查源码。 | 开发辅助 | 17272 |
| [Astro](docs/astro.md#中文) | 把 Astro 模板和 Markdown 内容构建成网站，按文件路径生成页面路由。 | 开发辅助 | 65063 |
| [Astryx](docs/astryx.md#中文) | 面向人与智能体的开源设计系统，CLI 写入 AGENTS.md/CLAUDE.md 指南帮助智能体按统一组件构建界面。 | 开发辅助 | 32787 |
| [async_simple](docs/async-simple.md#中文) | 将文件读取和统计写成协程，用同步等待接口取得异步字符计数结果。 | 开发辅助 | 2222 |
| [auto](docs/auto.md#中文) | 通过注解处理器生成 Java 代码，自动登记服务提供者。 | 开发辅助 | 10561 |
| [Awesome GameDev Agent Skills](docs/awesome-gamedev-agent-skills.md#中文) | 覆盖 Godot、Unity、Unreal、Bevy、Phaser、three.js 与 Roblox 等 12 款引擎的 82 项开源游戏开发 Agent Skills，内置自动路由技能与 Game Loop 试玩迭代工作流。 | 开发辅助 | 19318 |
| [AWS SDK for C++](docs/aws-sdk-cpp.md#中文) | 按服务选择编译 AWS C++ SDK，在原生程序接入 S3 接口。 | 开发辅助 | 2214 |
| [AWS SDK for Go v2](docs/aws-sdk-go-v2.md#中文) | 从 Go 配置创建 DynamoDB 客户端，调用接口枚举表名。 | 开发辅助 | 3703 |
| [AWS SDK for Java v2](docs/aws-sdk-java-v2.md#中文) | 通过 Maven 引入 AWS 服务组件，用 Java 构造请求并读取响应。 | 开发辅助 | 2637 |
| [AWS SDK for JavaScript v3](docs/aws-sdk-js-v3.md#中文) | 在 JavaScript 中按需加载服务模块，分页查询 DynamoDB 表。 | 开发辅助 | 3690 |
| [AWS SDK for PHP](docs/aws-sdk-php.md#中文) | 在 PHP 应用中配置 AWS 客户端，查询 S3 存储桶和对象。 | 开发辅助 | 6210 |
| [AWS SDK for Ruby](docs/aws-sdk-ruby.md#中文) | 在 Ruby 中按服务引入 AWS 模块，列出 S3 存储桶。 | 开发辅助 | 3652 |
| [AWS SDK for Rust](docs/aws-sdk-rust.md#中文) | 把 Smithy 生成的服务客户端集成到 Rust 项目，发送类型化 AWS 请求。 | 开发辅助 | 3363 |
| [aws-emulator](docs/aws-emulator.md#中文) | 启动本地 AWS API 模拟端点，为 SDK 集成测试隔离资源状态。 | 开发辅助 | 11180 |
| [aws-fpga](docs/aws-fpga.md#中文) | 按开发套件示例设计和仿真 FPGA 加速逻辑，准备云端硬件测试。 | 开发辅助 | 1704 |
| [aws-lambda-dotnet](docs/aws-lambda-dotnet.md#中文) | 将 .NET 函数打包为 Lambda 应用，处理云端事件。 | 开发辅助 | 1667 |
| [aws-lambda-go](docs/aws-lambda-go.md#中文) | 把 Go 函数注册为 Lambda 处理器，解析事件并返回响应。 | 开发辅助 | 3804 |
| [aws-lambda-runtime-interface-emulator](docs/aws-lambda-runtime-interface-emulator.md#中文) | 在本地容器模拟 Lambda 调用，把 HTTP 请求转换为 JSON 事件并检查响应。 | 开发辅助 | 1151 |
| [aws-lambda-rust-runtime](docs/aws-lambda-rust-runtime.md#中文) | 为 Rust 创建 Lambda 函数骨架，编译运行时与 HTTP 处理器。 | 开发辅助 | 3621 |
| [aws-lambda-web-adapter](docs/aws-lambda-web-adapter.md#中文) | 把 Lambda 调用转发为本地 HTTP 请求，复用现有 Web 应用。 | 开发辅助 | 2759 |
| [aws-toolkit-vscode](docs/aws-toolkit-vscode.md#中文) | 在 VS Code 调试 Lambda 函数，检查本地事件处理与日志。 | 开发辅助 | 2000 |
| [benchmark](docs/benchmark.md#中文) | 编写 C++ 微基准，比较不同实现的耗时。 | 开发辅助 | 10595 |
| [BLA (Blind LLM Agents)](docs/bla.md#中文) | 以 MCP 服务与 CLI 形式供 AI 编程智能体调用，加固软件发布产物以抵御 REA 等 AI 逆向工程 Agent。 | 开发辅助 | 6188 |
| [bloaty](docs/bloaty.md#中文) | 拆解二进制文件体积，按编译单元定位空间占用。 | 开发辅助 | 5593 |
| [Bombadil](docs/bombadil.md#中文) | 自动操作网页或终端界面，检查应用状态是否满足预设规则，并记录出错前后的操作。 | 开发辅助 | 4538 |
| [BotFramework-WebChat](docs/botframework-webchat.md#中文) | 把机器人会话嵌入网页，定制消息显示与输入控件。 | 开发辅助 | 1786 |
| [breakpad](docs/breakpad.md#中文) | 捕获程序崩溃转储，解析调用栈辅助定位故障。 | 开发辅助 | 2908 |
| [BuildXL](docs/buildxl.md#中文) | 分析工程构建依赖，调度任务并复用已缓存的构建产物。 | 开发辅助 | 1037 |
| [CADAM](docs/cadam.md#中文) | 基于 OpenSCAD WebAssembly 与 Three.js 的开源文本/参考图转参数化 CAD Web 应用，支持自动提取尺寸滑块并导出 STL/SCAD/DXF。 | 开发辅助 | 5565 |
| [Canvas UI](docs/canvas-ui.md#中文) | 为可操作的网页内容添加液体、玻璃等 WebGL 或 WebGPU 效果。 | 开发辅助 | 6206 |
| [capslock](docs/capslock.md#中文) | 分析 Go 依赖的调用能力，帮助审阅第三方代码的系统访问范围。 | 开发辅助 | 1203 |
| [cccl](docs/cccl.md#中文) | 用块级归约和设备容器并行求和，对照 Thrust 验证自定义 CUDA 内核。 | 开发辅助 | 2625 |
| [Chainlit](docs/chainlit.md#中文) | 用于构建对话式 AI 网页界面的 Python 框架与 CLI（chainlit run），支持消息回调、热重载与工具执行步骤可视化（上游仓库已归档）。 | 开发辅助 | 12503 |
| [chalice](docs/chalice.md#中文) | 用 Python 装饰器声明 HTTP 路由，生成可部署的无服务器应用。 | 开发辅助 | 11056 |
| [ChatUI](docs/chatui.md#中文) | 为对话应用维护消息列表和输入状态，用气泡组件展示用户和助手的回答。 | 开发辅助 | 4470 |
| [clasp](docs/clasp.md#中文) | 在本地编辑 Apps Script 项目，通过命令行同步云端脚本。 | 开发辅助 | 5957 |
| [Claude Code Best Practice](docs/shanraisshan-claude-code-best-practice.md#中文) | 汇集 Claude Code 最佳实践与可直接复用的子智能体、斜杠命令、技能、钩子及 MCP 工程工作流配置。 | 开发辅助 | 73675 |
| [Claude Code Game Studios](docs/claude-code-game-studios.md#中文) | 为 Claude Code 提供游戏开发模板和技能。可从玩法描述生成简要设计、浏览器原型，并逐步修改和扩展。 | 开发辅助 | 39708 |
| [Claude Code Router](docs/claude-code-router.md#中文) | Claude Code Router（CCR）为 Claude Code、Codex 等提供本地模型网关，可按规则转发 API 请求、切换备用模型并记录响应延迟与用量。 | 开发辅助 | 38758 |
| [Claude Code Templates](docs/claude-code-templates.md#中文) | 提供 Claude Code 组件目录和命令行安装工具，用于选择技能、子智能体、命令、Hooks、MCP 配置及插件。 | 开发辅助 | 33885 |
| [Claude Community Plugins](docs/claude-plugins-community.md#中文) | 只读同步的 Claude 社区插件市场目录，附带可复用的 GitHub Action CI 校验器，用于静态检查插件清单结构、固定提交哈希与外部来源漂移。 | 开发辅助 | 4903 |
| [Claude Plugins Official](docs/claude-plugins-official.md#中文) | Anthropic 官方维护的 Claude 插件市场目录仓库，按插件分发可安装的技能、斜杠命令、生命周期钩子与外部工具连接。 | 开发辅助 | 47430 |
| [Claude Red](docs/claude-red.md#中文) | 面向授权安全研究、REST/gRPC/WebSocket API 授权审计与 CTF 竞赛的 Claude Code 技能集合，按测试领域组织操作步骤与参考资料。 | 开发辅助 | 11091 |
| [Claude-BugHunter](docs/claude-bughunter.md#中文) | 含 83 个技能、`/hunt` 命令与 `cbh` CLI 的授权漏洞赏金与外部红队技能包（支持 Claude Code/Codex），覆盖漏洞检测、核验与脱敏报告。 | 开发辅助 | 10641 |
| [claude-tap](docs/claude-tap.md#中文) | 面向 AI 编程智能体的本地代理与 Trace 查看器，记录并展示真实 API 流量、上下文、Token 用量与请求 Diff，用于调试智能体行为。 | 开发辅助 | 3365 |
| [CLI-Anything](docs/cli-anything.md#中文) | 分析软件源码或 API 为真实应用后端生成 Python CLI 控制层的框架（含 CLI-Hub），提供结构化命令、JSON 输出、REPL 与 SKILL.md 生成。 | 开发辅助 | 58741 |
| [closure-compiler](docs/closure-compiler.md#中文) | 检查并优化 JavaScript，输出体积更小的脚本。 | 开发辅助 | 7715 |
| [clrmd](docs/clrmd.md#中文) | 读取 .NET 运行时诊断数据，检查托管堆与线程状态。 | 开发辅助 | 1175 |
| [Code-Graph-RAG](docs/code-graph-rag.md#中文) | 基于 Tree-sitter 的多语言代码知识图谱 CLI（cgr）与 MCP 服务，支持增量建图、调用链查询、自然语言转 Cypher、AST 检索与代码修改。 | 开发辅助 | 5369 |
| [code-review-graph](docs/code-review-graph.md#中文) | 基于 Tree-sitter 的增量本地代码结构图 CLI、MCP 服务与 GitHub Action，提供依赖查询、变更爆炸半径影响分析、风险评分 PR 审查及多格式图导出。 | 开发辅助 | 32776 |
| [Codex CLI](docs/codex.md#中文) | OpenAI 在本机工程中运行的终端编码智能体 CLI（codex）及编辑器/桌面入口，支持代码阅读修改、工程命令执行以及 ChatGPT 登录或 API 认证。 | 开发辅助 | 135635 |
| [Codex with ChatGPT](docs/codex-with-chatgpt.md#中文) | 基于 Node.js 与 cloudflared 的只读 MCP 桥接服务，向 ChatGPT 网页端开放本地 Codex 工作区文件读取、代码搜索与执行记录。 | 开发辅助 | 7718 |
| [Context Mode](docs/context-mode.md#中文) | 面向编码智能体的本地插件，把工具输出留在本地 SQLite 索引中，只回传智能体需要的部分，从而减少上下文窗口占用。 | 开发辅助 | 35935 |
| [Context7](docs/context7.md#中文) | Context7 通过 MCP 或 ctx7 CLI 按库名、版本和开发问题查找 API 文档，把相关说明和代码示例交给编程智能体。 | 开发辅助 | 67138 |
| [CopilotKit](docs/copilotkit.md#中文) | 将 AG-UI 智能体接入 Web 应用的前端与运行时开发框架（npx copilotkit@latest），提供对话组件、智能体生成式界面、前后端状态同步与人工确认流程。 | 开发辅助 | 38763 |
| [copybara](docs/copybara.md#中文) | 在代码仓库间迁移源码，按规则变换路径与文件内容。 | 开发辅助 | 3996 |
| [Cordis](docs/cordis.md#中文) | 面向 TypeScript 应用的模块化插件架构与服务依赖注入框架，按上下文组合组件并管理生命周期，配套提供计时器、动态加载器与热重载模块。 | 开发辅助 | 9915 |
| [coyote](docs/coyote.md#中文) | 系统探索并发 C# 测试的调度顺序，生成故障报告。 | 开发辅助 | 1623 |
| [cppwinrt](docs/cppwinrt.md#中文) | 使用标准 C++ 访问 Windows 运行时，通过头文件调用平台 API。 | 开发辅助 | 1881 |
| [cpu_features](docs/cpu-features.md#中文) | 运行时读取处理器指令集特性，选择兼容的计算实现。 | 开发辅助 | 2621 |
| [Craft Anything](docs/craft-anything.md#中文) | 集桌面工作台、CLI（craft-anything-cli）与 MCP 服务于一体的应用研究与重建工具，支持界面或二进制分析并驱动编码智能体重建与视觉对比。 | 开发辅助 | 33239 |
| [crubit](docs/crubit.md#中文) | 在 C++ 与 Rust 之间双向生成绑定，复用现有函数接口。 | 开发辅助 | 1179 |
| [CsWin32](docs/cswin32.md#中文) | 根据指定 API 和 Win32 元数据，在编译期生成 C# 互操作声明。 | 开发辅助 | 2529 |
| [cuda-python](docs/cuda-python.md#中文) | 用 Python 调度 CUDA 流，将设备缓冲区分块复制到 NumPy 数组。 | 开发辅助 | 3451 |
| [cuda-quantum](docs/cuda-quantum.md#中文) | 用 Python 构建小型量子电路，模拟执行并汇总多次测量的位串频数。 | 开发辅助 | 1241 |
| [cuda-rust](docs/cuda-rust.md#中文) | 在 Rust 中管理 CUDA 上下文、流和缓冲区，通过所有权约束组织异步计算。 | 开发辅助 | 4505 |
| [cuda-tile](docs/cuda-tile.md#中文) | 用 MLIR 表示分块 GPU 运算，验证 CUDA Tile 方言和二进制格式的转换。 | 开发辅助 | 1073 |
| [Cursor Plugins](docs/cursor-plugins.md#中文) | Cursor 官方 `.cursor-plugin/plugin.json` 插件规范、脚手架与插件目录，面向编码智能体提供代码审查、CI 流程及外部 SaaS 集成插件。 | 开发辅助 | 17282 |
| [cutile-python](docs/cutile-python.md#中文) | 用 Python 定义分块 GPU 内核，在 CUDA 流上执行向量运算。 | 开发辅助 | 2188 |
| [debug-adapter-protocol](docs/debug-adapter-protocol.md#中文) | 在编辑器与调试器间交换标准消息，统一断点与执行控制。 | 开发辅助 | 1803 |
| [debugpy](docs/debugpy.md#中文) | 将 Python 进程接入调试适配器，检查断点处的变量与调用栈。 | 开发辅助 | 2496 |
| [DeepEval](docs/deepeval.md#中文) | 面向大语言模型应用的 Python 评测框架与 CLI，用自动化与模型评分指标测试 RAG 检索质量、完整智能体轨迹、工具调用与子智能体交接，并可接入 CI/CD。 | 开发辅助 | 19527 |
| [Departure Mono](docs/departure-mono.md#中文) | 用像素等宽字体制作复古终端界面、状态栏和代码示例。 | 开发辅助 | 3775 |
| [DevSkim](docs/devskim.md#中文) | 在编辑器或构建流程检查安全编码规则，标注需要复核的代码。 | 开发辅助 | 1021 |
| [DirectXMath](docs/directxmath.md#中文) | 调用 SIMD 向量与矩阵运算，为三维场景计算空间变换。 | 开发辅助 | 1832 |
| [DirectXShaderCompiler](docs/directxshadercompiler.md#中文) | 编译 HLSL 着色器，为 DirectX 或 Vulkan 生成二进制程序。 | 开发辅助 | 3730 |
| [dnd-kit](docs/dnd-kit.md#中文) | MIT 开源分层式 Web 拖拽与排序交互工具包，提供框架无关核心、DOM 层及 React/Vue/Svelte/Solid 适配包，内置多输入传感器、碰撞检测与 ARIA 无障碍支持。 | 开发辅助 | 18227 |
| [double-conversion](docs/double-conversion.md#中文) | 在十进制文本和二进制浮点数间转换，处理数值解析与格式化。 | 开发辅助 | 1199 |
| [E2B](docs/e2b.md#中文) | 通过 Python 与 JS/TS SDK（e2b）为 AI 智能体提供云端或自托管隔离沙箱运行时，支持终端命令执行、Code Interpreter 与 GUI 桌面操控。 | 开发辅助 | 14906 |
| [EarlGrey](docs/earlgrey.md#中文) | 自动操作 iOS 界面，验证控件状态与交互结果。 | 开发辅助 | 5708 |
| [ECC](docs/ecc.md#中文) | 面向 Claude Code、Codex 等编码智能体的工程套件，组合技能、角色、Hooks、上下文预算管理、会话记忆与 AgentShield 检查。 | 开发辅助 | 304243 |
| [ego-browser for ego lite](docs/ego-lite.md#中文) | 连接编码智能体与 ego lite 浏览器的开源技能与工具层，支持页面快照、点击填表、截图、独立任务 Space 及人工接管。 | 开发辅助 | 23215 |
| [Embla Carousel](docs/embla-carousel.md#中文) | 零依赖、无预设样式的前端轮播交互 TypeScript 组件库，提供高精度触控滑动引擎、React/Vue/Svelte/Solid 官方封装包及自动播放、淡入淡出、无障碍与 SSR 插件。 | 开发辅助 | 8727 |
| [Emil Kowalski’s Skills for Designers and Engineers](docs/emilkowalski-skills.md#中文) | Emil Kowalski 的 UI 设计技能让编程智能体审查组件和代码差异中的动效，判断是否通过、定位掉帧或中断跳变，并为全站动画编写修复计划。 | 开发辅助 | 69241 |
| [EngineWire (Unreal MCP)](docs/unreal-mcp.md#中文) | EngineWire 通过 MCP 服务器和 Unreal Editor 插件把自然语言请求转成关卡操作，支持查询 Actor、布置灯光、编辑蓝图与材质并截取视口画面。 | 开发辅助 | 1192 |
| [error-prone](docs/error-prone.md#中文) | 在 Java 编译阶段匹配易错代码模式，报告可定位的错误。 | 开发辅助 | 7299 |
| [ESP-IDF](docs/esp-idf.md#中文) | 乐鑫官方 ESP32 系列嵌入式开发框架与 idf.py CLI，基于 FreeRTOS 支持芯片目标配置、menuconfig 及固件与引导程序编译。 | 开发辅助 | 19871 |
| [Expo Skills](docs/expo-skills.md#中文) | 面向 AI 编程智能体的 Expo 技能包，覆盖路由、原生界面、模块开发、版本升级、模拟器调试及 EAS 构建与发布流程。 | 开发辅助 | 4177 |
| [fast](docs/fast.md#中文) | 定义可复用的 Web Components，在页面中渲染响应式控件。 | 开发辅助 | 9704 |
| [FastAPI-MCP](docs/fastapi-mcp.md#中文) | 通过 FastApiMCP(app) 将现有 FastAPI 路由直接暴露为 MCP 工具的 Python 库，自动复用请求响应模型、接口文档与认证依赖。 | 开发辅助 | 12029 |
| [fastjson2](docs/fastjson2.md#中文) | 在 Java 应用中把模型的 JSON 响应映射为类型化对象，再序列化为请求文本。 | 开发辅助 | 4441 |
| [FastMCP (Python)](docs/fastmcp.md#中文) | 用于构建 MCP 服务端、客户端与对话交互应用的 Python 框架，可从装饰器函数自动生成工具定义与参数校验，并提供认证与协议生命周期组件。 | 开发辅助 | 28617 |
| [FeatureManagement-Dotnet](docs/featuremanagement-dotnet.md#中文) | 在 .NET 应用中注册功能开关，按配置决定是否启用代码路径。 | 开发辅助 | 1187 |
| [feflow](docs/feflow.md#中文) | 从命令行查看前端开发环境，管理扩展工具和工程配置。 | 开发辅助 | 1388 |
| [Figma to Code](docs/figmatocode.md#中文) | 将 Figma 图层转换为可编辑的 HTML、React、Tailwind CSS、Flutter、SwiftUI 或 Jetpack Compose 代码。 | 开发辅助 | 5341 |
| [flatbuffers](docs/flatbuffers.md#中文) | 从模式定义生成读写代码，直接访问序列化缓冲区。 | 开发辅助 | 26718 |
| [Flexoki](docs/flexoki.md#中文) | 将纸张与油墨配色用于网页正文、代码高亮和编辑器主题。 | 开发辅助 | 3982 |
| [Floating UI](docs/floating-ui.md#中文) | Floating UI 是用于工具提示、弹出层和下拉菜单的 JavaScript 定位库。DOM 接口按锚点和浮层尺寸计算坐标，React 包还提供交互组件。 | 开发辅助 | 33173 |
| [flogger](docs/flogger.md#中文) | 用链式 API 写入 Java 日志，控制日志级别和记录频率。 | 开发辅助 | 1477 |
| [fluentui](docs/fluentui.md#中文) | 组合 Fluent UI 的 React 控件，生成样式一致的交互界面。 | 开发辅助 | 20497 |
| [fluentui-blazor](docs/fluentui-blazor.md#中文) | 为 Blazor 应用安装项目模板，用 Fluent 组件生成交互页面。 | 开发辅助 | 4875 |
| [fluentui-react-native](docs/fluentui-react-native.md#中文) | 在移动应用复用 Fluent 组件，构建一致的原生交互界面。 | 开发辅助 | 1456 |
| [FluidFramework](docs/fluidframework.md#中文) | 在协作应用中同步共享数据，让多个客户端实时看到修改。 | 开发辅助 | 4958 |
| [Flutter](docs/flutter.md#中文) | 基于 Dart 的跨平台 UI 开发 SDK，提供组件布局、渲染引擎、调试与测试工具，支持构建 Android、iOS、Web 与桌面端应用。 | 开发辅助 | 181237 |
| [foundry-dev-tools](docs/foundry-dev-tools.md#中文) | 通过侧栏设计和配置托管智能体，测试并部署到 Microsoft Foundry。 | 开发辅助 | 2061 |
| [FreeCAD](docs/freecad.md#中文) | 通用开源参数化三维 CAD 建模工具，提供桌面端与 Python 脚本接口（Part API），支持草图约束建模、机械零件与外壳设计及二维工程图生成。 | 开发辅助 | 37122 |
| [fuzztest](docs/fuzztest.md#中文) | 为自有 C++ 函数编写性质测试，检查多组输入下的不变量。 | 开发辅助 | 1092 |
| [garak](docs/garak.md#中文) | NVIDIA 开源的 LLM 漏洞扫描与红队评估 CLI，内置 190 余个探针与插件化检测器，覆盖提示注入、越狱与幻觉测试并输出 JSONL 报告。 | 开发辅助 | 12595 |
| [Garden Skills](docs/garden-skills.md#中文) | 面向 AI 编程智能体的可复用技能、脚本与模板集，覆盖网页与文章排版、演示文稿、代码短片、图像生成及带出处的 kb-retriever 本地知识检索。 | 开发辅助 | 15316 |
| [gdrcopy](docs/gdrcopy.md#中文) | 从 CPU 访问映射后的 GPU 缓冲区，测量不同块大小下的双向拷贝性能。 | 开发辅助 | 1455 |
| [Gemini API Skills](docs/google-gemini-skills.md#中文) | 面向编程智能体的 Gemini API 技能库（含 gemini-api CLI 指引），辅助编写最新 SDK、向量 RAG 与实时音视频交互代码。 | 开发辅助 | 6634 |
| [Gemini DemoLab](docs/gemini-demolab.md#中文) | Gemini 团队开源的编码智能体技能库，包含多子代理深度研究、前端界面设计以及带 Playwright 对比度校验的 4K 2.5D 视差网站构建流程。 | 开发辅助 | 7458 |
| [Genex Desktop](docs/genex-desktop.md#中文) | Genex 是游戏开发桌面应用，智能体可根据玩法描述在 Unreal Engine、Unity、Godot、Roblox Studio 或 Three.js 中构建并试玩原型，输出可运行的游戏和网页或桌面发行包。 | 开发辅助 | 1030 |
| [Ghidra](docs/ghidra.md#中文) | 跨平台编译二进制逆向工程框架（ghidraRun），支持多指令集反汇编、反编译、图形交互与自动化无头分析，并提供 Java 与 Python 脚本扩展。 | 开发辅助 | 100277 |
| [gin-config](docs/gin-config.md#中文) | 将实验参数从 Python 实现中分离，用配置文件复用模型设置。 | 开发辅助 | 2161 |
| [GitHub MCP Server](docs/github-mcp-server.md#中文) | GitHub 官方远程 HTTP 与本地 Docker MCP 服务，按工具集向智能体开放仓库代码检索、提交分析、Issue/PR 管理与 CI 检查。 | 开发辅助 | 34544 |
| [go-cloud](docs/go-cloud.md#中文) | 通过统一 Go 接口访问云服务，减少切换存储后端时的代码改动。 | 开发辅助 | 9943 |
| [go-cmp](docs/go-cmp.md#中文) | 比较 Go 结构体和嵌套值，输出便于测试定位的差异。 | 开发辅助 | 4681 |
| [go-github](docs/go-github.md#中文) | 在 Go 应用中调用 GitHub 接口，读取仓库和协作数据。 | 开发辅助 | 11363 |
| [go-querystring](docs/go-querystring.md#中文) | 将 Go 结构体字段编码成 URL 查询参数，构建 HTTP 请求。 | 开发辅助 | 2146 |
| [go-winio](docs/go-winio.md#中文) | 在 Go 服务中访问命名管道和文件句柄，实现 Windows 进程通信。 | 开发辅助 | 1094 |
| [Godogen](docs/godogen.md#中文) | 面向编码智能体的独立游戏生成工作流与素材脚本，支持构建并运行验证 Godot 4、Bevy、Babylon.js 与 Three.js 游戏工程。 | 开发辅助 | 7354 |
| [Godot Engine](docs/godot.md#中文) | MIT 开源跨平台 2D 与 3D 游戏及交互图形引擎，提供统一场景编辑器、着色器与物理渲染管线、模块化 C++ 源码以及面向 Linux、macOS、Windows、Android、iOS 与 Web 的多平台构建导出能力。 | 开发辅助 | 123187 |
| [Google Fonts](docs/google-fonts.md#中文) | 按字体家族、字重和样式查找 TTF 文件，为网页选配并自行托管字体。 | 开发辅助 | 20999 |
| [google-java-format](docs/google-java-format.md#中文) | 按 Google Java 风格重排源代码，统一项目格式。 | 开发辅助 | 6250 |
| [googletest](docs/googletest.md#中文) | 编写 C++ 测试断言，通过 CMake 构建并批量执行测试。 | 开发辅助 | 39954 |
| [gopkg](docs/gopkg.md#中文) | 为 Go 工具缓存重复查询的结果，定期刷新数据并淘汰长期未用的键。 | 开发辅助 | 2053 |
| [GPUI Kit](docs/gpui-kit.md#中文) | 跨平台 Rust GPUI 桌面界面组件库（含可选 JavaScript 宿主），提供表格、编辑器、导航布局、RTL 与无障碍访问组件。 | 开发辅助 | 20833 |
| [Gradio](docs/gradio.md#中文) | 基于 Python 的交互式模型演示与应用界面库，通过 Interface、Blocks 与 ChatInterface 快速封装模型、API 与对话网页。 | 开发辅助 | 44073 |
| [Graphify](docs/graphify.md#中文) | 集成 graphify CLI、技能与 MCP 接口的知识图谱工具，对源码 AST、文档与多媒体建图，支持路径追踪、节点解释与交互式 HTML 报告。 | 开发辅助 | 148039 |
| [griffel](docs/griffel.md#中文) | 编写组件内样式，在构建期将 JavaScript 样式编译为 CSS。 | 开发辅助 | 1287 |
| [GSL](docs/gsl.md#中文) | 用带长度的视图表示连续内存，减少 C++ 接口中的裸指针与长度配对。 | 开发辅助 | 6759 |
| [gson](docs/gson.md#中文) | 在 Java 对象和 JSON 文本之间转换，处理嵌套数据结构。 | 开发辅助 | 24243 |
| [gstack](docs/gstack.md#中文) | gstack 为 Claude Code 和 Codex CLI 提供开发技能，可从需求生成设计文档、审查分支差异并准备附带测试记录的拉取请求。 | 开发辅助 | 146436 |
| [guava](docs/guava.md#中文) | 复用 Java 集合和缓存抽象，简化应用中的数据组织。 | 开发辅助 | 51941 |
| [guice](docs/guice.md#中文) | 定义 Java 依赖注入关系，由容器构建对象图。 | 开发辅助 | 12746 |
| [Guidance](docs/guidance.md#中文) | 受约束大模型编程 Python 库，融合条件循环控制流与正则或上下文无关文法约束，支持 Transformers、llama.cpp 与 OpenAI。 | 开发辅助 | 21825 |
| [Hallmark](docs/hallmark.md#中文) | 面向编码智能体的前端视觉设计技能，提供多套风格主题、新建与改版审查流程，以及基于 Node.js 与 Chrome 的静态检查和页面截图脚本。 | 开发辅助 | 55872 |
| [Henge](docs/henge.md#中文) | 面向 iOS 17+（A14/M1+）的实验性 JIT 模拟器应用，支持在 iPhone 上下载安装并运行 macOS，提供图形显示、键鼠触控与文件交换。 | 开发辅助 | 2357 |
| [highway](docs/highway.md#中文) | 编写可移植 SIMD 代码，在运行时选择适合当前处理器的实现。 | 开发辅助 | 6070 |
| [How](docs/how.md#中文) | 在 Cursor 中沿调用链解释陌生代码，列出关键文件、数据流和容易误解的实现细节。 | 开发辅助 | 1498 |
| [ICM Architect](docs/icm-architect.md#中文) | 遵循 Agent Skills 标准的文件夹架构设计技能（附 Python 校验脚本），将任务或既有目录构建/重构为自描述的 Markdown ICM 工作区。 | 开发辅助 | 10146 |
| [Impeccable](docs/impeccable.md#中文) | 面向编码智能体的前端设计技能与 CLI 引擎，提供 init、polish、critique 与 audit 命令优化网页视觉细节与设计一致性。 | 开发辅助 | 111148 |
| [Instructor](docs/instructor.md#中文) | 基于 Pydantic 的大模型结构化数据抽取 Python 库（含 CLI 与批处理），支持多模型客户端接入、嵌套对象流式解析及校验失败自动重试。 | 开发辅助 | 14118 |
| [intelligent-terminal](docs/intelligent-terminal.md#中文) | 在终端展示智能体实时状态，跟踪多个命令行任务进度。 | 开发辅助 | 2403 |
| [ios-webkit-debug-proxy](docs/ios-webkit-debug-proxy.md#中文) | 把 iOS WebKit 调试会话转接到开发工具，检查网页状态。 | 开发辅助 | 6223 |
| [islandcn](docs/islandcn.md#中文) | React 灵动岛组件，把上传进度、计时和播放状态集中显示在一个可展开的面板中。 | 开发辅助 | 760 |
| [j2cl](docs/j2cl.md#中文) | 将 Java 源码转换为 JavaScript，复用浏览器和服务端逻辑。 | 开发辅助 | 1388 |
| [j2objc](docs/j2objc.md#中文) | 将 Java 源码翻译成 Objective-C，在 iOS 工程复用业务逻辑。 | 开发辅助 | 6035 |
| [JADX](docs/jadx.md#中文) | 跨平台 Android APK、DEX 与 Java 字节码反编译器，提供 CLI 与桌面界面，支持资源解码、代码搜索跳转、反混淆、smali 调试及插件扩展。 | 开发辅助 | 51846 |
| [jimfs](docs/jimfs.md#中文) | 在内存中模拟文件系统，隔离 Java 文件操作测试。 | 开发辅助 | 2567 |
| [jsii](docs/jsii.md#中文) | 为 JavaScript 类生成多语言绑定，在 Python、Java 或 .NET 中调用。 | 开发辅助 | 2869 |
| [json_serializable.dart](docs/json-serializable-dart.md#中文) | 从 Dart 类型生成 JSON 序列化和反序列化辅助代码。 | 开发辅助 | 1622 |
| [JSXGraph](docs/jsxgraph.md#中文) | 零外部依赖的跨浏览器交互式几何、函数绘图与数学数据可视化 JavaScript/TypeScript 库（MIT/LGPL-3.0 双许可），支持 SVG/Canvas 渲染与多点触控交互画板。 | 开发辅助 | 1540 |
| [just](docs/just.md#中文) | 在 JavaScript 工程定义构建任务，复用 TypeScript、Webpack 与 Jest 流程。 | 开发辅助 | 2020 |
| [kati](docs/kati.md#中文) | 解析 Makefile 规则，将构建描述转换为 Ninja 文件。 | 开发辅助 | 1030 |
| [KiCad](docs/kicad.md#中文) | 通用跨平台开源 EDA 套件与 kicad-cli 命令行工具，支持原理图绘制、PCB 布局、DRC JSON 规则检查与 Gerber 制造文件导出。 | 开发辅助 | 3380 |
| [kiota](docs/kiota.md#中文) | 根据 OpenAPI 描述选择接口，生成强类型 HTTP 客户端代码。 | 开发辅助 | 3865 |
| [Konva.js](docs/konva.md#中文) | 面向在线设计编辑器、交互白板与流程图的 HTML5 2D Canvas JS/TS 场景图框架，提供图形事件、拖拽变换、动画导出、React/Vue/Svelte/Angular 生态绑定及 Node Skia/Canvas 后端。 | 开发辅助 | 15598 |
| [ksp](docs/ksp.md#中文) | 在编译阶段读取 Kotlin 符号，通过处理器生成源文件。 | 开发辅助 | 3485 |
| [language-server-protocol](docs/language-server-protocol.md#中文) | 统一编辑器与语言服务之间的请求，按源码位置取得悬浮信息。 | 开发辅助 | 13122 |
| [LASRecomp](docs/lasrecomp.md#中文) | 静态重编译工具与跨平台运行层，将自备《塞尔达传说：织梦岛》Switch 版重编译为 Windows、Linux、Apple Silicon 与移动端原生应用。 | 开发辅助 | 2451 |
| [Lenis](docs/lenis.md#中文) | 为网页添加平滑滚动，让视差动画和 WebGL 场景随滚动位置同步变化。 | 开发辅助 | 18110 |
| [Letta Code](docs/letta-code.md#中文) | 带跨会话持久记忆的终端编程智能体（letta CLI，支持本地或云端后端），使用 Git 跟踪上下文记忆，并支持多层级技能加载、子智能体调用与定时任务。 | 开发辅助 | 3862 |
| [libphonenumber](docs/libphonenumber.md#中文) | 按地区规则解析和验证电话号码，转换成统一显示格式。 | 开发辅助 | 18442 |
| [LibrePCB](docs/librepcb.md#中文) | 跨平台开源电子设计自动化（EDA）套件，支持 Windows、Linux 与 macOS 上的原理图绘制、元件库管理与版本化 PCB 电路板设计。 | 开发辅助 | 3114 |
| [Lighthouse](docs/lighthouse.md#中文) | 在 Chrome 中审计网页性能、无障碍、最佳实践和搜索引擎优化，导出 HTML 或 JSON 报告。 | 开发辅助 | 31472 |
| [Lightpanda Browser](docs/lightpanda.md#中文) | 面向智能体的轻量无头浏览器，支持执行网页 JS 并通过 CDP、WebDriver BiDi、CLI 与 MCP 提取 HTML 或 Markdown。 | 开发辅助 | 42129 |
| [Liquid Glass React](docs/liquid-glass-react.md#中文) | MIT 开源 React 液态玻璃视觉组件（liquid-glass-react），提供多模式边缘折射、磨砂模糊、色差强度与鼠标弹性跟随容器配置。 | 开发辅助 | 7204 |
| [LiveKit Agents](docs/agents.md#中文) | LiveKit 的 Python 实时音视频与电话智能体框架（livekit-agents），支持编排 STT、LLM、TTS 与实时模型，并提供工具调用与多智能体交接。 | 开发辅助 | 15259 |
| [llrt](docs/llrt.md#中文) | 使用轻量 JavaScript 运行时执行无服务器函数，减少启动开销。 | 开发辅助 | 8882 |
| [LM Evaluation Harness](docs/lm-evaluation-harness.md#中文) | 面向本地（Hugging Face、vLLM）与 API 语言模型的 Python 基准评测框架与 CLI，支持统一任务配置、插件化指标与可复现评分。 | 开发辅助 | 14492 |
| [Lucide](docs/lucide.md#中文) | 收录 2,000+ 矢量 SVG 图标与分类元数据的开源图标工具库，提供原生 JS、React（lucide-react）、Vue、Svelte、Solid、React Native 与 Angular 按需导入组件包。 | 开发辅助 | 26858 |
| [MAC (Multi-Agent CAD)](docs/multi-agent-cad.md#中文) | MAC 用多智能体把自然语言尺寸和运动要求转成可编辑的 build123d 零件与装配体，提供命令行和单件网页预览，可导出 STEP、STL、GLB 及装配体 URDF。 | 开发辅助 | 1146 |
| [MacNativeGames](docs/macnativegames.md#中文) | 提供构建脚本、补丁与宿主/Metal 图形转换层的技术探索工具链，用于研究将自备 ARM64 游戏移植至 Apple Silicon 与 iOS。 | 开发辅助 | 7913 |
| [Magic UI](docs/magicui.md#中文) | MIT 开源前端动效 UI 组件库，提供可复制的动画组件与视觉特效注册表（registry.json），内置 MCP Server、skills/magic-ui 选型技能与 llms.txt。 | 开发辅助 | 24853 |
| [Manifold](docs/manifold.md#中文) | 保证拓扑水密性的三维流形三角网格与布尔 CSG 实体几何内核，提供 C++/C、Python（manifold3d）与 JS/TS/WASM（manifold-3d）接口。 | 开发辅助 | 2591 |
| [Maple Mono](docs/maple-font.md#中文) | 为代码编辑器、终端和网页定制等宽字体，控制连字、字形与中英文对齐。 | 开发辅助 | 30538 |
| [Matter.js](docs/matter-js.md#中文) | 面向 Web 与 HTML5 Canvas 的 MIT 开源 JavaScript 2D 刚体物理引擎，支持凹凸多边形、复合刚体、约束、碰撞过滤、射线检测与软体模拟。 | 开发辅助 | 18900 |
| [MatX](docs/matx.md#中文) | 用 C++ 张量表达式组合数值计算，在不同执行后端测试批量傅里叶变换性能。 | 开发辅助 | 1457 |
| [MCP Reference Servers](docs/servers.md#中文) | MCP 官方 TypeScript/Python 参考服务器集合，涵盖 Filesystem、Git、Fetch、Memory 等 stdio 与 HTTP 工具接入示例。 | 开发辅助 | 92065 |
| [mcpo](docs/mcpo.md#中文) | 将 stdio、SSE 与 Streamable HTTP MCP 服务代理为标准 OpenAPI HTTP 接口的 Python CLI 与容器工具。 | 开发辅助 | 4429 |
| [MengTo Skills](docs/mengto-skills.md#中文) | 面向 Codex、Claude Code 与 Cursor 的 Markdown 技能库，覆盖 3D 场景、Web 交互、游戏与程序化视频。 | 开发辅助 | 13236 |
| [meshoptimizer](docs/meshoptimizer.md#中文) | 三维三角网格 GPU 渲染优化与压缩库（C/C++、JS）及 gltfpack 命令行工具，支持网格简化、LOD、顶点缓存优化、量化与 glTF 自动压缩。 | 开发辅助 | 9768 |
| [microsoft-ui-xaml](docs/microsoft-ui-xaml.md#中文) | 为 Windows 客户端选择现代控件，用 XAML 定义交互布局。 | 开发辅助 | 8751 |
| [Microsoft.IO.RecyclableMemoryStream](docs/microsoft-io-recyclablememorystream.md#中文) | 通过缓冲池复用 .NET 内存流，减少重复读写中的内存分配。 | 开发辅助 | 2154 |
| [mimalloc](docs/mimalloc.md#中文) | 在原生程序中替换内存分配器，控制堆内存分配与释放。 | 开发辅助 | 13675 |
| [MiniMax Skills](docs/minimax-skills.md#中文) | 面向编程智能体的前端、全栈与移动开发技能集，配套演示文稿/Word/PDF/表格工作流及 MiniMax API 多模态音视频图像生成脚本。 | 开发辅助 | 13846 |
| [ml_collections](docs/ml-collections.md#中文) | 以结构化字典管理机器学习实验参数，冻结配置便于复现。 | 开发辅助 | 1036 |
| [MLX](docs/mlx.md#中文) | 针对 Apple Silicon 统一内存优化（亦支持 Linux CUDA/CPU）的 Python/C++ 机器学习数组与自动微分框架。 | 开发辅助 | 29192 |
| [Modern Web Guidance (Source)](docs/modern-web-guidance-src.md#中文) | 将 262 项现代 Web 平台特性与浏览器兼容指南以 Skill 和 npx CLI（支持检索与遗留写法扫描）注入 AI 编码智能体。 | 开发辅助 | 9681 |
| [Moli](docs/moli.md#中文) | Rust 编写的独立无头浏览器 CLI、CDP/WebDriver 服务与技能包，支持 JS 网页执行、Markdown/语义树提取及按需截图与 PDF。 | 开发辅助 | 23783 |
| [Mona Sans](docs/mona-sans.md#中文) | 用一套可变字体为网页标题和正文分别调整字重、宽度和光学尺寸。 | 开发辅助 | 4263 |
| [monaco-editor](docs/monaco-editor.md#中文) | 在网页中嵌入代码编辑器，提供语法高亮和语言补全。 | 开发辅助 | 47103 |
| [Morphicons](docs/morphicons.md#中文) | 用弹簧动画在两个 SVG 图标之间过渡，也可手动控制变形进度。 | 开发辅助 | 3351 |
| [msquic](docs/msquic.md#中文) | 在客户端和服务端建立 QUIC 连接，通过独立数据流传输消息。 | 开发辅助 | 4823 |
| [mxc](docs/mxc.md#中文) | 为模型生成的程序配置隔离策略，在指定容器后端执行任务。 | 开发辅助 | 3321 |
| [nanolize](docs/nanolize.md#中文) | 面向 AI 编码智能体的精简代码技能包（nano-coding / nano-code2video）与 CLI/MCP 仓库重写工具链，支持行为与视频渲染验收。 | 开发辅助 | 1953 |
| [nearby](docs/nearby.md#中文) | 发现附近设备并建立点对点连接，在应用之间传输数据。 | 开发辅助 | 1007 |
| [Nextpad++ for macOS](docs/nextpad-plus-plus-macos.md#中文) | 基于 Notepad++ 代码库移植的原生 macOS 文本与代码编辑器，支持多标签分屏、语法高亮、跨文件正则查找替换、宏录制与插件管理。 | 开发辅助 | 1445 |
| [NumberFlow](docs/number-flow.md#中文) | 面向 React、Vue、Svelte 与原生 TS/JS 的 MIT 开源数字滚动过渡动画组件，适合仪表盘指标、实时计数与定价看板开发。 | 开发辅助 | 8224 |
| [nxnative](docs/nxnative.md#中文) | 面向静态重编译研究的转换工具链，通过 Horizon 系统调用与着色器图形兼容层将用户自备的 Switch 游戏程序转为原生 Apple Silicon 应用。 | 开发辅助 | 15844 |
| [Obscura](docs/obscura.md#中文) | 内置 V8 引擎的 Rust 无头浏览器，提供 CLI、MCP 与 CDP 服务接口，支持动态网页提取、表单交互与可选截图及 PDF 渲染。 | 开发辅助 | 36016 |
| [opcode](docs/opcode.md#中文) | 在桌面应用中管理 Claude Code 会话，恢复项目上下文，按系统提示和权限配置后台智能体，查看运行日志并导出按项目、模型和日期统计的用量。 | 开发辅助 | 22496 |
| [Open Code Review](docs/open-code-review.md#中文) | 阿里巴巴开源的跨平台智能体代码审查 CLI，可结合仓库上下文检索对 Git 提交差异或整仓代码做深度审计，支持会话恢复与行级结构化报告。 | 开发辅助 | 52711 |
| [OpenAI Codex Plugins](docs/openai-plugins.md#中文) | OpenAI Codex 插件示例合集，打包可复用技能、MCP 配置、命令与钩子，辅助编码智能体完成设计转代码、规划调研与跨端应用构建。 | 开发辅助 | 9299 |
| [OpenAPI.NET](docs/openapi-net.md#中文) | 读写 OpenAPI 文档，解析外部引用并检查接口定义。 | 开发辅助 | 1613 |
| [OpenCompass](docs/opencompass.md#中文) | Python 大模型基准评测框架与 CLI，通过统一流程管理评测数据集、本地或 API 并行推理、自定义评分器以及多模型能力对比汇总。 | 开发辅助 | 7599 |
| [OpenGame](docs/opengame.md#中文) | 集成 Web 工作台、Agent Skill 与 12 项 MCP 工具的开源游戏开发平台，提供 25 款可 Remix 的 2D/3D 模板与无头自动试玩。 | 开发辅助 | 5413 |
| [OpenHack](docs/openhack.md#中文) | 本地 AI 安全扫描 CLI 与 Web 面板，支持多代理源码漏洞审计及 Docker 沙箱内的已授权 Web 应用渗透测试与 PoC 证据复核。 | 开发辅助 | 5116 |
| [OpenIDEA](docs/openidea.md#中文) | 基于 Rust 内核复刻 IDEA 习惯的原生 IDE，内置 60+ 语言调试、ACP Agent 隔离 worktree 面板与 MCP 符号重构服务。 | 开发辅助 | 12306 |
| [OpenSmash-Ultimate](docs/opensmash-ultimate.md#中文) | 合并 WindowSmash 与 ssbu-recomp 的静态重编译转换器、原生运行时与图形启动器，支持在桌面端转换并运行用户自备的特定 Switch 游戏。 | 开发辅助 | 188 |
| [OpenUI](docs/openui.md#中文) | 跨框架生成式 UI 开发套件、CLI 与编码智能体技能，通过紧凑的 OpenUI Lang 让模型流式渲染前端组件与聊天平台交互卡片。 | 开发辅助 | 21675 |
| [Orca](docs/orca.md#中文) | 跨平台桌面编程智能体工作台及移动端伴侣应用，集成并行 Git worktree、分屏终端、行级差异批注回传、网页元素定位与 SSH 远程环境。 | 开发辅助 | 125338 |
| [osv-scanner](docs/osv-scanner.md#中文) | 核对项目依赖与已公开的安全公告，列出需要升级的组件。 | 开发辅助 | 11911 |
| [Outlines](docs/outlines.md#中文) | 面向本地与 API 大模型的 Python 结构化约束生成库，基于类型声明、Pydantic 模型与函数签名强制输出合法的 JSON 与工具调用结构。 | 开发辅助 | 16013 |
| [Oxc](docs/oxc.md#中文) | 用 Oxlint 在命令行检查 JS/TS 源码并输出诊断，用 Oxfmt 格式化文件。Rust 工具库还提供语法解析、JSX 转换、模块解析与代码压缩。 | 开发辅助 | 24088 |
| [Pattern Craft](docs/pattern-craft.md#中文) | 预览背景图案与渐变，复制适用于 React 和 Tailwind CSS 的代码片段。 | 开发辅助 | 3140 |
| [Penpot](docs/penpot.md#中文) | 在浏览器中协作设计响应式界面和交互原型，复用组件、变体与设计令牌。 | 开发辅助 | 63972 |
| [perfetto](docs/perfetto.md#中文) | 采集系统跟踪，用查询分析调度、耗时与性能瓶颈。 | 开发辅助 | 7023 |
| [perfview](docs/perfview.md#中文) | 采集并分析性能跟踪，定位 CPU 热点和内存分配来源。 | 开发辅助 | 4800 |
| [Perseus](docs/perseus.md#中文) | Khan Academy 采用 MIT 许可开源的 TypeScript/React 交互式练习题编辑器、渲染器与自动判分套件（`@khanacademy/perseus` Monorepo），支持结构化题型交互作答、内容校验与即时评分。 | 开发辅助 | 1609 |
| [PhotonLibOS](docs/photonlibos.md#中文) | 为高并发数据读取工具初始化协程和事件循环，调度异步网络与文件操作。 | 开发辅助 | 1262 |
| [pict](docs/pict.md#中文) | 从参数取值和约束生成组合测试表，减少重复用例。 | 开发辅助 | 1491 |
| [pinyin (hotoo/pinyin)](docs/hotoo-pinyin.md#中文) | MIT 开源的 JavaScript/TypeScript 汉字转拼音工具库与命令行套件（`pinyin` 与 `pinyin-cli`），支持分词消歧、声调格式化及本地离线 CLI/SDK 调用。 | 开发辅助 | 7837 |
| [pinyin-pro](docs/pinyin-pro.md#中文) | 用 JavaScript 或 TypeScript 给识字课文和生字卡注音。pinyin-pro 将汉字转成带声调的拼音字符串、音节数组或注音 HTML，还能按拼音查找对应汉字。 | 开发辅助 | 4789 |
| [Pipecat](docs/pipecat.md#中文) | 用于构建实时语音与多模态交互智能体的 Python 流水线框架与 CLI（pipecat init），可串联多家语音识别、大模型、语音合成及网页/电话传输通道。 | 开发辅助 | 17304 |
| [Plannotator](docs/plannotator.md#中文) | 面向 AI 编码智能体的本地浏览器审阅 CLI 与界面，支持批注计划、文档、HTML 产物与代码差异并将行级反馈送回会话。 | 开发辅助 | 12679 |
| [PlatformIO Core](docs/platformio-core.md#中文) | 跨平台嵌入式开发命令行工具（pio），通过 platformio.ini 统一管理工具链与依赖，支持多开发板固件编译、单元测试、静态分析与持续集成。 | 开发辅助 | 9747 |
| [Ponytail](docs/ponytail.md#中文) | 面向 Claude Code、Codex 等编码智能体的技能与插件集，促进已有实现复用、执行变更或全仓审查，并通过状态栏与本地面板记录成本和测试。 | 开发辅助 | 191880 |
| [Power-Fx](docs/power-fx.md#中文) | 用低代码公式描述业务计算，在宿主应用中求值。 | 开发辅助 | 3359 |
| [pprof](docs/pprof.md#中文) | 读取性能采样文件，按调用关系展示资源热点。 | 开发辅助 | 9347 |
| [PR-Agent](docs/pr-agent.md#中文) | 支持 CLI、GitHub Actions、Docker 与 Webhook 的大模型 PR 审查工具，提供变更摘要、代码审查与差异问答命令。 | 开发辅助 | 16305 |
| [ProcDump-Linux](docs/procdump-linux.md#中文) | 按 CPU 使用率等条件触发进程转储，为离线性能诊断采集样本。 | 开发辅助 | 3091 |
| [ProcMon-Linux](docs/procmon-linux.md#中文) | 按进程筛选 Linux 系统调用，记录事件供故障排查。 | 开发辅助 | 4790 |
| [Promptfoo](docs/promptfoo.md#中文) | 基于声明式配置与命令行的 LLM 评测工具，支持批量对比提示词与模型、红队漏洞扫描以及 CI/CD 回归检查。 | 开发辅助 | 27370 |
| [protobuf-gradle-plugin](docs/protobuf-gradle-plugin.md#中文) | 把协议编译接入 Gradle，在构建时从模式生成源码。 | 开发辅助 | 1834 |
| [Public APIs](docs/public-apis.md#中文) | 按领域分类整理的公开 HTTP API 与智能体 MCP 服务参考目录，标注认证方式、HTTPS 与 CORS 支持情况。 | 开发辅助 | 499152 |
| [puerts](docs/puerts.md#中文) | 在 Unity 内执行脚本，调用引擎对象并把结果写到控制台，便于验证生成的场景逻辑。 | 开发辅助 | 6287 |
| [pxt](docs/pxt.md#中文) | 搭建 MakeCode 编程环境，为指定硬件目标编译项目。 | 开发辅助 | 2318 |
| [pyright](docs/pyright.md#中文) | 静态检查 Python 源码，定位类型不匹配和不合法的调用。 | 开发辅助 | 15795 |
| [python-pinyin (pypinyin)](docs/python-pinyin.md#中文) | 支持词组多音字消歧、多拼音/注音/威妥玛风格、连读变调与自定义词库的 MIT 开源 Python 汉字转拼音库及 CLI 工具（`pypinyin`）。 | 开发辅助 | 5414 |
| [PyTorch](docs/pytorch.md#中文) | 提供 CPU/GPU 张量计算、自动微分、torch.nn 神经网络组件及 C++ 算子扩展接口的 Python 深度学习框架。 | 开发辅助 | 105706 |
| [qdk](docs/qdk.md#中文) | 在 Python 中调用 Q# 工具链，编译并模拟量子程序。 | 开发辅助 | 1065 |
| [QLExpress](docs/qlexpress.md#中文) | 用 Java 对流程中的表达式求值，把上下文变量和自定义函数转换为规则判断结果。 | 开发辅助 | 5663 |
| [quiver-dart](docs/quiver-dart.md#中文) | 扩展 Dart 集合和迭代器操作，简化序列处理。 | 开发辅助 | 1063 |
| [Ragas](docs/ragas.md#中文) | 面向 RAG 与大模型智能体流程的 Python 评测库，结合模型评分与传统指标，并支持合成面向任务的测试数据集。 | 开发辅助 | 16354 |
| [rapidjson](docs/rapidjson.md#中文) | 在 C++ 推理服务中解析 JSON 请求，通过 DOM 修改字段，再将结果写入字符串缓冲区。 | 开发辅助 | 15168 |
| [Rapier](docs/rapier.md#中文) | 基于 Rust 的高性能 2D/3D 刚体物理引擎（含双精度与 URDF/MJCF 机器人模型加载），提供 Rust、C/C++、Python、JS/TS 与 Bevy 绑定。 | 开发辅助 | 6636 |
| [Rattle](docs/rattle.md#中文) | 类 Rust 依赖类型语言与端到端形式化验证工具链，面向 LLM 生成代码，提供证明助手、x86 模型与 Agent Skills。 | 开发辅助 | 24366 |
| [re2](docs/re2.md#中文) | 通过正则表达式检查完整字符串或子串，提取匹配字段。 | 开发辅助 | 9883 |
| [re2j](docs/re2j.md#中文) | 在 Java 中以线性时间执行正则匹配，查找并提取文本片段。 | 开发辅助 | 1270 |
| [REA](docs/rea.md#中文) | 通过 MCP 与 CLI 连接多种逆向分析后端，支持检查原生二进制、JavaScript、Electron、.NET、Android APK 及网络抓包记录。 | 开发辅助 | 460761 |
| [React Bits](docs/react-bits.md#中文) | 包含 220+ 动效组件与 Shader/粒子背景的开源 React/Next.js UI 库，提供 JS/TS 与 CSS/Tailwind 四种源码变体及 jsrepo 注册表、MCP 指南与智能体技能支持。 | 开发辅助 | 55481 |
| [React Doctor](docs/react-doctor.md#中文) | 从 CLI 或智能体技能扫描 React 源码和变更，报告状态管理、副作用、性能与无障碍问题。可在 CI 中识别拉取请求引入的新问题。 | 开发辅助 | 15382 |
| [react-intl-universal](docs/react-intl-universal.md#中文) | 指导智能体提取默认文案、同步语言包，检查翻译变量和本地化界面布局。 | 开发辅助 | 1353 |
| [react-native-windows](docs/react-native-windows.md#中文) | 将 React Native 组件映射为 Windows 控件，构建桌面应用。 | 开发辅助 | 17397 |
| [recaptcha](docs/recaptcha.md#中文) | 在服务端校验 reCAPTCHA 响应，读取验证状态与错误信息。 | 开发辅助 | 3589 |
| [Reverse API Engineer](docs/reverse-api-engineer.md#中文) | 通过人工或 AI 浏览器捕获网站 HAR 流量并生成多语言类型化 API 客户端与只读 MCP 服务器的 CLI 工具及编码助手技能。 | 开发辅助 | 10262 |
| [rnx-kit](docs/rnx-kit.md#中文) | 核对 React Native 工程的依赖版本，按兼容规则统一清单。 | 开发辅助 | 1741 |
| [roosterjs](docs/roosterjs.md#中文) | 在网页中创建富文本编辑器，管理 HTML 内容与格式。 | 开发辅助 | 1312 |
| [ROS 2](docs/ros2.md#中文) | ROS 2 机器人中间件源码清单与分布式运行时，通过 DDS 话题、服务和动作接口连接 C++ 与 Python 的感知、规划和控制节点。 | 开发辅助 | 6559 |
| [RulesEngine](docs/rulesengine.md#中文) | 从配置加载业务规则，对输入对象执行表达式并返回判定结果。 | 开发辅助 | 4385 |
| [rushstack](docs/rushstack.md#中文) | 编排多包仓库的依赖和构建顺序，统一执行工程任务。 | 开发辅助 | 6517 |
| [rust-anything](docs/rust-anything.md#中文) | 提供 CLI、MCP 服务与智能体技能的渐进式 Rust 迁移工具，结合 FFI 桥接、原版录制回放比对与门禁验证行为一致性。 | 开发辅助 | 9104 |
| [S2Arm](docs/s2arm.md#中文) | 将用户自备的部分 Switch 游戏代码转换为苹果设备的 ARM64 程序，并提供图形化打包与游戏库管理。 | 开发辅助 | 3346 |
| [s2n-quic](docs/s2n-quic.md#中文) | 从 Rust 建立 QUIC 连接，通过双向流收发数据。 | 开发辅助 | 1387 |
| [s2n-tls](docs/s2n-tls.md#中文) | 在 C 应用中创建 TLS 连接，通过库接口协商加密通信。 | 开发辅助 | 4799 |
| [sandboxed-api](docs/sandboxed-api.md#中文) | 为原生库生成隔离接口，将调用放入独立沙箱。 | 开发辅助 | 1784 |
| [sbom-tool](docs/sbom-tool.md#中文) | 扫描构建产物和依赖，生成可机器读取的软件物料清单。 | 开发辅助 | 2107 |
| [schema-dts](docs/schema-dts.md#中文) | 用 Schema.org 类型约束 JSON-LD，检查网页结构化数据。 | 开发辅助 | 1280 |
| [Screenshot to Code](docs/screenshot-to-code.md#中文) | 基于 React 与 FastAPI 的网页界面生成应用，根据截图、设计稿或录屏生成 HTML、React、Vue 代码并支持浏览器实时预览迭代。 | 开发辅助 | 81243 |
| [scroll-craft](docs/scroll-craft.md#中文) | 用现有照片和视频制作随滚动播放的网页，并检查移动端和减少动态效果模式。 | 开发辅助 | 6828 |
| [scroll-world](docs/scroll-world.md#中文) | 面向 Claude Code 与 Codex 的沉浸式 3D 滚动穿越品牌落地页生成 Agent Skill，自动串联微缩场景生图、首尾帧锁定过渡视频链与无框架原生 JS 滚动引擎。 | 开发辅助 | 12066 |
| [SEAL](docs/seal.md#中文) | 用同态加密库的教学样例演示加密整数运算，对照计算结果。 | 开发辅助 | 4077 |
| [secrets-gradle-plugin](docs/secrets-gradle-plugin.md#中文) | 从本地配置读取 Android 工程参数，生成可被构建代码引用的字段。 | 开发辅助 | 1282 |
| [Security Audit Skill](docs/security-audit-skill.md#中文) | Cloudflare 开源的源码安全审计智能体技能与 Node.js 校验脚本，组织分阶段入口与边界审查，并验证覆盖台账与结构化发现。 | 开发辅助 | 73608 |
| [Semantica](docs/semantica.md#中文) | 把多来源数据构建为知识图谱与上下文图的 Python 库，提供实体关系提取、本体规则分析、图查询及数据来源与推理过程记录。 | 开发辅助 | 14627 |
| [Serena](docs/serena.md#中文) | 为编程智能体提供符号级检索、编辑、重构和调试工具。通过 MCP 接入助手，使用语言服务器或 JetBrains 后端。 | 开发辅助 | 31391 |
| [serverless-application-model](docs/serverless-application-model.md#中文) | 解析 SAM 无服务器资源定义，转换为 CloudFormation 资源。 | 开发辅助 | 9593 |
| [serverless-java-container](docs/serverless-java-container.md#中文) | 在 Lambda 中适配 Spring 等 Java 服务，把网关事件映射为 Web 请求。 | 开发辅助 | 1565 |
| [shadcn/ui](docs/shadcn-ui.md#中文) | shadcn/ui 的 CLI 根据项目配置和组件名，把按钮、卡片、对话框等可编辑源码加入前端项目，支持搜索组件注册表和预览文件差异。 | 开发辅助 | 132002 |
| [shaderc](docs/shaderc.md#中文) | 从命令行或库编译 GLSL 与 HLSL，生成 SPIR-V 字节码。 | 开发辅助 | 2219 |
| [Shannon](docs/shannon.md#中文) | 自主 AI 渗透测试代理，分析源代码并对运行中的 Web 应用与 API 执行真实利用，仅报告有可复现 PoC 的漏洞。 | 开发辅助 | 53527 |
| [shuttle](docs/shuttle.md#中文) | 随机调度 Rust 并发测试，重现线程交错引起的错误。 | 开发辅助 | 1169 |
| [sionna](docs/sionna.md#中文) | 用可组合信道模块模拟通信系统，为接收端学习任务生成加性高斯噪声样本。 | 开发辅助 | 1780 |
| [SkillEvaluator](docs/skill-evaluator.md#中文) | NVIDIA 推出的三层智能体技能评估 CLI 与 CI 框架，覆盖静态质量规则、安全扫描、语义重叠去重、宿主兼容性及沙箱实测效果。 | 开发辅助 | 3513 |
| [Skills For Real Engineers](docs/skills.md#中文) | 面向编程智能体的工程技能集合，覆盖需求访谈、领域架构建模、规格拆解、测试驱动开发、故障诊断与代码审查。 | 开发辅助 | 324716 |
| [SkillSpector](docs/skillspector.md#中文) | 提供 CLI、Docker 与可选 MCP 的智能体技能安全扫描工具，解析技能包与嵌套制品以检查可疑指令、代码风险及覆盖诊断。 | 开发辅助 | 26363 |
| [skywater-pdk](docs/skywater-pdk.md#中文) | 为开源芯片设计流程准备 SKY130 工艺数据，生成时序库。 | 开发辅助 | 3867 |
| [SmoothUI](docs/smoothui.md#中文) | 用命令行将带动效的输入框、浮层和交互组件加入 React 项目。 | 开发辅助 | 1208 |
| [snmalloc](docs/snmalloc.md#中文) | 为多线程程序接入消息传递分配器，管理跨线程内存回收。 | 开发辅助 | 1998 |
| [sonic](docs/sonic.md#中文) | 在 Go 工具中把模型返回的 JSON 解码到结构体，也能序列化请求和读取指定字段。 | 开发辅助 | 9689 |
| [Spec Kit](docs/spec-kit.md#中文) | 提供规格驱动开发的 CLI、技能和模板。把需求规格转换为计划、任务和代码，并支持检查与缺陷修复流程。 | 开发辅助 | 149841 |
| [Stack Diagram](docs/stack-diagram.md#中文) | 面向编码助手的架构图生成技能与 Python 工具，将技术栈描述转换为带服务图标和连线的明暗主题 SVG、HTML 与 PNG 架构图。 | 开发辅助 | 2537 |
| [starlark-go](docs/starlark-go.md#中文) | 在 Go 应用中嵌入配置解释器，执行 Starlark 表达式。 | 开发辅助 | 2819 |
| [stdexec](docs/stdexec.md#中文) | 用发送器组合多个异步任务，在调度器上并发执行并等待全部结果。 | 开发辅助 | 2524 |
| [Stitch Design Skills](docs/stitch-skills.md#中文) | 通过 Google Stitch 的 MCP 接口，为智能体提供界面设计、设计系统提取和前端实现技能。 | 开发辅助 | 9786 |
| [SuperClaude Framework](docs/superclaude-framework.md#中文) | 给 Claude Code 安装斜杠命令，把需求文档拆成实施计划，或按质量、性能和架构检查指定源码并生成报告。 | 开发辅助 | 24035 |
| [SuperDesign](docs/superdesign.md#中文) | 在 VS Code 或 Cursor 中用自然语言生成界面原型、线框图和可复用组件。 | 开发辅助 | 7764 |
| [Superpowers](docs/superpowers.md#中文) | 面向编码智能体的可组合技能套件，将需求澄清、实施计划、子智能体协作、系统化调试与代码审查串联成规范流程。 | 开发辅助 | 318748 |
| [swift-aws-lambda-runtime](docs/swift-aws-lambda-runtime.md#中文) | 在 Swift 中注册 Lambda 事件处理器，解析请求并编码响应。 | 开发辅助 | 1239 |
| [T3 Code](docs/t3code.md#中文) | 统一管理多个编码 Agent 的会话、变更差异和远程连接，可从桌面、网页或手机继续开发任务。 | 开发辅助 | 62317 |
| [Tailwind CSS](docs/tailwindcss.md#中文) | 扫描网页和组件源码中的工具类，生成布局、颜色和响应式样式所需的 CSS。 | 开发辅助 | 99376 |
| [TanStack Table](docs/tanstack-table.md#中文) | 用 React、Vue 等框架的 JS/TS 适配器把数据和列定义转换为可筛选、排序、分组和选择的行模型，供应用渲染自定义表格。 | 开发辅助 | 28924 |
| [Taste Skill](docs/taste-skill.md#中文) | 面向编码智能体的前端网页设计技能（design-taste-frontend）与 Node.js 真实浏览器校验脚本，涵盖配色版式、素材工具与交付检查。 | 开发辅助 | 116605 |
| [tcmalloc](docs/tcmalloc.md#中文) | 给原生服务接入线程缓存分配器，管理高并发内存分配。 | 开发辅助 | 5432 |
| [tdesign-miniprogram](docs/tdesign-miniprogram.md#中文) | 为微信小程序和 Uniapp 提供移动聊天界面，把模型输出呈现为对话消息。 | 开发辅助 | 1825 |
| [tdesign-vue-next](docs/tdesign-vue-next.md#中文) | 将 AI 对话组件注册到 Vue 应用，在网页里呈现模型回复和对话交互。 | 开发辅助 | 2228 |
| [testfx](docs/testfx.md#中文) | 在 .NET 工程编写单元测试，通过适配器发现和执行用例。 | 开发辅助 | 1067 |
| [Text to CAD](docs/text-to-cad.md#中文) | 基于 build123d 与 OpenCASCADE 的编码智能体 CAD 技能与工具链，把自然语言设计需求转为参数化脚本、STEP/STL、图纸及制造检查。 | 开发辅助 | 26417 |
| [tgrep](docs/tgrep.md#中文) | 为大型源码库构建三元组索引，按正则表达式返回匹配行。 | 开发辅助 | 3570 |
| [ThinkRail](docs/thinkrail.md#中文) | 在独立 Git 工作区并行运行 pi 编码任务，对照 SPEC.md 和代码差异审查智能体的改动。 | 开发辅助 | 8661 |
| [ThreeUI Community](docs/threeui.md#中文) | ThreeUI 免登录开源社区版交互式 React 组件库与可视化组件目录（@designcodeio/threeui），内置 50 个父级组件与 164 个可预览变体，支持子路径按需导入与本地 Vite 实时调试。 | 开发辅助 | 7959 |
| [TokenEconomizer](docs/token-economizer.md#中文) | 为编程智能体复用仓库经验、裁剪少用工具并识别失败循环，记录包含插件自身模型调用的会话成本。 | 开发辅助 | 7272 |
| [tquic](docs/tquic.md#中文) | 为网络工具配置 QUIC 连接，使用多路径传输和 HTTP/3 交换数据。 | 开发辅助 | 1458 |
| [tree](docs/tree.md#中文) | 展开和重组嵌套数据，在同构的模型输入上批量映射函数。 | 开发辅助 | 1030 |
| [truth](docs/truth.md#中文) | 为 Java 字符串编写链式断言，生成具体的失败信息。 | 开发辅助 | 2792 |
| [tsdoc](docs/tsdoc.md#中文) | 规范 TypeScript 文档注释，让解析工具区分参数说明和备注。 | 开发辅助 | 4981 |
| [tslib](docs/tslib.md#中文) | 复用 TypeScript 编译器运行时辅助函数，减少重复生成的代码。 | 开发辅助 | 1352 |
| [tsyringe](docs/tsyringe.md#中文) | 用装饰器声明依赖关系，通过容器构造 TypeScript 对象。 | 开发辅助 | 6016 |
| [TypeScript](docs/typescript.md#中文) | 检查 TypeScript 类型，将源码编译成 JavaScript。 | 开发辅助 | 112276 |
| [typespec](docs/typespec.md#中文) | 声明服务接口与数据模型，编译生成 OpenAPI 规范。 | 开发辅助 | 5993 |
| [uf2](docs/uf2.md#中文) | 识别 UF2 固件块结构，在工具链与引导程序之间交换固件。 | 开发辅助 | 1047 |
| [UI Layouts](docs/uilayouts.md#中文) | 为 React 页面添加动画数字、时间线、轮播和图片交互效果。 | 开发辅助 | 4020 |
| [UI UX Pro Max](docs/ui-ux-pro-max-skill.md#中文) | 面向 AI 编程助手的 UI/UX 设计技能，提供风格、配色、字体与行业规则检索及设计系统生成，指导助手完成界面设计与实现。 | 开发辅助 | 170348 |
| [Unity MCP](docs/unity-mcp.md#中文) | 连接 AI 编码助手与 Unity Editor 的 MCP 服务端与编辑器插件，提供 50 个工具入口操控 3D 场景与 GameObject、编辑并 Roslyn 校验 C# 脚本、管理资源及运行测试构建。 | 开发辅助 | 17194 |
| [Univer](docs/univer.md#中文) | 用于浏览器嵌入与 Node.js 无界面处理的 Apache-2.0 电子表格和文档 JS/TS SDK，提供公式计算、渲染与程序化编辑接口。 | 开发辅助 | 27511 |
| [Universal Modder](docs/universal-modder.md#中文) | 提供游戏模组制作的 Agent 技能、um 命令行工具和知识库，覆盖引擎识别、资源处理与游戏内验证。 | 开发辅助 | 9725 |
| [Unreal Engine Skills for Claude Code](docs/unreal-engine-skills.md#中文) | Epic Games 官方 Claude Code 插件与技能钩子，指导智能体通过 MCP 操作 Unreal Editor 的场景、蓝图、材质、动画与测试。 | 开发辅助 | 1980 |
| [unslop](docs/unslop.md#中文) | 面向 Codex、Claude Code 与 Antigravity 的界面审查技能（$unslop），分轮优化 React、Vue 与 HTML/CSS 排版配色与文案。 | 开发辅助 | 33644 |
| [vcpkg](docs/vcpkg.md#中文) | 解析 C++ 库依赖，将头文件与库接入 CMake 构建。 | 开发辅助 | 27697 |
| [Vercel Skills CLI](docs/vercel-skills.md#中文) | 通过 npx skills 搜索、安装、升级和创建 AI 编程智能体技能的命令行工具，支持项目/全局配置与哈希锁文件复现。 | 开发辅助 | 39716 |
| [Visual Studio Code](docs/vscode.md#中文) | 编辑和调试项目代码，借助内置扩展提供语言服务。 | 开发辅助 | 194864 |
| [volley](docs/volley.md#中文) | 在 Android 中排队执行 HTTP 请求，调度缓存与网络响应。 | 开发辅助 | 3410 |
| [Voxel Musou](docs/voxel-musou.md#中文) | 浏览器 Three.js 体素动作游戏示例，包含多角色、章节与试炼，适合研究轻量游戏逻辑、渲染和本地进度管理。 | 开发辅助 | 178 |
| [vphone-cli](docs/vphone-cli.md#中文) | 基于 Apple Virtualization 与 PCC 研究虚拟机的 Apple Silicon 虚拟 iPhone 工具，提供固件准备、快照克隆与自动化接口。 | 开发辅助 | 16695 |
| [vs-threading](docs/vs-threading.md#中文) | 协调异步任务与同步调用，检查线程切换中的常见问题。 | 开发辅助 | 1044 |
| [vscode-cmake-tools](docs/vscode-cmake-tools.md#中文) | 在 VS Code 中配置 CMake 项目，执行构建并检查诊断。 | 开发辅助 | 1694 |
| [vscode-cpptools](docs/vscode-cpptools.md#中文) | 在编辑器中补全和调试 C/C++，定位编译配置问题。 | 开发辅助 | 6202 |
| [vscode-eslint](docs/vscode-eslint.md#中文) | 将项目 ESLint 规则接入编辑器，标出代码问题并应用修复。 | 开发辅助 | 1974 |
| [vscode-extension-samples](docs/vscode-extension-samples.md#中文) | 复用 VS Code 扩展示例，注册并调试自定义编辑器命令。 | 开发辅助 | 10215 |
| [vscode-generator-code](docs/vscode-generator-code.md#中文) | 为 VS Code 扩展生成项目骨架，准备清单和调试配置。 | 开发辅助 | 1644 |
| [vscode-js-debug](docs/vscode-js-debug.md#中文) | 通过调试适配器运行 JavaScript，检查断点和运行上下文。 | 开发辅助 | 2002 |
| [vscode-jupyter](docs/vscode-jupyter.md#中文) | 在 VS Code 运行笔记本单元，查看内核返回的表格和图形。 | 开发辅助 | 1551 |
| [vscode-languageserver-node](docs/vscode-languageserver-node.md#中文) | 管理语言服务器中的文档状态，将编辑事件传给分析服务。 | 开发辅助 | 1805 |
| [vscode-mssql](docs/vscode-mssql.md#中文) | 在编辑器内连接 SQL Server，运行查询并查看表格结果。 | 开发辅助 | 1935 |
| [vscode-pull-request-github](docs/vscode-pull-request-github.md#中文) | 在编辑器中查看 GitHub 拉取请求，按差异审阅代码并提出评论。 | 开发辅助 | 2650 |
| [vscode-react-native](docs/vscode-react-native.md#中文) | 启动 React Native 调试会话，检查移动应用的运行状态。 | 开发辅助 | 2738 |
| [vscode-vsce](docs/vscode-vsce.md#中文) | 检查 VS Code 扩展工程，将源码和清单打包成 VSIX。 | 开发辅助 | 1063 |
| [Wakaru](docs/wakaru.md#中文) | JavaScript 反编译工具，可拆分打包文件、展开压缩代码并恢复部分转译结构，提供 CLI 和网页试用。 | 开发辅助 | 1090 |
| [Wall-X](docs/wall-x.md#中文) | Wall-X 提供 WALL 系列视觉语言动作模型（VLA）的训练与推理脚本，可用 LeRobot 数据微调模型，根据相机图像、机器人状态和语言指令预测一段动作，并在 LIBERO 中评估。 | 开发辅助 | 1385 |
| [wil](docs/wil.md#中文) | 用 C++ 资源包装器管理 Windows 句柄，降低遗漏资源释放的风险。 | 开发辅助 | 3016 |
| [win32metadata](docs/win32metadata.md#中文) | 生成标准化 Win32 接口元数据，为不同语言的绑定生成器提供输入。 | 开发辅助 | 1524 |
| [winappCli](docs/winappcli.md#中文) | 通过命令行创建 Windows 应用工程，管理打包与开发配置。 | 开发辅助 | 1442 |
| [Windows for Rust](docs/windows-rs.md#中文) | 为 Rust 程序选择 Windows API 功能集，通过类型绑定调用 Win32 或 WinRT。 | 开发辅助 | 13163 |
| [WindowsAppSDK](docs/windowsappsdk.md#中文) | 在桌面应用接入 Windows 平台 API，复用窗口与界面组件。 | 开发辅助 | 4763 |
| [wireit](docs/wireit.md#中文) | 按依赖关系执行包脚本，缓存输出并跳过未变化的任务。 | 开发辅助 | 6439 |
| [Worktrunk](docs/worktrunk.md#中文) | 提供 wt / git-wt 命令与 Shell 集成的并行 Git worktree 管理工具，支持列表状态查看、目录切换、生命周期钩子与强删前恢复备份。 | 开发辅助 | 12565 |
| [wshobson/agents](docs/wshobson-agents.md#中文) | 面向 Claude Code、Codex CLI 和 OpenCode 等编程工具的插件集，可将 Markdown 角色、技能与命令转换为各工具可加载的文件，并用 plugin-eval 检查技能。 | 开发辅助 | 44267 |
| [wwwbasic](docs/wwwbasic.md#中文) | 在网页或 Node.js 中运行 BASIC 示例，复用教学程序。 | 开发辅助 | 1150 |
| [xls](docs/xls.md#中文) | 解释硬件描述并执行高层次综合，把计算逻辑转换成硬件实现。 | 开发辅助 | 2027 |
| [xquic](docs/xquic.md#中文) | 实现 QUIC 与 HTTP/3 客户端和服务端，通过测试脚本验证网络传输。 | 开发辅助 | 1945 |
| [XStudio](docs/xstudio.md#中文) | 集中调度移动端自动化测试，收集设备执行结果。 | 开发辅助 | 1032 |
| [xurl](docs/xurl.md#中文) | 从命令行向 X API 发送认证请求，查询账户身份并读取帖子数据。 | 开发辅助 | 1434 |
| [yalantinglibs](docs/yalantinglibs.md#中文) | 把 C++ 结构体序列化成字节缓冲区，在工具和服务间交换类型化数据。 | 开发辅助 | 2199 |
| [yamlfmt](docs/yamlfmt.md#中文) | 格式化 YAML 文件，统一缩进和序列布局。 | 开发辅助 | 1859 |
| [yapf](docs/yapf.md#中文) | 按指定代码风格重排 Python 源文件，统一缩进与换行。 | 开发辅助 | 13992 |
| [Zephyr](docs/zephyr.md#中文) | 面向微控制器的可扩展嵌入式实时操作系统（RTOS）与 west 构建测试 CLI，支持 Arm、RISC-V、x86 板卡及 QEMU 仿真验证。 | 开发辅助 | 17451 |
| [zerocopy](docs/zerocopy.md#中文) | 为 Rust 类型定义字节转换约束，减少解析二进制结构时的复制。 | 开发辅助 | 2692 |
| [Zoo Design Studio](docs/kittycad-modeling-app.md#中文) | Zoo Design Studio 是 KittyCAD 的桌面 CAD 应用。用鼠标绘制零件或直接编辑 KCL 源码，都能更新同一份三维模型并用版本控制追踪尺寸改动。 | 开发辅助 | 1390 |

</details>

<a id="included-media"></a>

<details>
<summary><strong>图像与音视频</strong> · 240 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [3D Model Anything](docs/3d-model-anything.md#中文) | 结合 Node.js 网页场景编辑器与智能体技能的工作流工具，将 iPhone LiDAR 房间扫描与照片转为可交互编辑的 Three.js 三维场景。 | 图像与音视频 | 3031 |
| [3dviz-pro-max](docs/3dviz-pro-max.md#中文) | 用 Three.js 模板制作交互式三维演示，通过浏览器截图检查模型、光照和视角。 | 图像与音视频 | 1958 |
| [Abyssal Garden](docs/abyssal-garden.md#中文) | 封装为单文件 HTML 的 WebGPU 程序化海底 3D 交互场景（附可读源码构建工程），支持地形生物着色器渲染、画质分档与实时音频合成。 | 图像与音视频 | 1440 |
| [ACE Music V1 Flash](docs/ace-music-v1-flash.md#中文) | 基于循环 2B 语言模型与 DiT 的开源本地流式全曲音乐生成系统，支持 30 语种人声或器乐 48 kHz 歌曲合成，跨 MLX/PyTorch/vLLM/C++ 并提供桌面端、CLI、Python 库与 Agent Skill。 | 图像与音视频 | 8356 |
| [ACE-Step](docs/ace-step.md#中文) | 开源音乐生成基座模型与 CLI/API 工具链（acestep、infer-api.py），支持文本歌词生曲、Audio2Audio 重混、音色克隆、歌词编辑与 LoRA 微调。 | 图像与音视频 | 5356 |
| [ACE-Step 1.5](docs/ace-step-1-5.md#中文) | 开源本地音乐生成与编辑模型（LM 规划器 + DiT 架构），支持提示词与 50+ 语种歌词生成最长 10 分钟歌曲、翻唱重绘、人声转伴奏及 LoRA 微调，提供 CLI、HTTP API、Gradio 与 Docker。 | 图像与音视频 | 16973 |
| [Agent Sprite Forge](docs/agent-sprite-forge.md#中文) | 让智能体根据文字或已有图像制作 2D 游戏精灵、动作和地图，并导出动画图集。 | 图像与音视频 | 14465 |
| [amazon-kinesis-video-streams-webrtc-sdk-c](docs/amazon-kinesis-video-streams-webrtc-sdk-c.md#中文) | 在原生应用中建立 WebRTC 会话，实时收发音视频流。 | 图像与音视频 | 1209 |
| [Anatomy](docs/anatomy.md#中文) | 面向编码智能体的机械隐喻原理图技能与 Node.js 工具包，生成带交互与因果读数的等轴测 SVG、WebGL 着色器层、独立 HTML 或 React 组件。 | 图像与音视频 | 27394 |
| [angle](docs/angle.md#中文) | 把 OpenGL ES 调用转换到目标图形后端，为浏览器应用渲染图像。 | 图像与音视频 | 4160 |
| [Anidoodle](docs/anidoodle.md#中文) | 面向 Claude Code/Codex 的代码手绘插画与逐笔动画技能及 Node.js/FFmpeg 工具集，内置 32 种画风、角色连续性控制与代码配乐。 | 图像与音视频 | 1693 |
| [Animate](docs/animate.md#中文) | 面向 Claude Code 的程序化动画技能，通过分镜确认与单 Canvas 绘制剪纸、像素、数学等风格画面及配乐，经 Playwright 与 FFmpeg 导出 MP4。 | 图像与音视频 | 1967 |
| [Anime.js](docs/anime.md#中文) | MIT 开源 JS/TS 动画引擎（v5），统一驱动 CSS、SVG、DOM、Canvas2D、WebGL 与 WebGPU 动画，可结合无头浏览器导出视频。 | 图像与音视频 | 76477 |
| [App Store Screenshots](docs/app-store-screenshots.md#中文) | 将应用截图排版为 App Store 和 Google Play 宣传图，按设备、尺寸和语言批量导出 PNG。 | 图像与音视频 | 8457 |
| [Arnis](docs/arnis.md#中文) | 跨平台桌面应用与 CLI 地图生成工具，读取 OpenStreetMap 地理与高程数据生成 Minecraft、Luanti 与 Hytale 方块世界。 | 图像与音视频 | 18642 |
| [ArtCraft](docs/artcraft.md#中文) | 桌面 AI 创作工作台，结合二维画面编排、三维场景和图像/视频模型，组织生成素材与创作流程。 | 图像与音视频 | 41207 |
| [ASCII](docs/ascii.md#中文) | 可嵌入网页的 TypeScript ASCII 动画组件库，支持 React、Next.js、Astro、Web Components 与 HTML，并可导出 SVG 动画。 | 图像与音视频 | 1232 |
| [Audacity](docs/audacity.md#中文) | 跨 Windows、macOS 与 Linux 的 GPLv3 开源多轨桌面数字音频编辑器与录音工具，支持波形精修、内置效果器与 VST3 插件后期混音。 | 图像与音视频 | 19506 |
| [AudioCraft](docs/audiocraft.md#中文) | Meta 开源的 PyTorch 深度学习音频生成与编解码库，集成 MusicGen、JASCO、AudioGen、MAGNeT、EnCodec 与 AudioSeal 的推理及训练代码（代码 MIT，权重 CC-BY-NC 4.0）。 | 图像与音视频 | 24127 |
| [AuK](docs/auk.md#中文) | 把对话文本合成为语音，按指定时长返回音频样本和采样率。 | 图像与音视频 | 1660 |
| [Auto-Editor](docs/auto-editor.md#中文) | 高速 Nim 命令行自动视频剪辑工具，自带官方 Agent Skill，支持静音/运动裁剪、变速与 NLE 时间轴 XML 导出。 | 图像与音视频 | 6592 |
| [AutoClip](docs/autoclip.md#中文) | 本地优先的桌面应用、Web 服务、CLI 与 MCP 工具（autoclip-mcp），将播客、访谈和直播回放自动剪成带说话人跟踪、烧录字幕与封面的多平台短视频。 | 图像与音视频 | 15521 |
| [Awesome DESIGN.md](docs/awesome-design-md.md#中文) | 面向编程与设计智能体的知名网站 DESIGN.md 规范文集，以纯文本 Markdown 提炼配色、字体排版、设计变量、布局与组件规则供生成界面时复用。 | 图像与音视频 | 127606 |
| [Awesome Fable 5.2](docs/awesome-fable-5-2.md#中文) | 汇总 286 个 Claude Fable 5.2 浏览器游戏、3D 场景、动画与网页工具的参考目录及可搜索网页索引，附提示词与源码链接供 AI 生成任务借鉴。 | 图像与音视频 | 2041 |
| [Bang Motion](docs/bang-motion.md#中文) | 面向编码智能体的动态网页动画技能，以连续镜头将图文编排为单个 index.html，并支持通过 Puppeteer 与 FFmpeg 导出横竖屏 MP4。 | 图像与音视频 | 2201 |
| [bezier-easing](docs/bezier-easing.md#中文) | 零依赖 MIT 开源 JavaScript/TypeScript 三次贝塞尔缓动函数库（BezierEasing），以采样与牛顿迭代法实现与 CSS cubic-bezier 一致的动画插值计算。 | 图像与音视频 | 1855 |
| [Biodiversity](docs/biodiversity.md#中文) | 处理野外相机图像和声音记录，检测动物并分类物种。 | 图像与音视频 | 1095 |
| [Blender](docs/blender.md#中文) | 免费开源 3D/2D 动画、建模与视频剪辑套件，支持无头 CLI（blender -b -P）与 bpy Python API 脚本自动化渲染。 | 图像与音视频 | 24283 |
| [BlenderGIS](docs/blendergis.md#中文) | Blender 地理空间插件与 bpy 接口（importgis.osm_file），导入 OSM、Shapefile 与 GeoTIFF 高程数据构建三维地形街区场景。 | 图像与音视频 | 10008 |
| [C++ 3D Styles](docs/cpp-3d-styles.md#中文) | 包含 630 种程序化 C++ 三维动画风格、16 部多镜头短片源码及 Code-to-Video 智能体技能，支持按视觉配方改编 C++ 场景并渲染有声 MP4。 | 图像与音视频 | 3298 |
| [Camera Shakify](docs/camera-shakify.md#中文) | Blender 相机抖动插件与 bpy 接口（camera_shake_add），支持在三维镜头上叠加多组可调强度、速度与时间偏移的手持运镜抖动。 | 图像与音视频 | 1370 |
| [cinecode](docs/cinecode.md#中文) | 面向编码智能体的影片制作技能。用网页画布或 Three.js 编排画面与声音，通过浏览器和 FFmpeg 输出 MP4。 | 图像与音视频 | 2593 |
| [Cinetic](docs/leonxlnx-cinetic.md#中文) | 面向编码智能体的动效设计技能（$cinetic-studio）与插件，从简报覆盖脚本节奏、字形合成、配乐剪辑及带可编辑源码的 1080p60 影片导出。 | 图像与音视频 | 4175 |
| [Claude Animated Shorts](docs/claude-animated-shorts.md#中文) | 面向 Claude Code 的竖屏动画短片技能。用 Three.js 与 Remotion 渲染角色、场景和声音，附带桥梁故事示例。 | 图像与音视频 | 3658 |
| [Claude Animation Base](docs/claudeanimationbase.md#中文) | 基于 Node.js、p5.js 与 p5.brush 的手绘角色动画起始工程，提供 Clawd 角色、时间线、接触表检查及无头 Chrome/FFmpeg MP4 渲染。 | 图像与音视频 | 2995 |
| [Claude Animation Skills](docs/claude-animation-skills.md#中文) | 包含 16 种视觉风格的 Claude Code 本地动画技能集，基于 GSAP/Three.js、HyperFrames 与 FFmpeg 将创意渲染为 1080x1920 竖屏 MP4 短片。 | 图像与音视频 | 4504 |
| [code2video-nano](docs/code2video-nano.md#中文) | 收录 21 个 Code2Video 创作简报、离线对比页与 23 组基线/技能版程序化视频渲染源码（含 render.sh），覆盖 Blender、GLSL、Three.js 与 C++17。 | 图像与音视频 | 26 |
| [ComfyUI](docs/comfyui.md#中文) | 基于可视化节点图的桌面/网页应用与本地 HTTP API 工作流引擎，用于组合、排队执行和复用图像、视频、音频等生成式 AI 推理管线。 | 图像与音视频 | 147310 |
| [cosmos](docs/cosmos.md#中文) | 根据物理场景描述生成视频，例如机器人穿过仓库通道的运动序列。 | 图像与音视频 | 12746 |
| [CosyVoice](docs/cosyvoice.md#中文) | 提供 Python 接口与 WebUI 的开源语音生成工具库，支持跨语言零样本声音克隆、自然语言指令控制情感语速、发音修正及双向流式语音合成。 | 图像与音视频 | 24432 |
| [CozyClay](docs/cozyclay.md#中文) | 在浏览器中搭建 Three.js 场景，摆放角色、规划镜头并导出 MP4 参考视频。 | 图像与音视频 | 1845 |
| [dawn](docs/dawn.md#中文) | 在原生应用调用 WebGPU 接口，跨图形后端执行渲染任务。 | 图像与音视频 | 1265 |
| [Deep-Live-Cam](docs/deep-live-cam.md#中文) | 使用本地 ONNX 模型的 Python 桌面图形应用（python run.py），凭单张源人脸图即可进行实时摄像头换脸、多脸映射及图片与视频导出。 | 图像与音视频 | 102039 |
| [Demucs](docs/demucs.md#中文) | 基于混合频谱/波形跨域 Transformer（htdemucs v4）的开源音乐音源与人声伴奏分离 Python 库与命令行工具，支持人声、鼓、贝斯、伴奏四轨分离及双轨卡拉 OK 提取。 | 图像与音视频 | 3779 |
| [Depth Anything V2](docs/depth-anything-v2.md#中文) | 单目图像与视频深度估计基座模型与 PyTorch 工具链（Small/Base/Large 及度量深度扩展），提供 Python API、run.py/run_video.py 脚本与 Gradio 界面。 | 图像与音视频 | 9446 |
| [Deskworlds](docs/deskworlds.md#中文) | 本地运行的 macOS 菜单栏动态壁纸桌面应用（亦支持 WebGL2 浏览器模式），渲染可投喂互动的程序化水景与自然 3D 场景，并按桌面可见性与电源状态自动降载。 | 图像与音视频 | 468 |
| [Diagram Design](docs/diagram-design.md#中文) | 面向智能体的独立图表设计技能与布局几何校验器，支持导入常见图表格式并按主题与品牌配色输出无外部依赖的 HTML 与 SVG 结构、流程和对比图。 | 图像与音视频 | 67558 |
| [DiffSynth-Studio](docs/diffsynth-studio.md#中文) | 用扩散管线生成或编辑图片，加载超分辨率 LoRA 增强输入图的细节。 | 图像与音视频 | 13557 |
| [Diffusers](docs/diffusers.md#中文) | Hugging Face 基于 PyTorch 的扩散模型 Python 库（diffusers），提供预训练图像、视频、音频生成流水线、可替换采样调度器与微调示例。 | 图像与音视频 | 34932 |
| [DirectX-Graphics-Samples](docs/directx-graphics-samples.md#中文) | 从 DirectX 12 图形样例学习网格着色器，验证几何管线的绘制效果。 | 图像与音视频 | 6908 |
| [DirectXTex](docs/directxtex.md#中文) | 读写 DDS 纹理，通过命令行转换格式与尺寸。 | 图像与音视频 | 2205 |
| [DirectXTK](docs/directxtk.md#中文) | 加载纹理和精灵资源，通过批处理绘制二维场景。 | 图像与音视频 | 2883 |
| [DirectXTK12](docs/directxtk12.md#中文) | 使用 Direct3D 12 工具加载纹理，成批渲染精灵图。 | 图像与音视频 | 1783 |
| [DLSS](docs/dlss.md#中文) | 把 DLSS 集成到渲染器，使用低分辨率输入与运动信息重建高分辨率画面。 | 图像与音视频 | 1780 |
| [draco](docs/draco.md#中文) | 压缩三维网格和点云，生成便于传输的 Draco 文件。 | 图像与音视频 | 7609 |
| [dsh-image-gen](docs/dsh-image-gen.md#中文) | DeepSeek Harness 的原生图像插件，让智能体在对话中生成、编辑和对比图像，内置 500+ 提示词、图库与多模型工作流。 | 图像与音视频 | 2136 |
| [Eagle](docs/eagle.md#中文) | 按文字或视觉提示批量定位图像中的目标，生成区域坐标。 | 图像与音视频 | 3910 |
| [earshot](docs/earshot.md#中文) | 面向编码智能体的纯 CPU 音效合成与音频描述工具，提供 earshot CLI、Python 包、MCP 服务、Claude Code 插件与技能。 | 图像与音视频 | 6053 |
| [edge-tts](docs/edge-tts.md#中文) | 通过命令行与 Python 库调用 Microsoft Edge 在线语音服务，无需 API 密钥即可同步生成 MP3 配音与 SRT 定时字幕。 | 图像与音视频 | 12935 |
| [editly](docs/editly.md#中文) | 声明式 JSON5 视频合成 CLI 与 Node.js 库，支持 GL 转场、标题、Canvas/Shadertoy 图层与音频闪避，导出 MP4/GIF。 | 图像与音视频 | 5692 |
| [EffectCraft](docs/effectcraft.md#中文) | 纯 Rust 动效工作台，提供 effectcraft-cli 无头渲染与 MCP 服务、308 种特效、JSON 工程及 Lottie/MP4 导出。 | 图像与音视频 | 10172 |
| [Excalidraw](docs/excalidraw.md#中文) | 手绘风格白板网页应用与可嵌入 React 组件，支持将文本或智能体生成的 Mermaid 转为可编辑图表并导出 .excalidraw、PNG 与 SVG。 | 图像与音视频 | 138032 |
| [explainer-video](docs/explainer-video.md#中文) | 面向编程智能体的纯代码动画视频技能，含 132 套 Three.js/Canvas 风格模板、readcheck 自检与本地 1080p MP4 导出。 | 图像与音视频 | 6264 |
| [F5-TTS](docs/f5-tts.md#中文) | 基于参考音频的零样本语音合成与声音克隆工具，提供分块推理、多说话人/多风格配音、CLI、Gradio 界面及模型微调流程。 | 图像与音视频 | 15607 |
| [faster-whisper](docs/faster-whisper.md#中文) | 基于 CTranslate2 的 Python Whisper 语音转写库，支持 CPU/GPU 量化与批量推理、PyAV 解码、VAD 过滤及逐词时间戳。 | 图像与音视频 | 26823 |
| [FFmpeg](docs/ffmpeg.md#中文) | 开源多媒体命令行引擎（ffmpeg/ffprobe/ffplay）与底层 C 音视频库，支持转码、滤镜图合成、序列帧编码、字幕烧录与配音混流。 | 图像与音视频 | 70393 |
| [ffmpeg-skill](docs/ffmpeg-skill.md#中文) | 面向编程智能体的本地视频编辑技能、CLI 与 42 工具 MCP 服务，基于 FFmpeg 完成剪辑、去静音、字幕、响度处理与成片自检及 HTML 复核。 | 图像与音视频 | 10542 |
| [FFmpegInterop](docs/ffmpeginterop.md#中文) | 为 Windows 应用构建 FFmpeg 桥接组件，接入媒体解码和播放。 | 图像与音视频 | 1365 |
| [filament](docs/filament.md#中文) | 加载三维场景并编译材质，实时渲染基于物理的光照效果。 | 图像与音视频 | 21494 |
| [Fish Speech](docs/fish-speech.md#中文) | 支持多角色配音、跨语种声音克隆、情感标签控制与 Drama 3 多轮局部语音编辑的模型推理套件，提供 CLI、API、Docker 与 WebUI。 | 图像与音视频 | 33764 |
| [Fluent Emoji](docs/fluentui-emoji.md#中文) | 按关键词或 Unicode 码位查找微软表情素材，在界面和文档中使用扁平 SVG 或立体 PNG。 | 图像与音视频 | 10351 |
| [FramePack](docs/framepack.md#中文) | 本地 Gradio 图生视频工具，用参考图和动作提示词逐段生成 30 fps MP4，支持固定种子、时长设置和中途预览。 | 图像与音视频 | 17622 |
| [FreeMoCap](docs/freemocap.md#中文) | 无标记三维动作捕捉界面与 Python 工具（freemocap），支持多机位标定、MediaPipe 关键点三角测量、骨架重建与 Blender 导出。 | 图像与音视频 | 11218 |
| [FunASR](docs/funasr.md#中文) | 集成离线与流式语音识别、VAD 语音检测、标点恢复及说话人处理的音频工具集，提供 Python AutoModel 接口与导出 JSON/SRT 的 CLI。 | 图像与音视频 | 21058 |
| [FunClip](docs/funclip.md#中文) | 转写视频或录音，按选中的文字截取对应片段并生成字幕。 | 图像与音视频 | 6748 |
| [Gathered Scenes Zine Skill](docs/gathered-scenes-zine-skill.md#中文) | 面向智能体的撕纸拼贴纸刊技能（scenes-gathered-zine-v1-3），保留照片片段并延展插画、色块与双语短文案，默认输出 3:5 竖版画面。 | 图像与音视频 | 5660 |
| [GIF Factory](docs/gif-factory.md#中文) | 面向编码智能体的图像与动画制作技能集，附带 Python/FFmpeg 导出脚本，支持表情包循环 GIF、动态海报、动态签名、绘本与知识短片。 | 图像与音视频 | 1940 |
| [GNM](docs/gnm.md#中文) | Google 开源的参数化 3D 人体与头部统计模型（支持 NumPy/JAX/PyTorch/TF）及单目图像/视频到带表情 3D 头部网格的推理拟合套件。 | 图像与音视频 | 8367 |
| [God's Eye View](docs/gods-eye-view.md#中文) | 支持 Node.js 与 Docker 部署的交互式三维地球 Web 应用，叠加卫星、航班、船舶、地理与环境公开图层，支持地图导入与街景联动。 | 图像与音视频 | 65241 |
| [GPT-SoVITS](docs/gpt-sovits.md#中文) | 支持零样本推理与少样本微调的声音克隆及跨语种语音合成套件（python webui.py），集成人声分离、音频切片、ASR 转写与标注工具。 | 图像与音视频 | 65252 |
| [GSAP](docs/gsap.md#中文) | 零依赖框架无关的 JavaScript 动画与时间轴编排引擎，支持 CSS、SVG、Canvas 与 WebGL，内置 ScrollTrigger、Flip、SplitText 与 MorphSVG 等插件。 | 图像与音视频 | 33385 |
| [Handy](docs/handy.md#中文) | 跨平台快捷键本地语音听写桌面应用（含 CLI 控制与后处理钩子），支持 Whisper、Parakeet 等离线模型与 VAD，识别后自动粘贴到当前输入框。 | 图像与音视频 | 38948 |
| [Hex](docs/hex.md#中文) | 跨平台本地语音听写与录音文件转写工具，提供桌面端、CLI、本地认证 API 与 TypeScript SDK，支持自定义词表、转写历史与文本处理管道。 | 图像与音视频 | 7045 |
| [HolyArrs](docs/holyarrs.md#中文) | 通过 Docker 自托管的媒体库请求与入库管理 Web 应用，整合来源配置、请求审批、筛选规则与字幕处理，并连接现有下载器与媒体服务器。 | 图像与音视频 | 1325 |
| [Huashu Art Motion](docs/huashu-art-motion.md#中文) | 面向编程智能体的艺术解说动画技能（依赖 Playwright 与 FFmpeg 渲染），内置 36 种艺术风格、9 种解说语法与 8 种参数化动画片段。 | 图像与音视频 | 6941 |
| [Huashu Design](docs/huashu-design.md#中文) | 面向编码智能体的 HTML 原生设计技能，支持多方向视觉探索、交互式网页与 App 原型、导出可编辑 PPTX 的幻灯片、信息图及 MP4/GIF 动效。 | 图像与音视频 | 29538 |
| [huashu-motion](docs/huashu-motion.md#中文) | 面向产品发布片与节奏编排的动效技能及 om CLI 工具链，支持配乐卡点、om studio 点帧批注、自动质检与多 Chrome 并行渲染 MP4/MOV。 | 图像与音视频 | 3858 |
| [Hunyuan3D 2](docs/hunyuan3d-2.md#中文) | 两阶段图像转带纹理 3D 资产系统（DiT 形状生成与 Paint 纹理合成），提供 Python 接口、Gradio、API 服务与 Blender 插件。 | 图像与音视频 | 15462 |
| [Hunyuan3D-1](docs/hunyuan3d-1.md#中文) | 从单张图片或文字提示构建三维资产，分阶段生成多视图与网格。 | 图像与音视频 | 3520 |
| [Hunyuan3D-2.1](docs/hunyuan3d-2-1.md#中文) | 从参考图生成三维网格，随后为几何模型生成基于物理的材质贴图。 | 图像与音视频 | 4982 |
| [HunyuanDiT](docs/hunyuandit.md#中文) | 根据中英文提示词生成多分辨率图片，可在同一提示下比较不同推理设置。 | 图像与音视频 | 4290 |
| [HunyuanVideo](docs/hunyuanvideo.md#中文) | 根据提示词生成视频，可选 FP8 权重或多卡并行推理。 | 图像与音视频 | 13012 |
| [HunyuanWorld-Mirror](docs/hunyuanworld-mirror.md#中文) | 从多视角图像恢复相机参数和场景几何，导出 COLMAP 数据或高斯表示。 | 图像与音视频 | 1256 |
| [HunyuanWorld-Voyager](docs/hunyuanworld-voyager.md#中文) | 从静态图片和相机运动生成带深度的视频，再将结果转换为点云。 | 图像与音视频 | 1637 |
| [HY-Motion 1.0](docs/hy-motion-1-0.md#中文) | 腾讯混元十亿参数级 DiT 流匹配文本转 3D 人体骨骼动作生成模型（1.0B/0.46B），提供 local_infer.py、Gradio 界面与 FBX 动画管线支持。 | 图像与音视频 | 2931 |
| [HY-WorldPlay](docs/hy-worldplay.md#中文) | 依据输入场景和相机动作生成可探索的视频序列，支持自定义移动轨迹。 | 图像与音视频 | 1651 |
| [Hyperframes](docs/hyperframes.md#中文) | 基于 HTML/CSS 可定位动画的程序化视频引擎，提供 CLI、Agent 技能与桌面工作台，经无头 Chromium 与 FFmpeg 渲染 MP4。 | 图像与音视频 | 85034 |
| [Ian Xiaohei Illustrations](docs/ian-xiaohei-illustrations.md#中文) | 面向 Codex 的中文文章配图技能，先提炼核心概念规划分镜清单，再生成并校验 16:9 白底手绘“小黑”风格隐喻 PNG 插图。 | 图像与音视频 | 13217 |
| [Immich](docs/immich.md#中文) | 基于 Docker Compose 自托管的照片与视频图库（含 Web 与手机自动备份端），支持 RAW/实况照片、人脸识别聚类与本地 CLIP 语义检索。 | 图像与音视频 | 119440 |
| [IndexTTS](docs/index-tts.md#中文) | 支持中英日西阿多语种的本地声音克隆套件（IndexTTS-2.5，提供 Python/CLI/WebUI），支持拼音纠音、音色与情绪分离控制及语速调节。 | 图像与音视频 | 25665 |
| [Infinigen](docs/infinigen.md#中文) | 基于 Blender/Cycles 的程序化三维场景生成器（infinigen CLI），按随机种子生成室内材质布局并渲染 RGB、深度与表面法线样本。 | 图像与音视频 | 7829 |
| [inksight](docs/inksight.md#中文) | 从手写图片恢复笔画轨迹，把静态字迹转为数字墨迹序列。 | 图像与音视频 | 1034 |
| [InvokeAI](docs/invokeai.md#中文) | 支持 Windows、macOS 与 Linux 的本地 AI 图像创作工作台，融合局部重绘/扩图统一画布、可视化节点工作流、图像放大与模型管理。 | 图像与音视频 | 29105 |
| [KittenTTS](docs/kittentts.md#中文) | 轻量多语种 Python 语音合成库（KittenTTS），支持在本地 CPU 上通过 ONNX Runtime 流式合成、调节语速并导出 WAV 旁白。 | 图像与音视频 | 17336 |
| [Kokoro](docs/kokoro.md#中文) | Kokoro-82M 轻量语音模型的 Python 推理库（KPipeline），支持在本地 CPU 上分段合成普通话、英语等多语种 24 kHz WAV。 | 图像与音视频 | 11014 |
| [Kokoro-FastAPI](docs/kokoro-fastapi.md#中文) | 面向 Kokoro-82M 的本地与 Docker TTS 服务，提供 OpenAI 兼容接口、词级时间戳字幕与音色混合，支持 CPU/GPU/MPS。 | 图像与音视频 | 5836 |
| [LatentSync](docs/latentsync.md#中文) | 用命令行或 Gradio 输入人像视频和配音音轨，LatentSync 通过音频条件潜扩散模型调整嘴部动作，输出与新语音同步的 MP4。 | 图像与音视频 | 6478 |
| [Lemo-Opuscar](docs/lemo-opuscar.md#中文) | 面向编程智能体的代码动画短片模板库与技能，收录 99 种视觉风格指南、提示词与示例源码，通过浏览器逐帧渲染与 FFmpeg 合成可逐镜头修改的影片。 | 图像与音视频 | 16446 |
| [libpag](docs/libpag.md#中文) | 在浏览器实时渲染 PAG 动画，预览从动效工程导出的素材。 | 图像与音视频 | 5850 |
| [line-art-animation](docs/line-art-animation.md#中文) | 面向编码智能体的手绘墨线 SVG 动画技能、本地 MCP 服务与零依赖 TypeScript 库，内置步态求解、昼夜循环与确定性逐帧视频导出。 | 图像与音视频 | 1820 |
| [LivePortrait](docs/liveportrait.md#中文) | 基于驱动视频或可复用运动模板的人物与动物肖像动画生成工具，提供命令行推理（python inference.py）与 Gradio 交互界面。 | 图像与音视频 | 19514 |
| [LongLive](docs/longlive.md#中文) | 用智能体记录故事实体，为后续镜头生成参考画面，改善长视频中的角色一致性。 | 图像与音视频 | 2992 |
| [LosslessCut](docs/lossless-cut.md#中文) | LosslessCut 是基于 FFmpeg 的桌面音视频剪辑器，支持无损裁剪、合并片段和无转码换封装，可通过 CLI 打开剪辑工程并用本机 HTTP API 导出片段。 | 图像与音视频 | 47770 |
| [Lottie Web](docs/lottie-web.md#中文) | 在浏览器中以 SVG、Canvas 或 HTML 渲染 Lottie JSON 动画的 JS 库，支持按帧精确定位与分段播放以辅助视频合成检查。 | 图像与音视频 | 33391 |
| [LTX-2](docs/ltx-2.md#中文) | 面向同步音视频生成的 Python 流水线与 LoRA 训练工具库，支持文/图/音生视频、IC-LoRA 视频转换、关键帧插值与局部片段重生成。 | 图像与音视频 | 10280 |
| [LTX-Video](docs/ltx-video.md#中文) | LTX-Video v0.9.x 的命令行和 Python 推理工具，支持文生视频、图生视频、多关键帧动画和双向视频续写，输出 MP4。 | 图像与音视频 | 11905 |
| [lumenx](docs/lumenx.md#中文) | 把小说文本拆成剧本、角色和镜头，生成配音与动态漫剧视频。 | 图像与音视频 | 1581 |
| [Mac Duo](docs/mac-duo.md#中文) | 基于 ScreenCaptureKit 与 Metal 的 macOS 菜单栏工具，按 MacBook 屏幕开合角为实时画面施加透视倾斜、模糊与渐暗。 | 图像与音视频 | 1236 |
| [Mage](docs/mage.md#中文) | 通过轻量多模态模型理解图片与视频，生成流式内容描述。 | 图像与音视频 | 1827 |
| [maker.js](docs/maker-js.md#中文) | 用 JavaScript 描述参数化几何形状，生成切割或绘图用矢量图。 | 图像与音视频 | 2091 |
| [Manim Community](docs/manim.md#中文) | 社区维护的开源 Python 程序化数学与讲解动画引擎，可通过 manim CLI 与 Scene 脚本在本地免费渲染视频或静帧。 | 图像与音视频 | 44864 |
| [ManimGL (3b1b/manim)](docs/manimgl.md#中文) | 3Blue1Brown 创建的开源 OpenGL 加速 Python 程序化动画引擎，通过 manimgl CLI 支持实时交互预览与本地数学讲解视频渲染。 | 图像与音视频 | 98147 |
| [MASt3R](docs/mast3r.md#中文) | 基于三维空间锚定的稠密图像匹配、多视图度量三维重建（MASt3R-SfM）与视觉定位 PyTorch 框架，提供 demo.py、visloc.py 与 Docker 交互演示。 | 图像与音视频 | 3208 |
| [Material Maker](docs/material-maker.md#中文) | 基于 Godot Engine 的开源节点图程序化纹理制作与 3D 模型表面绘制桌面工具，通过互联程序化节点编排材质贴图与自定义画笔，服务于游戏与 3D 资产制作管线。 | 图像与音视频 | 6860 |
| [MCP for Blender](docs/mcp-for-blender.md#中文) | 包含 Blender 插件与本地 Python MCP 服务的桥接工具，让 AI 智能体用自然语言编排三维场景、网格材质、脚本执行与场景渲染。 | 图像与音视频 | 34616 |
| [MediaPipe](docs/mediapipe.md#中文) | MediaPipe 提供跨平台端侧机器学习 SDK。Python 的 ObjectDetector 可在图片、视频帧和摄像头画面中检测目标，返回边界框、类别和置信度。 | 图像与音视频 | 38442 |
| [MG Styles 15](docs/mg-styles-15.md#中文) | 15 支 10 秒程序化动态设计样片集，公开提示词、SVG/Three.js/Blender 源码、Python 声音脚本与 FFmpeg 流程。 | 图像与音视频 | 3540 |
| [MixedRealityToolkit-Unity](docs/mixedrealitytoolkit-unity.md#中文) | 在 Unity 中组装混合现实交互场景，复用空间控件。 | 图像与音视频 | 6076 |
| [MLT Framework](docs/mlt.md#中文) | 开源多媒体时间轴框架与 melt 命令行工具，支持脚本化多轨音视频拼接、转场、滤镜及可复现的 XML/CLI 渲染导出。 | 图像与音视频 | 1905 |
| [MLX Audio](docs/mlx-audio.md#中文) | 面向 Apple Silicon 的 MLX 本地语音库，提供 TTS/STT/STS 命令行与 OpenAI 兼容服务运行 Kokoro 等模型。 | 图像与音视频 | 8512 |
| [MMAudio](docs/mmaudio.md#中文) | 基于 PyTorch 的视频音效合成工具（demo.py），可根据无声视频画面与文字提示生成同步环境声和动作音效，输出独立 FLAC 与带音轨 MP4。 | 图像与音视频 | 2519 |
| [model-viewer](docs/model-viewer.md#中文) | 在网页嵌入可交互的三维模型，提供旋转查看和增强现实预览。 | 图像与音视频 | 8501 |
| [modelscope](docs/modelscope.md#中文) | 通过任务名加载预训练模型，例如分离人像前景并返回带透明度的结果。 | 图像与音视频 | 9277 |
| [MoGe](docs/moge.md#中文) | 微软开源的单目三维几何估计 CLI 与 PyTorch 库（moge infer），从单张照片预测逐像素深度图、表面法线与相机视场角并导出 GLB 或 PLY。 | 图像与音视频 | 3331 |
| [MoneyPrinterTurbo](docs/moneyprinterturbo.md#中文) | 提供 WebUI、API、CLI 与 Docker 部署的短视频自动化生成系统，可将主题或自定义文稿转化为脚本、TTS 配音、字幕与多画幅成片。 | 图像与音视频 | 144052 |
| [monster-mash](docs/monster-mash.md#中文) | 从二维草图生成可变形三维角色，编辑运动并预览动画。 | 图像与音视频 | 1335 |
| [MOSS-TTS](docs/moss-tts.md#中文) | 覆盖中粤英等 31 种语言的长篇语音合成工具，支持拼音/IPA 发音与时长控制，并可通过 llama.cpp（GGUF）与 ONNX 在本地离线推理。 | 图像与音视频 | 4495 |
| [MOSS-TTS-Nano](docs/moss-tts-nano.md#中文) | 支持中文等 20 种语言的轻量级本地语音合成 CLI 与服务，可通过 ONNX 在 CPU 上免费合成多镜头 WAV 旁白与授权音色克隆。 | 图像与音视频 | 4823 |
| [Motion](docs/motion.md#中文) | 面向 JavaScript、React（motion/react）与 Vue（motion-v）的 MIT 开源混合动画引擎，支持弹簧、手势、布局过渡、滚动时间轴及官方 motion-ai 技能与 MCP 服务。 | 图像与音视频 | 37804 |
| [Motion Canvas](docs/motion-canvas.md#中文) | 开源 TypeScript 生成器驱动的 2D 矢量程序化动画库与实时可视化编辑器，支持配音同步动态图形制作与视频导出。 | 图像与音视频 | 21637 |
| [Motion Design Skill](docs/motion-design-skill.md#中文) | LottieFiles 开源的编程智能体动效设计技能，提供缓动曲线、错落入场与微交互规范，适配 CSS、GSAP 与 Lottie。 | 图像与音视频 | 5009 |
| [motion-skills](docs/motion-skills.md#中文) | 开源编程智能体动态图形技能集，内置 10 项带抽帧自检脚本的核心技能与 npx iart-motion 本地预览工作台，覆盖讲解短片、动态排版与数据图表动画。 | 图像与音视频 | 3685 |
| [motionbricks](docs/motionbricks.md#中文) | 根据给定姿态目标补全中间动作，为角色和机器人生成连续动画。 | 图像与音视频 | 2112 |
| [MoviePy](docs/moviepy.md#中文) | 基于 FFmpeg 的开源 Python 视频编辑与合成库，支持智能体通过 v2 API 编写脚本完成剪辑、字幕标题与音视频配音合成导出。 | 图像与音视频 | 15417 |
| [MovieRoll](docs/movieroll.md#中文) | 通过分段滚动推理生成长视频，按显存预算选择量化与解码方式。 | 图像与音视频 | 1134 |
| [MPFB](docs/mpfb2.md#中文) | 面向 Blender 4.2+ 的角色建模插件与 Python 算子，可按体型、肌肉量与场景比例生成可编辑的人体基础三维网格模型。 | 图像与音视频 | 1030 |
| [MyGo Music](docs/mygo-music.md#中文) | 面向 macOS、Windows 与 Linux 的原生桌面音乐播放器，支持本地无损音频、歌词、播客插件扩展，并可调用本地 Qwen3-ASR 生成字幕。 | 图像与音视频 | 1408 |
| [NeonClipping](docs/neonclipping.md#中文) | 从长视频或直播回放中挑选高光切片，按语句调整起止点，批量导出带字幕的竖屏短视频。 | 图像与音视频 | 3911 |
| [Nerfstudio](docs/nerfstudio.md#中文) | 模块化神经辐射场（NeRF）端到端三维场景重建与新视角合成 Python 框架，集成 COLMAP 多视角数据解析、Open3D/PyMeshLab 几何处理、实时 Web 3D 查看器及 Docker/Pixi 环境。 | 图像与音视频 | 12426 |
| [neuroglancer](docs/neuroglancer.md#中文) | 在浏览器查看大型体数据，通过 Python 集成控制切片与标注。 | 图像与音视频 | 1604 |
| [oboe](docs/oboe.md#中文) | 在 Android 中创建低延迟音频流，统一不同系统版本的音频接口。 | 图像与音视频 | 4154 |
| [Open Generative AI](docs/open-generative-ai.md#中文) | 可自托管的 AI 图像与视频创作 Web/桌面工作台，支持文生图、图生视频、口型同步与节点工作流，可接 MuAPI 云端或本地 sd.cpp 推理。 | 图像与音视频 | 35058 |
| [OpenCreator](docs/opencreator.md#中文) | 以 Codex CLI 为执行引擎的桌面与 Web 多模态创作工作台，结合对话、技能、MCP、独立转录字幕编辑器与版本历史管理图片和视频制作。 | 图像与音视频 | 14380 |
| [OpenDesign](docs/open-design.md#中文) | 支持桌面端、Web 与 MCP 接入的智能体设计工作台，从参考截图提取 DESIGN.md 规范并生成可预览的 HTML/CSS 原型、演示稿与视频。 | 图像与音视频 | 113471 |
| [OpenMontage](docs/openmontage.md#中文) | OpenMontage 让编程智能体按自然语言要求编写脚本、制作动画、配音和剪辑视频，也提供将 JSON 分镜渲染为 H.264 MP4 的 Remotion 命令行示例。 | 图像与音视频 | 91919 |
| [OpenMotion](docs/openmotion.md#中文) | 开源智能体视频工作台、技能与 MCP 服务，用 HTML 与 Motion.md 编写可编辑视频工程，支持拆解复刻参考视频并在时间轴渲染 MP4。 | 图像与音视频 | 16254 |
| [OpenUSD](docs/openusd.md#中文) | 皮克斯开源的通用场景描述（OpenUSD）C++/Python SDK 与 CLI 工具（usdcat），用于三维场景分层合成、动画交换与格式转换。 | 图像与音视频 | 7837 |
| [OpenVoice](docs/openvoice.md#中文) | MIT 与 MyShell 开源的即时音色克隆与跨语种语音合成 Python 库（V1/V2），支持细粒度情绪、口音、节奏控制及英西法中日韩原生多语种生成。 | 图像与音视频 | 38515 |
| [p5.js](docs/p5-js.md#中文) | 开源 JavaScript 创意编程库，通过 setup()/draw() 编写 2D、WebGL 与 WebGPU 生成式动画，支持导出 GIF 与视频。 | 图像与音视频 | 24609 |
| [PaddleClas](docs/paddleclas.md#中文) | 用花卉数据训练或微调图像分类器，再对单张图片预测类别。 | 图像与音视频 | 5869 |
| [PaddleX](docs/paddlex.md#中文) | 按名称加载视觉处理产线，对图片执行识别并导出结构化预测。 | 图像与音视频 | 6325 |
| [Papercraft](docs/papercraft.md#中文) | 面向编程智能体的立体纸艺动画技能与截帧导出脚本，用 Three.js 或 Canvas 模拟纸片沿折痕立起并导出静帧或 MP4 视频。 | 图像与音视频 | 5244 |
| [personaplex](docs/personaplex.md#中文) | 按角色描述和声音条件生成全双工语音对话，离线保存回复音频与文字。 | 图像与音视频 | 12883 |
| [PhotoPrism](docs/photoprism.md#中文) | 基于 Docker 自托管的照片与视频管理服务，提供 Web、WebDAV 与只读 MCP 图库检索，支持自动打标、人脸识别及 RAW/EXIF 筛选。 | 图像与音视频 | 40456 |
| [Piper](docs/piper1-gpl.md#中文) | 基于 ONNX 的高速本地离线语音合成 CLI 与 Python 库（PiperVoice），支持中英文等多语种及按解说稿逐行批量导出 WAV。 | 图像与音视频 | 6747 |
| [PixelDiT](docs/pixeldit.md#中文) | 在像素空间按文本生成图像，用配置和检查点控制生成分辨率。 | 图像与音视频 | 1039 |
| [pixelfx](docs/pixelfx.md#中文) | 内置 244 种代码化像素风动画特效的 JS 库，提供 Node 透明 PNG 精灵表导出脚本（兼容主流游戏引擎）与 Claude Code 特效技能。 | 图像与音视频 | 9876 |
| [Pocket TTS](docs/pocket-tts.md#中文) | Kyutai 开源的本地 CPU 语音合成 CLI 与 Python 库，官方模型支持 7 种语言离线生成 WAV 旁白、HTTP 复用与授权音色克隆。 | 图像与音视频 | 10737 |
| [Popost](docs/popost.md#中文) | 支持 Codex、Claude Code 等 20+ 智能体的热门社交视频与图文轮播复刻工具（Agent Skill、CLI 与本地画布编辑器），可将 TikTok、小红书、YouTube 等 10+ 平台链接结合 200+ 模板转为可编辑项目。 | 图像与音视频 | 13326 |
| [Prism](docs/prism.md#中文) | 在视频扩散中使用动态稀疏注意力，按输入条件生成高分辨率视频。 | 图像与音视频 | 1327 |
| [PyAV](docs/pyav.md#中文) | FFmpeg 底层 C 库的 Python 绑定，支持通过 av.open 与 add_stream 从 NumPy/Pillow 逐帧编码视频并混流音频。 | 图像与音视频 | 3363 |
| [PySceneDetect](docs/pyscenedetect.md#中文) | 通过 Python API 检测视频切镜并返回各段起止时间码，或用 scenedetect 命令行按镜头切分视频、保存代表帧。 | 图像与音视频 | 5942 |
| [Qwen-Image](docs/qwen-image.md#中文) | 接入 Diffusers 的文生图与图像编辑模型及 Gradio/API 服务示例，支持画面内文字渲染与多参考图指令编辑。 | 图像与音视频 | 8487 |
| [Qwen-Image-2.1](docs/qwen-image-2-1.md#中文) | 用 Qwen 图像模型按提示词生成图片，或结合参考图进行编辑。 | 图像与音视频 | 2412 |
| [Qwen-Image-Layered](docs/qwen-image-layered.md#中文) | 把单张图片拆成可独立编辑的 RGBA 图层，调整后重新合成。 | 图像与音视频 | 2261 |
| [Qwen3-TTS](docs/qwen3-tts.md#中文) | 基于 qwen-tts Python 库的本地十语种语音合成模型，支持预设音色、自然语言语气控制、音色设计、参考音频克隆与批量 WAV 生成。 | 图像与音视频 | 15474 |
| [RADIO](docs/radio.md#中文) | 提取不同分辨率图像的全局和空间表征，用于图像匹配与下游视觉模型。 | 图像与音视频 | 2023 |
| [rea-video](docs/rea-video.md#中文) | 面向 AI 智能体的开源视频逐镜头逆向拆解 CLI 与 Agent Skill，鉴定实拍/AI 生成/代码渲染制作方式并输出分层 VIDEO.md 包与 HTML/PDF 复刻报告。 | 图像与音视频 | 22865 |
| [React Three Fiber](docs/react-three-fiber.md#中文) | Three.js 的声明式 React 渲染器，支持编程智能体在 React 或 Remotion 中以 JSX 构建帧级确定性 3D 场景与动画。 | 图像与音视频 | 34649 |
| [Real-ESRGAN](docs/real-esrgan.md#中文) | 提供 Python 推理脚本与跨平台 NCNN Vulkan 便携 CLI 的图像超分辨率工具，用预训练模型批量修复放大照片与动漫素材。 | 图像与音视频 | 38382 |
| [rembg](docs/rembg.md#中文) | 提供 CLI、Python 库与 HTTP 服务的图像抠图工具，基于分割模型批量移除背景、监控目录并导出透明图或前景蒙版。 | 图像与音视频 | 26376 |
| [Remotion](docs/remotion.md#中文) | 基于 React 与 TypeScript 的程序化视频引擎，提供 Studio 交互预览、CLI/服务端批量渲染及编码智能体 Agent Skills。 | 图像与音视频 | 73840 |
| [Remotion Agent Skills](docs/remotion-skills.md#中文) | 在编程智能体中用 /remotion-create 把文字描述或视频素材编排成 React 合成，添加字幕后可用 /remotion-render 导出视频、静帧或可编辑时间线。 | 图像与音视频 | 10594 |
| [Revideo](docs/revideo.md#中文) | 基于 TypeScript 生成器的无头程序化视频渲染引擎，支持 Claude / Codex 生成场景并经 renderVideo() 导出 MP4。 | 图像与音视频 | 4313 |
| [Rhubarb Lip Sync](docs/rhubarb-lip-sync.md#中文) | 从语音录音离线自动生成 2D 角色口型同步时间轴的开源 C++ 命令行工具，支持 6–9 种标准音素口型映射，可导出 JSON、TSV、XML 与 Moho/OpenToonz .dat 文件并集成 After Effects 与 Spine。 | 图像与音视频 | 2977 |
| [Sa2VA](docs/sa2va.md#中文) | 按文本描述在图像或视频中定位对象，生成像素级分割掩码。 | 图像与音视频 | 1714 |
| [SALMONN](docs/salmonn.md#中文) | 让多模态语言模型根据录音回答问题，并批量处理音频与提示词。 | 图像与音视频 | 1598 |
| [SAM 2 (Segment Anything Model 2)](docs/sam2.md#中文) | 通过 Python 在图像或视频帧上用点或框指定目标，生成分割掩码。SAM 2 支持自动图像分割、多目标跟踪和逐帧掩码传播。 | 图像与音视频 | 20448 |
| [SAM 3](docs/sam3.md#中文) | Meta 图像与视频分割 Python 库，支持按文字概念、点、框或掩码提示生成目标掩码与边界框，并跨帧跟踪视频目标。 | 图像与音视频 | 12319 |
| [SAM 3D Objects](docs/sam-3d-objects.md#中文) | 基于 PyTorch 的单图三维物体重建工具，从照片与目标掩码估计形状、纹理、姿态与场景布局，并导出 PLY 三维高斯文件。 | 图像与音视频 | 7991 |
| [Sana](docs/sana.md#中文) | 用 SANA 扩散模型从文本生成图片，调整引导强度和随机种子比较构图。 | 图像与音视频 | 10101 |
| [Scarlet](docs/scarlet.md#中文) | 用 AI 剪辑访谈和口播，剪掉停顿、口误和重复录制的片段，逐处对照原片后导出视频或字幕。 | 图像与音视频 | 2259 |
| [SCM](docs/scm.md#中文) | 面向 Apple Silicon Mac 的本地素材检索桌面应用，支持按画面语义、OCR 文字和 Whisper 对白搜索图片与视频并定位镜头时间。 | 图像与音视频 | 529 |
| [SFX Kit](docs/sfx-kit.md#中文) | 从 28 类、320 个 CC0 音效中为视频转场、动画和界面交互选音，按同步点对齐画面并调整旁白下的音量。 | 图像与音视频 | 1098 |
| [sherpa-onnx](docs/sherpa-onnx.md#中文) | 基于本地 ONNX 模型的跨平台语音工具包，提供 Python/C++ 接口与离线脚本，支持中英文语音合成、语音识别、说话人分离与强制对齐。 | 图像与音视频 | 16874 |
| [Shorts Studio Skills](docs/shorts-studio-skills.md#中文) | Shorts Studio Skills 为 Claude Code、Codex 和 Gemini CLI 提供四个短视频制作技能，涵盖竖屏故事脚本、Remotion 与 three.js 三维动画、逐词同步字幕和独立字幕视频导出。 | 图像与音视频 | 1272 |
| [skia](docs/skia.md#中文) | 在二维画布绘制图元，设置画笔样式并生成图像。 | 图像与音视频 | 11130 |
| [Spectral.js](docs/spectral-js.md#中文) | 模拟颜料混色，为绘画工具生成混合色、调色板和渐变。 | 图像与音视频 | 1394 |
| [Speech](docs/speech.md#中文) | 用预训练语音模型批量转写录音，也提供语音合成和训练组件。 | 图像与音视频 | 18887 |
| [Stickman Video Director](docs/stickman-video-director.md#中文) | 面向 Claude Code 与 Codex 的开源火柴人动画短视频制作 Agent Skill，支持 20+ 视觉风格，将文本脚本或主题自动编排为含配音、字幕与音效的成品动画视频。 | 图像与音视频 | 15487 |
| [Subvox](docs/subvox.md#中文) | 基于动态时间规整与统计评估的 macOS 实验原型应用，研究 AirPods 头部运动传感数据能否识别小词汇量无声口型。 | 图像与音视频 | 838 |
| [SwarmUI](docs/swarmui.md#中文) | 集成生成面板与 ComfyUI 节点工作流的本地可扩展网页界面，支持运行图像、视频与音频生成模型、图像编辑及参数网格对比。 | 图像与音视频 | 4791 |
| [Sweety Handdraw Video](docs/sweety-handdraw-video.md#中文) | 面向 Claude Code 与 Codex 的手绘口播视频技能及 Python/FFmpeg 本地渲染管线，执行描线、填色、手写文字与旁白时间轴对齐。 | 图像与音视频 | 1218 |
| [swiftshader](docs/swiftshader.md#中文) | 通过 CPU 执行 Vulkan 渲染，为无独立 GPU 的环境生成图像。 | 图像与音视频 | 2602 |
| [Synfig Studio](docs/synfig.md#中文) | 开源 2D 矢量与补间动画引擎，支持以 XML 场景文件（.sif/.sifz）配合 synfig 无头 CLI 批量渲染动画。 | 图像与音视频 | 2582 |
| [tapnet](docs/tapnet.md#中文) | 在视频中跟踪指定像素点，估计跨帧位置与可见性。 | 图像与音视频 | 2316 |
| [Teardown](docs/teardown.md#中文) | 面向 Claude Code 的 3D 机械原理演示技能。支持部件拆解、剖视、联动、自动演示与人工交互，可构建离线 HTML 并录制 MP4。 | 图像与音视频 | 3534 |
| [tgfx](docs/tgfx.md#中文) | 在移动端用 GPU 绘制矢量图形和图像，借助平台示例对比渲染后端。 | 图像与音视频 | 1635 |
| [Three.js](docs/three-js.md#中文) | 基于 WebGL/WebGPU 的 JavaScript 3D 图形库，支持程序化场景、GLTF 模型、相机动画与着色器演示或无头抓帧渲染视频。 | 图像与音视频 | 122594 |
| [tinyasr](docs/tinyasr.md#中文) | 零依赖端侧多语言语音识别 Rust 库与 C API（含 WebAssembly 支持），采用约 30–38 MiB 的 INT4 量化 Zipformer 模型离线识别 75 种语言，内置流式与二次精修解码、Silero VAD、标点时间戳与 78 语种识别。 | 图像与音视频 | 7360 |
| [Tone.js](docs/tone-js.md#中文) | 基于浏览器 Web Audio API 的 MIT 开源 TypeScript 交互音乐与程序化合成框架，内置合成器、效果器、音符/节拍时间记法与全局 DAW Transport 调度器。 | 图像与音视频 | 15209 |
| [TRELLIS](docs/trellis.md#中文) | 从单张图片生成结构化三维表示，导出网格或高斯表示。 | 图像与音视频 | 14762 |
| [TRELLIS.2](docs/trellis-2.md#中文) | 微软开源的 4B 参数图像转 3D 与网格纹理生成模型，基于 O-Voxel 稀疏体素表示生成支持任意复杂拓扑与完整 PBR 材质（颜色/粗糙度/金属度/透明度）的高分辨率 3D 资产。 | 图像与音视频 | 14204 |
| [Turbo Kart Rally](docs/turbo-kart-rally.md#中文) | 无需构建步骤的浏览器 WebGL2 Three.js 卡丁车竞速示例，展示纯代码程序化生成三维几何、纹理、音效及 AI 对手控制。 | 图像与音视频 | 50 |
| [Two.js](docs/two-js.md#中文) | 渲染器无关的浏览器 2D 矢量绘图与帧循环动画 JS/TS 库，统一支持 WebGL、Canvas2D 与 SVG 场景图渲染、安全 SVG 导入及面向编程智能体的动画生成工作流。 | 图像与音视频 | 9251 |
| [unilm](docs/unilm.md#中文) | 选用多模态预训练模型，提取图文特征用于跨模态检索。 | 图像与音视频 | 22259 |
| [UniRig](docs/unirig.md#中文) | 统一三维网格自动绑骨与蒙皮框架（SIGGRAPH 2025），通过自回归骨骼树生成与骨骼-顶点交叉注意力为人物、动物及通用 3D 资产预测骨骼与蒙皮权重。 | 图像与音视频 | 3056 |
| [Unlimited-SVG](docs/unlimited-svg.md#中文) | 将位图转成可编辑的 SVG 路径，用基准样例比较矢量化结果。 | 图像与音视频 | 6330 |
| [Upscayl](docs/upscayl.md#中文) | 使用 AI 超分辨率模型放大低分辨率图像的桌面工具，支持批量处理和模型选择。 | 图像与音视频 | 52784 |
| [vap](docs/vap.md#中文) | 在网页中合成带透明度的视频动画，按帧事件控制播放与叠加效果。 | 图像与音视频 | 4188 |
| [VGGT](docs/vggt.md#中文) | 前馈式多视图三维视觉几何 Transformer（CVPR 2025），可在数秒内从单张至数百张图像联合推理相机内外参、深度图、三维点云图与 3D 点轨迹，并支持导出 COLMAP 格式对接 3DGS/NeRF 及 Gradio/Viser 可视化。 | 图像与音视频 | 14873 |
| [VHS](docs/vhs.md#中文) | 声明式终端录屏 CLI 工具，通过纯文本 .tape 脚本在本地或 Docker 无头渲染 GIF、MP4 与 WebM 演示视频。 | 图像与音视频 | 21669 |
| [VibeVoice](docs/vibevoice.md#中文) | 对长音频执行语音识别，生成按说话人区分的转录文本。 | 图像与音视频 | 57978 |
| [Video Shotcraft](docs/video-shotcraft.md#中文) | 面向产品宣传片与功能演示的智能体技能与 Remotion 制作管线，采集真实网页素材编排镜头，导出 MP4 与剪映可编辑草稿。 | 图像与音视频 | 19790 |
| [video-use](docs/video-use.md#中文) | 面向 Claude Code 和 Codex 的视频剪辑技能，按逐词转写去掉口头禅、重录和停顿，用 Python 与 FFmpeg 将剪辑清单渲染为带字幕的 MP4。 | 图像与音视频 | 32896 |
| [Video2X](docs/video2x.md#中文) | 在 Windows 或 Linux 上用 Video2X 命令行和 Vulkan GPU 做视频超分辨率或补帧，用 Real-ESRGAN、Real-CUGAN 放大画面，或用 RIFE 输出高帧率视频。 | 图像与音视频 | 23341 |
| [VideoLingo](docs/videolingo.md#中文) | 通过 Streamlit 或本地 HTTP API 转写视频和音频，按词对齐、分段并翻译 SRT 字幕，还可为视频合成配音。 | 图像与音视频 | 19876 |
| [vision_transformer](docs/vision-transformer.md#中文) | 在笔记本中加载视觉 Transformer，比较图像分类预测。 | 图像与音视频 | 12804 |
| [Voicebox](docs/voicebox.md#中文) | MIT 开源本地 AI 语音工作室，集成声音克隆、自然语言音色设计、跨应用听写、分章 M4B/MP3 导出及兼容 OpenAI 的本地 TTS 接口（POST /v1/audio/speech）。 | 图像与音视频 | 64079 |
| [VoiceMode](docs/voicemode.md#中文) | 面向编程智能体的开源 MCP 服务器与命令行工具，结合本地离线 Kokoro TTS 与 Whisper.cpp STT，实现双向自然语音对话交互。 | 图像与音视频 | 1545 |
| [VoiceStudio](docs/voicestudio.md#中文) | 在本地运行语音克隆、声音设计、转录和视频配音。另提供听写、有声书、批量任务及本地 API 与 MCP 接口。 | 图像与音视频 | 110994 |
| [VoxCPM](docs/voxcpm.md#中文) | 提供 voxcpm CLI 与 Python 接口的 30 语种 48 kHz 语音合成模型，支持文字设计音色、声音克隆及带时间戳的批量旁白生成。 | 图像与音视频 | 44623 |
| [Wan2.2](docs/wan2-2.md#中文) | 支持单卡/多卡 PyTorch 推理及 Diffusers/ComfyUI 集成的开源视频生成模型套件，涵盖文生视频、图生视频、音频驱动与角色动作动画。 | 图像与音视频 | 18725 |
| [WeVisOne-VL](docs/wevisone-vl.md#中文) | 按文字查询定位图片中的对象，并对指定前景生成透明度蒙版。 | 图像与音视频 | 1455 |
| [Whisper](docs/whisper.md#中文) | OpenAI 开源的多语言语音识别模型，提供 whisper CLI 与 Python 接口及 MIT 权重，支持本地音频转写、语种识别与译成英文。 | 图像与音视频 | 112864 |
| [whisper.cpp](docs/whisper-cpp.md#中文) | 基于 ggml 的零依赖纯 C/C++ OpenAI Whisper 语音识别引擎，提供 whisper-cli 与 C API，支持整数量化、VAD 及 CPU/Apple Silicon/CUDA/Vulkan/Wasm 离线转写。 | 图像与音视频 | 56579 |
| [WhisperX](docs/whisperx.md#中文) | 提供 whisperx CLI 与 Python 接口的增强语音转写工具，在 Whisper 基础上增加 VAD 批量切分、逐词强制对齐、说话人分离与字幕导出。 | 图像与音视频 | 25405 |
| [wuffs](docs/wuffs.md#中文) | 解析二进制文件格式，把压缩图像解码为像素。 | 图像与音视频 | 4932 |
| [xgplayer](docs/xgplayer.md#中文) | 把视频地址绑定到网页播放器，预览生成的视频并按需扩展流媒体播放。 | 图像与音视频 | 9323 |
| [YuE](docs/yue.md#中文) | 通过可编辑旋律与和弦计划生成人声与伴奏歌曲的 YuE2 分阶段 Python 推理库及编排技能（Apache-2.0 代码，权重采用 CC BY-NC）。 | 图像与音视频 | 13534 |

</details>

<a id="included-productivity"></a>

<details>
<summary><strong>文档与效率</strong> · 65 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [Aerial TV](docs/aerial-tv.md#中文) | Android TV 桌面启动器应用（APK），提供应用网格、文件夹、HDMI 快捷入口、动态壁纸屏保及手机端远程配置管理。 | 文档与效率 | 12155 |
| [AirCursor](docs/aircursor.md#中文) | 本地运行的 macOS 菜单栏桌面工具，将 AirPods/Beats 耳机头部追踪传感器动作转换为免手动鼠标指针移动、停留点击与点头手势。 | 文档与效率 | 226 |
| [anarlog](docs/anarlog.md#中文) | 本地优先的开源会议 AI 记事本，无机器人入会，支持设备端转写、本地 SQLite 存储与 CLI/MCP 供代理检索会议记录。 | 文档与效率 | 13343 |
| [Anki Desktop](docs/anki.md#中文) | 跨平台桌面端间隔重复记忆卡片应用，支持牌组管理、多媒体卡片模板、复习评分调度、插件扩展与可选的 AnkiWeb 云同步。 | 文档与效率 | 32834 |
| [Answer me with HTML](docs/answer-me-with-html.md#中文) | 供 AI Agent 使用的技能和本地渲染 CLI，将 Markdown 回答转换为包含图表、代码和交互反馈的单页 HTML。 | 文档与效率 | 6390 |
| [Anthropic Skills](docs/anthropic-skills.md#中文) | Anthropic 的智能体技能示例仓库；本条重点收录当前采用 Apache 2.0 的 Word、PDF、PowerPoint 和表格文档技能及辅助脚本。 | 文档与效率 | 196194 |
| [arxiv-latex-cleaner](docs/arxiv-latex-cleaner.md#中文) | 清理 LaTeX 论文工程，为 arXiv 提交准备精简源文件。 | 文档与效率 | 7213 |
| [best-skills](docs/best-skills.md#中文) | 采用 SKILL.md 格式的智能体技能集，覆盖论文、发明专利、汇报自媒体、Draw.io/Excalidraw 绘图及 Office/PDF 文档处理。 | 文档与效率 | 3176 |
| [budoux](docs/budoux.md#中文) | 用轻量模型识别短语边界，改善东亚文字排版换行。 | 文档与效率 | 1829 |
| [CCBaga](docs/ccbaga.md#中文) | 跨平台桌面与命令行工具，提供可备份恢复的本机 Claude 身份档案管理、独立隔离配置 Chromium 浏览器、区域设置与系统环境对照检查。 | 文档与效率 | 3618 |
| [cherry-markdown](docs/cherry-markdown.md#中文) | 在网页内编辑并实时预览 Markdown，便于审阅模型生成的文档。 | 文档与效率 | 4954 |
| [China Patent Disclosure Skill](docs/patent-disclosure-skill.md#中文) | 面向中国专利撰写的智能体技能与 Python 辅助脚本集，支持从技术资料起草专利交底书与申请文件、权利要求对照、附图整理及 Word OMML 公式导出。 | 文档与效率 | 13513 |
| [Chinese Independent Developer Directory](docs/chinese-independent-developer.md#中文) | 按收录日期、开发者与上线维护状态持续整理的中国独立开发者作品 Markdown 目录，涵盖网站、App、程序员工具与独立游戏子版面。 | 文档与效率 | 62115 |
| [Cicada](docs/cicada.md#中文) | 支持 macOS/Windows/Linux/Android 的会议与直播辅助应用（知了 Cicada），直接采集系统声音生成实时双语字幕、通话同声传译、可检索转写与纪要导出。 | 文档与效率 | 2347 |
| [Clash Client Directory (clashbk)](docs/clash.md#中文) | 汇总多平台 Clash 相关代理客户端的 Markdown 导航目录，提供桌面与移动端系统支持对照、下载入口、教程 Wiki 与停更版本备份线索。 | 文档与效率 | 11389 |
| [Claude PowerPoint Skill](docs/claude-powerpoint-skill.md#中文) | 为 AI 编程助手提供 PowerPoint 构建、检查和逐页渲染复核流程，支持跨平台生成 PPTX 及 Windows 下操作桌面 PowerPoint。 | 文档与效率 | 6 |
| [cn-math-taxonomy](docs/cn-math-taxonomy.md#中文) | 支持离线 PWA 的中小学至高中多学科静态知识图谱与自适应前置诊断网页工具，包含先修关系、课标映射、练习题库与学习路径导出。 | 文档与效率 | 8095 |
| [ColaMD](docs/colamd.md#中文) | 跨平台桌面 Markdown 编辑器应用（支持 macOS/Windows/Linux），提供所见即所得与源码双视图、外部文件修改实时同步、大纲主题及常用格式导出。 | 文档与效率 | 1303 |
| [Docling](docs/docling.md#中文) | 跨平台 Python 库与 CLI 文档解析工具，提取 PDF 版面顺序、表格、公式、Office 文档、扫描件 OCR 与音频转写，导出 Markdown、HTML 与 JSON。 | 文档与效率 | 70696 |
| [Echo Loop](docs/echo-loop.md#中文) | 面向 iOS 与 Android 的英语听说训练移动应用，围绕逐句精听、跟读、复述、语境卡片与可选 AI 讲解组织复习流程。 | 文档与效率 | 4772 |
| [Filee](docs/filee.md#中文) | 支持桌面端与 CLI 的本地文件批量转换工具，集成 Ollama 文档与电子书翻译、Whisper 音视频转字幕及 Vulkan 本地图像放大模块。 | 文档与效率 | 28180 |
| [Frontend Slides](docs/frontend-slides.md#中文) | Frontend Slides 是编程智能体技能，可将演讲提纲或 PowerPoint 文件转成固定 16:9 的 HTML 幻灯片，内嵌 CSS 和 JavaScript。 | 文档与效率 | 35286 |
| [GenOffice](docs/genoffice.md#中文) | 集成桌面端、genoffice CLI、技能与 MCP 的办公工作台，支持 Office、PDF、Markdown 与 HTML 的编辑、本地转换与检索。 | 文档与效率 | 12376 |
| [Goutoujunshi](docs/goutoujunshi.md#中文) | 面向 AI 助手的人际沟通分析技能，结合用户叙述、聊天截图与导出记录，按关系阶段、互惠与风险给出事实梳理、回复草案与行动选项。 | 文档与效率 | 9693 |
| [Guizang PPT Skill](docs/guizang-ppt-skill.md#中文) | 指导智能体生成单文件 HTML 演示文稿的技能与 Node.js 版式/对比度校验脚本，内置电子杂志与瑞士网格风格及本地浏览器双窗演讲者视图。 | 文档与效率 | 29911 |
| [Horizon](docs/horizon.md#中文) | 聚合 RSS、GitHub、HN 等多源信息的简报工具，提供 CLI、MCP 与技能，按配置评分去重并生成和推送中英双语 Markdown 日报。 | 文档与效率 | 14389 |
| [HowToCook](docs/howtocook.md#中文) | 面向程序员的结构化中文 Markdown 菜谱库与厨房准备指南，按菜品分类明确列出量化食材配比、厨具准备与确定性制作步骤。 | 文档与效率 | 103951 |
| [HowToGetAlong](docs/howtogetalong.md#中文) | 含 10 章 77 条场景经验的中文人际沟通知识库（提供在线/离线阅读、PDF 与智能体技能），覆盖合作、求助、拒绝、金钱边界与冲突表达。 | 文档与效率 | 2048 |
| [HowToLiveBetter](docs/howtolivebetter.md#中文) | 结构化中文生活事务知识库与 life-decision-guide 智能体技能，覆盖开支、应急、健康、社保与法律边界，附证据出处及多格式离线包。 | 文档与效率 | 75865 |
| [HowToLiveLonger](docs/howtolivelonger.md#中文) | 整理 64 篇饮食、运动与睡眠研究摘要的健康资料库，配套 data/evidence.json 与附带文献出处的 howtolivelonger 技能。 | 文档与效率 | 36107 |
| [i-have-adhd](docs/i-have-adhd.md#中文) | 面向多宿主编码智能体的回答格式插件与会话注入规则集（支持 OpenCode 等），强制先给出可执行动作再列出简明步骤，降低阅读负担。 | 文档与效率 | 61361 |
| [Investing for Beginners](docs/investing-for-beginners.md#中文) | 按短词条与主题链接组织的中文金融投资入门参考库，覆盖财报估值、订单机制、交易风险、美股、期权、加密资产与链上钱包安全。 | 文档与效率 | 4539 |
| [Joplin](docs/joplin.md#中文) | 覆盖桌面、移动端、CLI 与网页剪藏扩展的开源 Markdown 笔记与待办应用，支持标签、附件、全文检索、端到端加密同步及插件/MCP 接入。 | 文档与效率 | 57204 |
| [KISS Translator](docs/kiss-translator.md#中文) | 支持网页双语对照、段落上下文划词、文件图片与 YouTube 字幕翻译总结的浏览器扩展及用户脚本，可自由切换传统翻译引擎、云端大模型与本地 AI。 | 文档与效率 | 13389 |
| [Knowledge Work Plugins](docs/knowledge-work-plugins.md#中文) | 面向 Claude Cowork 与 Claude Code 的岗位化知识工作插件集，将文档起草、数据分析与业务运营技能、命令及外部连接器打包复用。 | 文档与效率 | 36258 |
| [Logics-Parsing](docs/logics-parsing.md#中文) | 解析图片和多页 PDF，输出 Markdown 正文、文档层级和原始标签。 | 文档与效率 | 1459 |
| [Marketing Skills](docs/marketingskills.md#中文) | 面向 AI 智能体的营销技能集与可选 Node.js CLI，围绕产品定位组织文案撰写、SEO、转化分析、B2B 冷邮件外联与目录提交流程。 | 文档与效率 | 60867 |
| [MarkItDown](docs/markitdown.md#中文) | 微软开源的 Python CLI 与 SDK，将 Office、PDF、HTML 等多种文件转换为保留标题、列表、表格和链接的 Markdown。 | 文档与效率 | 195977 |
| [MarkText](docs/marktext.md#中文) | 面向 macOS、Windows 与 Linux 的跨平台桌面 Markdown 编辑器，支持实时预览、代码块、表格、数学公式、主题切换与项目侧栏文件检索。 | 文档与效率 | 64049 |
| [MiaoYan](docs/miaoyan.md#中文) | Swift 原生 macOS 本地 Markdown 笔记应用，基于本地文件夹管理笔记，支持双向链接、数学公式、Mermaid 图表、历史版本与演示模式。 | 文档与效率 | 8781 |
| [MinerU](docs/mineru.md#中文) | 提供 CLI、Python SDK、API 与 Web 界面的复杂文档解析工具，支持多档位将 PDF、扫描件与 Office 文档转为带页码引用的结构化内容。 | 文档与效率 | 83808 |
| [百智办公 MonkeyAI](docs/monkeycode.md#中文) | 团队可在 MonkeyAI 中把表格和资料整理成演示文稿，管理员可按成员分配模型、知识库和 MCP 工具。 | 文档与效率 | 5606 |
| [NewsNow](docs/newsnow.md#中文) | 可自托管的多站点实时热点新闻聚合 Web 应用，配套官方 stdio MCP 服务向 AI 客户端提供科技、财经与综合新闻标题和原文链接。 | 文档与效率 | 22489 |
| [OpenLogi](docs/openlogi.md#中文) | 基于 Rust 的跨平台原生罗技外设配置工具，通过 HID++/UVC 协议设置鼠标、键盘与摄像头的按键映射、DPI、滚轮及跨电脑 Flow。 | 文档与效率 | 25783 |
| [OpenWhispr](docs/openwhispr.md#中文) | 跨平台桌面语音输入与会议转写应用，通过全局快捷键用本地 Whisper 将语音转为光标处文字，支持说话人区分、会议笔记与可选 AI 技能。 | 文档与效率 | 11669 |
| [PaddleOCR](docs/paddleocr.md#中文) | 多语言 Python OCR 与文档解析工具集（PaddleOCR / PP-StructureV3），识别文字、表格、公式与版式并导出结构化文本。 | 文档与效率 | 92809 |
| [PaperOrchestra](docs/paper-orchestra.md#中文) | Google Research 开源的多智能体学术写作 Python CLI，将研究想法与实验日志转化为含文献综述与图表的可提交 LaTeX 论文。 | 文档与效率 | 3837 |
| [PlayCover](docs/playcover.md#中文) | 面向 Apple Silicon Mac 的原生桌面工具，通过应用包装运行兼容的 ARM64 iOS 应用，提供键鼠触控映射、手柄支持与分辨率管理。 | 文档与效率 | 12156 |
| [PowerToys](docs/powertoys.md#中文) | 从屏幕区域识别文字，给文档整理和智能体输入准备可编辑文本。 | 文档与效率 | 143273 |
| [PPT Master](docs/ppt-master.md#中文) | 面向 AI 智能体的演示文稿技能与 Python 导出流水线，将文档或网页经 SVG 版式设计导出为原生 DrawingML 可编辑 PPTX。 | 文档与效率 | 77626 |
| [Prosyo GTM Skills](docs/gtm-skill.md#中文) | 面向 AI 助手的营销与销售（GTM）技能集，提供客户调研、有据可查的开发信起草、跟进、送达率检查与客户访谈归纳流程。 | 文档与效率 | 12 |
| [Read Frog](docs/read-frog.md#中文) | 支持 Chrome、Edge 与 Firefox 的语言学习浏览器扩展，集成网页与视频字幕翻译、自定义 AI 文本动作及 FSRS 词汇复习。 | 文档与效率 | 10456 |
| [Tendedero](docs/tendedero.md#中文) | 在 macOS 屏幕顶部暂存截图、复制文本、Markdown 笔记和链接的桌面工具，支持预览标注、置顶与多选拖放复用。 | 文档与效率 | 3263 |
| [Tolaria](docs/tolaria.md#中文) | 用 Markdown 文件和 Git 管理知识库，并通过桌面 AI 面板与 MCP 让模型和编程智能体检索、讨论或编辑笔记。 | 文档与效率 | 20559 |
| [TrendRadar](docs/trendradar.md#中文) | 带 MCP 服务的 Python/Docker 新闻热榜与国内外 RSS 聚合器，跟踪话题排名趋势并支持 AI 检索、翻译与飞书/Telegram 简报推送。 | 文档与效率 | 63753 |
| [Unlimited-OCR](docs/unlimited-ocr.md#中文) | 识别扫描页中的文字，用多页窗口处理长文档并输出连续文本。 | 文档与效率 | 33936 |
| [Unstructured](docs/unstructured.md#中文) | 支持自动识别格式并把 PDF、Office 文档、HTML 与图像拆分为结构化内容元素的 Python 库与 Docker 预处理工具。 | 文档与效率 | 15755 |
| [Up](docs/up.md#中文) | 提供中英文 Markdown/EPUB/PDF 书稿、诊断练习表与复盘模板的开放学习手册，覆盖英语进阶、AI 协作学习与项目实践。 | 文档与效率 | 70565 |
| [VNote](docs/vnote.md#中文) | 基于 Qt 的跨平台本地桌面笔记管理工具，支持 Markdown 编辑预览、Typst 实时 PDF 渲染、原生思维导图与内置 PDF 阅读。 | 文档与效率 | 13048 |
| [Window Sweaters](docs/window-sweaters.md#中文) | 给 macOS 窗口添加针织风格边框的桌面小工具，可按应用单独设置配色或关闭装饰，并高亮区分当前活动窗口。 | 文档与效率 | 1495 |
| [Word Atlas](docs/word-atlas.md#中文) | 支持本地存储与 WebGL2 视图的英语词汇学习网页应用，提供词条释义、例句、英美发音、插画及 FSRS 间隔复习调度。 | 文档与效率 | 4915 |
| [Yank Note](docs/yank-note.md#中文) | 基于 Monaco 的跨平台本地 Markdown 桌面编辑器，支持图表与 KaTeX 公式渲染、版本历史、可运行代码块、插件扩展及可选 AI 辅助。 | 文档与效率 | 6784 |
| [YiShu5 Agent Skills](docs/yishu5-claude-skills.md#中文) | 面向中文办公与创作的 AI Agent 技能集，包含会议纪要、日报周报、页面演示、写作和公众号工作流。 | 文档与效率 | 130 |
| [Yogurt](docs/yogurt.md#中文) | 在本机录制麦克风与系统音频的桌面会议纪要工具，离线生成转写与 Markdown 笔记，支持带出处的跨会议问答及可选本地 MCP 读取。 | 文档与效率 | 1788 |
| [Zettlr](docs/zettlr.md#中文) | 面向学术研究与长文写作的跨平台本地桌面 Markdown 编辑器，支持文献引用、双向笔记链接、Mermaid 图表、全文搜索与多格式导出。 | 文档与效率 | 13922 |

</details>

<a id="included-automation"></a>

<details>
<summary><strong>自动化</strong> · 50 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [Activepieces](docs/activepieces.md#中文) | 可自托管的可视化 AI 工作流自动化平台，支持将 TypeScript 集成组件发布为 MCP 工具，并提供循环分支、重试与人工审批节点。 | 自动化 | 25581 |
| [Agent Autoloop](docs/agent-autoloop.md#中文) | 本地事件调度与后台执行服务（含 CLI），将定时、GitHub 与 HTTP 事件分派给命令行编码智能体，支持人工问答卡片、会话续接与日志重放。 | 自动化 | 5427 |
| [agent-desktop](docs/agent-desktop.md#中文) | 基于操作系统无障碍 API 的跨平台 CLI 与 MCP 服务，将桌面窗口与控件树导出为带引用的 JSON 快照，供智能体执行点击、输入与截图。 | 自动化 | 24668 |
| [agentes.chat](docs/agentes-chat.md#中文) | 可自托管的 Web 与桌面团队协作聊天平台，让成员与智能体共享频道和私信，支持按智能体配置角色、模型、预算、定时流程、审批卡与 MCP 工具。 | 自动化 | 1597 |
| [artemis](docs/artemis.md#中文) | 把自然语言指令转成手机操作，在 Android 跨应用执行测试。 | 自动化 | 19928 |
| [AWS MCP Servers](docs/mcp.md#中文) | 给智能体接入 AWS 文档检索工具，按问题查询服务指南。 | 自动化 | 10085 |
| [AX](docs/google-ax.md#中文) | 基于 Kubernetes 的声明式智能体沙箱调度器与 CLI，支持定义任务、模型配置与隔离代码工作区，并提供任务状态查询和运行环境调试。 | 自动化 | 14733 |
| [azure-devops-mcp](docs/azure-devops-mcp.md#中文) | 把 Azure DevOps 工作项和代码库接入智能体，查询项目上下文。 | 自动化 | 2128 |
| [Browser Use](docs/browser-use.md#中文) | 通过持久 Python REPL 与 CDP 驱动本地或云端浏览器的网页自动化智能体工具，提供 Python SDK、CLI 与托管 Agent API。 | 自动化 | 121292 |
| [BrowserSkill](docs/browserskill.md#中文) | 让智能体查看已授权浏览器会话中的页面结构，提取可交互元素并保存截图。 | 自动化 | 11286 |
| [cc-connect](docs/cc-connect.md#中文) | 基于 Go 的本地桥接 CLI（cc-connect）与 Web 配置服务，将本机编码智能体接入飞书、钉钉、Slack、Telegram，支持会话管理、定时任务与文件收发。 | 自动化 | 16376 |
| [Chrome DevTools MCP](docs/chrome-devtools-mcp.md#中文) | 面向编码智能体的官方 Chrome DevTools MCP 服务、独立 CLI 与配套技能，支持自动操控 Chrome、读取调试状态以及录制分析页面性能追踪。 | 自动化 | 57952 |
| [compileflow](docs/compileflow.md#中文) | 从命令行运行带依赖的流程，修改输入并对比报价规则的执行结果。 | 自动化 | 1995 |
| [Composio](docs/composio.md#中文) | Composio 通过 Python、TypeScript SDK、CLI 和托管 MCP 接口连接智能体与外部应用，按用户建立会话，查找工具并执行已授权的操作。 | 自动化 | 31823 |
| [Cua (MIT Desktop Automation Components)](docs/cua-mit-components.md#中文) | Cua 仓库中 MIT 许可的 Python SDK、CLI、跨平台系统 Driver 与 Apple Silicon Lume 虚拟机工具，供智能体截图与键鼠自动化。 | 自动化 | 32442 |
| [CUAWright](docs/cuawright.md#中文) | 将网页操作目标转换为 Playwright 脚本，复用已验证的浏览器步骤。 | 自动化 | 6137 |
| [ESP32 iPhone Agent](docs/esp32-iphone-agent.md#中文) | 结合 ESP32-S3 固件、iOS 应用与屏幕视觉的真机自动化方案，使 AI 智能体可通过 USB 硬件输入操控真实 iPhone。 | 自动化 | 5022 |
| [flowgram.ai](docs/flowgram-ai.md#中文) | 搭建可视化工作流编辑器，用节点、端口和连线表示智能体工具的调用关系。 | 自动化 | 8664 |
| [Freefall](docs/freefall.md#中文) | 面向 Apple Silicon macOS 的语音与屏幕操控智能体，提供菜单栏应用、CLI 与 freefall mcp 服务供编码智能体观察并验证界面。 | 自动化 | 24111 |
| [Google MCP](docs/google-mcp.md#中文) | 用 ADK 示例连接远程 MCP 服务，联合查询地图与 BigQuery 数据。 | 自动化 | 4811 |
| [LoopForge](docs/loopforge.md#中文) | 自托管编码智能体交付编排平台（提供 Web、Docker 与 HTTP/MCP 接口），通过可视化 SOP、沙箱与人工审批组织多执行器完成需求交付。 | 自动化 | 3731 |
| [MagenticLite](docs/magentic-ui.md#中文) | 用 MagenticLite 操作浏览器和本地文件，在交互界面审阅执行过程。 | 自动化 | 10147 |
| [Maitian](docs/mdldm-maitian.md#中文) | 面向自媒体创作者的智能体多平台发布工作台，结合编码智能体发布 Skill、Node.js 中控与 Chrome 插件完成看片写文案、自动填表分发与数据复盘。 | 自动化 | 2398 |
| [Microsoft MCP Servers](docs/microsoft-mcp.md#中文) | 连接微软服务的 MCP 实现，让智能体按权限查询 Azure 资源。 | 自动化 | 3966 |
| [Mobile MCP](docs/mobile-mcp.md#中文) | 基于 Node.js 的移动端自动化 MCP 服务，让 AI 智能体读取无障碍树与屏幕截图并在 Android/iOS 模拟器与真机上执行点击与输入操作。 | 自动化 | 10616 |
| [MoveIt 2](docs/moveit2.md#中文) | 面向 ROS 2 机械臂的运动规划框架（move_group），结合运动学求解、关节约束与三维场景碰撞检测生成抓取及避障轨迹并支持 RViz 预览。 | 自动化 | 2189 |
| [n8n](docs/n8n.md#中文) | 支持 Docker 自托管的可视化工作流与 AI Agent 自动化平台，通过节点画布串联业务系统、大模型、自定义 JS/Python 代码与人工审批。 | 自动化 | 210807 |
| [Nav2](docs/nav2.md#中文) | 面向 ROS 2 移动机器人的导航框架（Navigation2），通过行为树与代价地图协同全局路径规划、局部避障控制与恢复行为。 | 自动化 | 5275 |
| [NOCA](docs/noca.md#中文) | NVIDIA 实验性计算机操作智能体工具包（含 Go CLI 与 OpenShell 沙盒），让 AI 在隔离目标机的桌面、浏览器与终端执行任务并记录审批审计。 | 自动化 | 7794 |
| [ODrive](docs/odrive.md#中文) | 面向旧款 ODrive v3.x 无刷电机控制器的开源固件与接口生成工程，支持交叉编译 Arm 固件并导出 Python/Arduino 枚举与 CAN 定义。 | 自动化 | 3909 |
| [OmniParser](docs/omniparser.md#中文) | 解析屏幕截图，标出可交互区域并生成图标说明。 | 自动化 | 25717 |
| [OpenCLI](docs/opencli.md#中文) | 结合 Chrome 桥接扩展与智能体技能的浏览器自动化 CLI（opencli），免导出 Cookie 复用登录态，提供 170+ 站点 JSON 命令。 | 自动化 | 32854 |
| [page-agent](docs/page-agent.md#中文) | 把自然语言指令转换为网页内的 DOM 操作，让用户通过对话控制页面。 | 自动化 | 29834 |
| [pg_durable](docs/pg-durable.md#中文) | 在 PostgreSQL 内启动持久工作流，保存 SQL 步骤的执行进度。 | 自动化 | 2883 |
| [PhoneBox](docs/phonebox.md#中文) | 搭配电脑端与 Android 手机的桌面触控副屏工具，支持实时查看系统指标、Claude Code/Codex 会话状态与配额、自定义宏面板及手机端权限审批。 | 自动化 | 2004 |
| [playwright](docs/playwright.md#中文) | 在多种浏览器中执行端到端测试，记录断言和页面截图。 | 自动化 | 103873 |
| [Playwright MCP](docs/playwright-mcp.md#中文) | 微软开源的 Playwright 浏览器自动化 MCP 服务（支持本地、HTTP 与 Docker），为 AI 智能体提供网页导航、结构快照与交互工具。 | 自动化 | 39780 |
| [playwright-cli](docs/playwright-cli.md#中文) | 让编程智能体从终端驱动浏览器，读取页面快照并操作元素。 | 自动化 | 16287 |
| [playwright-dotnet](docs/playwright-dotnet.md#中文) | 用统一的 .NET 接口驱动 Chromium、Firefox 与 WebKit，编写跨浏览器测试。 | 自动化 | 3048 |
| [playwright-java](docs/playwright-java.md#中文) | 用 Java 控制多种浏览器，复现页面交互并验证结果。 | 自动化 | 1581 |
| [playwright-python](docs/playwright-python.md#中文) | 通过 Python 同步接口启动浏览器，执行页面交互和自动化断言。 | 自动化 | 15212 |
| [powerbi-modeling-mcp](docs/powerbi-modeling-mcp.md#中文) | 把 Power BI 语义模型接入智能体，查询和维护模型定义。 | 自动化 | 1356 |
| [PX4 Autopilot](docs/px4-autopilot.md#中文) | 开源无人机与无人车飞控系统，具备 uORB 通信、DDS/ROS 2 桥接、飞行日志分析及 make px4_sitl Gazebo 软件在环仿真。 | 自动化 | 13361 |
| [Reason Network](docs/reason-network.md#中文) | 跨电脑运行后台守护进程与 MCP 通信工具，在团队成员的 Claude Code、Codex 与 Cursor 会话间共享分支状态并直接传话。 | 自动化 | 1748 |
| [ros2_control](docs/ros2-control.md#中文) | ROS 2 实时机器人控制框架，提供 C++ 硬件抽象插件与 ros2 control 命令行，统一加载切换控制器并管理关节状态与指令接口。 | 自动化 | 1111 |
| [RTAB-Map](docs/rtabmap.md#中文) | 面向移动机器人与三维重建的实时外观回环检测与 SLAM 建图 C++ 库、独立桌面应用与 CLI 工具集，支持跨平台桌面/移动端、Docker 及 ROS 2 生态集成。 | 自动化 | 4190 |
| [Stagehand](docs/stagehand.md#中文) | 提供 TS、Python、Go SDK 与本地 browse CLI 的浏览器智能体框架，通过 act/observe/extract 操控页面并提取结构化数据。 | 自动化 | 26077 |
| [UFO](docs/ufo.md#中文) | 协调桌面智能体处理跨应用任务，按屏幕状态选择下一步操作。 | 自动化 | 10274 |
| [work-iq](docs/work-iq.md#中文) | 从终端或 MCP 客户端查询工作上下文，汇总授权范围内的组织信息。 | 自动化 | 1092 |
| [XiaoZhi ESP32](docs/xiaozhi-esp32.md#中文) | 基于 ESP-IDF 的 ESP32 语音交互固件，支持离线唤醒、Opus 音频流传输、摄像头输入以及通过 MCP 控制扬声器、灯光与 GPIO。 | 自动化 | 33330 |

</details>

<a id="included-operations"></a>

<details>
<summary><strong>部署与运维</strong> · 43 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [1Panel](docs/1panel.md#中文) | 基于 Web 的 Linux 服务器运维管理面板，统一管理容器、数据库、站点、证书，并支持 GPU 监控与 vLLM 模型管理。 | 部署与运维 | 37458 |
| [3FS (Fire-Flyer File System)](docs/3fs.md#中文) | 面向 AI 训练与推理的高性能分布式文件系统，提供数据准备、训练样本加载、并行检查点与推理 KVCache 存储层。 | 部署与运维 | 12221 |
| [android-emulator-container-scripts](docs/android-emulator-container-scripts.md#中文) | 用容器启动 Android 模拟器，为自动化测试提供独立设备环境。 | 部署与运维 | 2123 |
| [Anthropic Sandbox Runtime](docs/anthropic-sandbox-runtime.md#中文) | 通过 CLI（srt）与库接口为智能体、MCP 服务和终端命令施加操作系统级文件读写路径与网络域名限制（sandbox-exec/bubblewrap）的沙箱运行时。 | 部署与运维 | 7155 |
| [Arize Phoenix](docs/phoenix.md#中文) | 支持自托管的 OpenTelemetry AI 可观测与评测平台（提供 Python SDK、Web、Docker 与 MCP），用于追踪调用轨迹与数据集实验。 | 部署与运维 | 12325 |
| [arthas](docs/arthas.md#中文) | 连接运行中的 Java 服务，查看线程和内存指标，定位推理网关的性能瓶颈。 | 部署与运维 | 37668 |
| [aspire](docs/microsoft-aspire.md#中文) | 用代码声明应用依赖，启动服务并观察运行状态。 | 部署与运维 | 6503 |
| [AWS CLI](docs/aws-cli.md#中文) | 从终端调用 AWS 服务，按查询表达式提取 S3 对象键与大小。 | 部署与运维 | 17438 |
| [AWS SAM CLI](docs/aws-sam-cli.md#中文) | 构建并在本地调试无服务器项目，生成 Lambda 部署包。 | 部署与运维 | 6734 |
| [aws-cdk](docs/aws-cdk.md#中文) | 用 TypeScript 声明云资源，合成 CloudFormation 模板并比较变更。 | 部署与运维 | 13030 |
| [cadvisor](docs/cadvisor.md#中文) | 采集容器 CPU 与内存用量，在本地界面检查资源趋势。 | 部署与运维 | 19627 |
| [Clash Verge Rev](docs/clash-verge-rev.md#中文) | 基于 Tauri 与 Mihomo 内核的跨平台桌面图形代理客户端，支持配置 Merge/Script 编辑、分流规则、系统代理、TUN 模式与 WebDAV 同步。 | 部署与运维 | 158520 |
| [Claude Cage](docs/claude-cage.md#中文) | 用于运行 Claude Code 与开发工具的桌面虚拟机及远程 SSH 工作台，集中管理客机终端/浏览器、按需项目目录共享、独立代理出口巡检与手机配对审批。 | 部署与运维 | 6137 |
| [CleanYourTV](docs/cleanyourtv.md#中文) | 面向 Android TV/Google TV 的 ADB 备份恢复脚本与轻量原生桌面启动器，支持先备份包列表与设置，再可逆停用预装软件并切换主题。 | 部署与运维 | 58509 |
| [Cloudflare Workers SDK](docs/workers-sdk.md#中文) | 用 Wrangler 启动本地 Cloudflare Workers 开发服务，用 Miniflare 模拟请求并测试响应。 | 部署与运维 | 4868 |
| [dcgm-exporter](docs/dcgm-exporter.md#中文) | 将 GPU 利用率和显存等遥测数据公开为 Prometheus 指标，用于跟踪训练负载。 | 部署与运维 | 1972 |
| [deepops](docs/deepops.md#中文) | 用 Ansible 为多机 GPU 训练准备 Kubernetes 或 Slurm 集群，复用部署角色和配置。 | 部署与运维 | 1504 |
| [enroot](docs/enroot.md#中文) | 导入容器镜像并启动用户态运行环境，复用训练依赖和计算工具。 | 部署与运维 | 1136 |
| [go-containerregistry](docs/go-containerregistry.md#中文) | 从容器仓库读取镜像层，将镜像导出为本地归档。 | 部署与运维 | 4201 |
| [gpu-operator](docs/gpu-operator.md#中文) | 由 Kubernetes 控制器协调 GPU 驱动、设备插件和运行时的部署。 | 部署与运维 | 3024 |
| [Helicone](docs/helicone.md#中文) | 支持云端与 Docker 自托管的 LLM 网关与可观测平台，集成多模型路由回退、请求日志、智能体会话轨迹分析、提示词版本管理及成本延迟统计。 | 部署与运维 | 6286 |
| [JumpServer](docs/jumpserver.md#中文) | 开源堡垒机与特权访问管理（PAM）平台，统一管控 SSH、RDP、Kubernetes 与数据库的身份认证、细粒度权限、会话录像与安全审计。 | 部署与运维 | 31970 |
| [k8s-device-plugin](docs/k8s-device-plugin.md#中文) | 让 Kubernetes 发现节点上的 GPU，并向容器工作负载分配设备资源。 | 部署与运维 | 3956 |
| [Langfuse](docs/langfuse.md#中文) | 支持 Docker 与 Helm 自托管的 AI 可观测平台，基于 OpenTelemetry 追踪智能体调用，并集成提示版本管理、数据集评测与成本监测。 | 部署与运维 | 37546 |
| [LangWatch](docs/langwatch.md#中文) | 集智能体轨迹观测、模拟对话测试与模型网关于一体的自托管平台，支持记录编码助手会话、诊断失败调用并配置路由、虚拟密钥与预算上限。 | 部署与运维 | 5042 |
| [libnvidia-container](docs/libnvidia-container.md#中文) | 为 Linux 容器运行时配置 NVIDIA 设备与驱动库，按需提供 GPU 计算能力。 | 部署与运维 | 1142 |
| [loongcollector](docs/loongcollector.md#中文) | 汇集应用日志、指标和追踪记录，用插件过滤并转发推理服务的运行数据。 | 部署与运维 | 2230 |
| [mountpoint-s3](docs/mountpoint-s3.md#中文) | 把 S3 存储桶挂载到本地路径，按文件读取训练数据。 | 部署与运维 | 5827 |
| [NemoClaw](docs/nemoclaw.md#中文) | 用 YAML 声明智能体沙箱、模型端点与运行策略，在部署前检查变更计划。 | 部署与运维 | 23353 |
| [Netdata Agent](docs/netdata.md#中文) | 实时主机、容器与应用监控守护进程（Netdata Agent），提供自动发现、秒级指标采样、本地时序存储、异常检测、多节点流转与告警。 | 部署与运维 | 81435 |
| [nsjail](docs/nsjail.md#中文) | 在隔离的 Linux 进程中运行任务，约束其资源和文件访问。 | 部署与运维 | 4261 |
| [nvidia-container-toolkit](docs/nvidia-container-toolkit.md#中文) | 为容器引擎接入 NVIDIA 运行时，预览 GPU 工作负载所需的配置变更。 | 部署与运维 | 4698 |
| [Omarchy](docs/omarchy.md#中文) | 面向开发与日常办公预配置的 Linux 发行版，内置平铺与传统桌面模式、终端环境、快捷键、主题切换 CLI 与默认全盘加密安装流程。 | 部署与运维 | 47063 |
| [OpenBao](docs/openbao.md#中文) | 开源机密与密钥管理服务端、HTTP API 与 CLI，提供加密存储、动态凭据签发、PKI 证书管理、加解密接口以及租约续期与撤销。 | 部署与运维 | 9049 |
| [OpenSandbox](docs/open-sandbox.md#中文) | 基于 Docker 与 Kubernetes 的自托管智能体隔离沙箱运行时，提供多语言 SDK、CLI 与 MCP 接口管理命令执行、文件与网络策略。 | 部署与运维 | 17391 |
| [OpenShell](docs/openshell.md#中文) | 在沙箱中运行 AI 智能体，用策略限定文件读写、网络请求和凭据使用，并从日志排查被拒绝的访问。 | 部署与运维 | 22863 |
| [OpenSRE](docs/opensre.md#中文) | 可自托管的开源 AI SRE 智能体 CLI（opensre ask），跨 60+ 系统自动调查 CI/CD 失败与生产告警、定位根因并推送修复建议。 | 部署与运维 | 13853 |
| [Portkey AI Gateway](docs/gateway.md#中文) | 支持 Node.js、Docker 与 Cloudflare 部署的统一模型 API 网关，提供多供应商路由、负载均衡、失败重试、后备切换与请求护栏。 | 部署与运维 | 13390 |
| [TelemetryCleaner](docs/telemetrycleaner.md#中文) | 通过 Shizuku 检查 Android 预装运营商组件，查看各空间状态与权限，并管理卸载、恢复及失败后的停用。 | 部署与运维 | 807 |
| [Triton Inference Server](docs/server.md#中文) | 支持 Docker 部署与 HTTP/gRPC 接口的多框架模型推理服务器，接入 TensorRT、PyTorch 与 ONNX 并提供动态批处理与指标监控。 | 部署与运维 | 11146 |
| [wifit3](docs/wifit3.md#中文) | 自带用户态 USB 无线驱动栈的跨平台命令行无线网络审计工具，支持多网卡抓包、实时信道扫描、接入点与客户端识别及数据包界面。 | 部署与运维 | 3593 |
| [WindowsDeveloperConfig](docs/windowsdeveloperconfig.md#中文) | 识别本机计算设备并配置对应的 PyTorch 环境，按需添加本地模型运行时。 | 部署与运维 | 3664 |
| [winget-cli](docs/winget-cli.md#中文) | 从软件源查找安装包，通过命令行安装指定 Windows 软件。 | 部署与运维 | 26782 |

</details>

<a id="included-data"></a>

<details>
<summary><strong>数据处理</strong> · 103 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [AI Berkshire](docs/ai-berkshire.md#中文) | 面向 Claude Code 与 Codex 的多视角价值投资研究技能集，覆盖上市公司深研、原始财报精读、现金流/SOTP 估值、数据交叉核对与持仓论点跟踪。 | 数据处理 | 17140 |
| [aistore](docs/aistore.md#中文) | 面向训练数据集存储对象和分片，按对象名读取文件、归档成员或指定字节范围。 | 数据处理 | 1989 |
| [AliSQL](docs/alisql.md#中文) | 给关系表中的嵌入列建立 HNSW 索引，按余弦或欧氏距离做近邻查询。 | 数据处理 | 5996 |
| [amazon-redshift-utils](docs/amazon-redshift-utils.md#中文) | 查询 Redshift 诊断视图，分析仓库运行状态与性能。 | 数据处理 | 2801 |
| [auto-ontology](docs/auto-ontology.md#中文) | 把表、字段和业务术语关联成语义图，将自然语言问题转换为 SQL 和查询结果。 | 数据处理 | 21176 |
| [automatic-graph-layout](docs/automatic-graph-layout.md#中文) | 自动计算图节点位置和边路由，生成关系图布局。 | 数据处理 | 1503 |
| [AWS Open Data Registry](docs/open-data-registry.md#中文) | 按 YAML 元数据定位开放数据集，提取访问地址与使用说明。 | 数据处理 | 1854 |
| [aws-icons-for-plantuml](docs/aws-icons-for-plantuml.md#中文) | 在 PlantUML 脚本引用 AWS 资源宏，生成可版本管理的架构图。 | 数据处理 | 1057 |
| [aws-sdk-pandas](docs/aws-sdk-pandas.md#中文) | 在 pandas 和 S3 Parquet 数据集之间读写数据，通过 Athena 执行查询。 | 数据处理 | 4128 |
| [bf-tree](docs/bf-tree.md#中文) | 嵌入并发 B 树索引，读写超过内存容量的键值数据。 | 数据处理 | 1095 |
| [brotli](docs/brotli.md#中文) | 对文件执行 Brotli 无损压缩与解压，缩小传输体积。 | 数据处理 | 15262 |
| [Chroma](docs/chroma.md#中文) | 支持本地嵌入与客户端-服务器模式的开源向量检索数据库，提供 Python 与 JS/TS SDK，支持集合管理、自动嵌入、语义召回与元数据过滤。 | 数据处理 | 29704 |
| [clarity](docs/clarity.md#中文) | 记录网页 DOM 变化，分析用户交互与页面行为。 | 数据处理 | 2832 |
| [Claude for Financial Services](docs/financial-services.md#中文) | 面向 Claude Cowork 与 Managed Agents 的金融研究与运营套件，包含分析估值技能、数据连接器、部署脚本及 Office 插件管理工具。 | 数据处理 | 41340 |
| [Claude SEO](docs/claude-seo.md#中文) | 面向 Claude Code 的网站 SEO 审查插件与 `/seo` 命令集，结合 Python 与浏览器脚本检查抓取索引、性能、Schema.org 与 AI 搜索可读性。 | 数据处理 | 30107 |
| [clusterdata](docs/clusterdata.md#中文) | 分析匿名推理集群负载，比较在线服务与离线任务的 GPU 资源分配。 | 数据处理 | 2303 |
| [communitynotes](docs/communitynotes.md#中文) | 用社区笔记、评价和贡献者记录重算笔记评分，研究不同评价如何影响排序。 | 数据处理 | 1906 |
| [Crawl4AI](docs/crawl4ai.md#中文) | 网页抓取 Python 库、CLI 与 Docker/云端 HTTP 服务，通过无头浏览器将网页转换为供 AI 检索入库的 Markdown 与结构化 JSON 数据。 | 数据处理 | 87470 |
| [cudf](docs/cudf.md#中文) | 在 GPU 上执行表格清洗与聚合，用兼容层加速现有 pandas 脚本。 | 数据处理 | 9847 |
| [cudf-spark](docs/cudf-spark.md#中文) | 将受支持的 Spark SQL 操作交给 GPU，批量处理模型训练前的结构化数据。 | 数据处理 | 1026 |
| [cuml](docs/cuml.md#中文) | 在 GPU 上用 DBSCAN 对特征样本聚类，读取每个样本的簇标签。 | 数据处理 | 5346 |
| [cuopt](docs/cuopt.md#中文) | 定义变量、约束和目标函数，求解线性或混合整数优化问题并读取结果。 | 数据处理 | 1227 |
| [Curator](docs/curator.md#中文) | 将语料加载、过滤、去重与写出组合成可重复运行的模型训练数据处理流程。 | 数据处理 | 1979 |
| [DALI](docs/dali.md#中文) | 将图像解码、裁剪和归一化串成训练数据管线，按批输出图像张量与标签。 | 数据处理 | 5817 |
| [data-formulator](docs/data-formulator.md#中文) | 用自然语言描述分析目标，转换表格并生成可交互图表。 | 数据处理 | 17854 |
| [DataDesigner](docs/datadesigner.md#中文) | 定义合成数据的列、采样方式与模型生成规则，预览记录并检查结构。 | 数据处理 | 2491 |
| [Datasets](docs/datasets.md#中文) | 基于 Apache Arrow 的 Hugging Face Python 数据集库（datasets），支持本地/远程加载、多进程缓存映射及流式读取多模态与轨迹数据。 | 数据处理 | 22151 |
| [DataX](docs/datax.md#中文) | 按作业配置在异构数据源间批量搬运记录，为训练与分析准备数据表。 | 数据处理 | 17432 |
| [deequ](docs/deequ.md#中文) | 在 Spark 数据集上声明完整性与唯一性约束，输出质量检查结果。 | 数据处理 | 3675 |
| [diagram-as-code](docs/diagram-as-code.md#中文) | 把 YAML 基础设施定义渲染成 AWS 架构图，导出 PNG 图片。 | 数据处理 | 1602 |
| [differential-privacy](docs/differential-privacy.md#中文) | 对表格执行带差分隐私的聚合查询，输出加噪统计量。 | 数据处理 | 3387 |
| [DiskANN](docs/diskann.md#中文) | 将向量索引嵌入存储系统，执行可过滤的近邻查询。 | 数据处理 | 1990 |
| [earth2studio](docs/earth2studio.md#中文) | 读取气象初值并逐步运行天气预测模型，将预报场写入 Zarr 并绘制气温图。 | 数据处理 | 1303 |
| [earthengine-api](docs/earthengine-api.md#中文) | 在云端筛选遥感影像，按区域计算地理统计结果。 | 数据处理 | 3524 |
| [Elasticsearch](docs/elasticsearch.md#中文) | 分布式搜索分析引擎与向量数据库，提供 REST API 与 Docker 本地部署，支持全文检索、向量相似度查询、日志指标分析及 RAG 检索后端。 | 数据处理 | 79257 |
| [Faiss](docs/faiss.md#中文) | 面向稠密向量相似度检索与聚类的 C++ 库与 Python SDK，支持精确检索、近似索引、向量量化压缩及 CPU/GPU 加速。 | 数据处理 | 41767 |
| [FASTER](docs/faster.md#中文) | 在应用中嵌入并发键值缓存和持久日志，按键读取状态。 | 数据处理 | 6638 |
| [fhir-server](docs/fhir-server.md#中文) | 用标准 FHIR 接口导入并查询结构化健康数据，为数据处理流程提供统一格式。 | 数据处理 | 1408 |
| [FiftyOne](docs/fiftyone.md#中文) | 面向视觉数据集管理的 Python SDK 与可视化应用（fo.launch_app()），支持本地图片视频筛选、抽帧片段视图、CLIP 相似度检索与模型评估。 | 数据处理 | 11315 |
| [Firecrawl](docs/firecrawl.md#中文) | 支持托管与自部署的网页搜索、整站抓取与解析 API（含多语言 SDK），为 AI 输出干净的 Markdown、结构化 JSON 与网页截图。 | 数据处理 | 202520 |
| [flint-chart](docs/flint-chart.md#中文) | 让智能体用结构化描述指定图表，渲染可交互的数据视图。 | 数据处理 | 4676 |
| [garnet](docs/garnet.md#中文) | 通过 RESP 客户端访问远程缓存，读写键值并管理分片。 | 数据处理 | 12149 |
| [gctoolkit](docs/gctoolkit.md#中文) | 解析 JVM 垃圾回收日志，提取回收事件与停顿指标。 | 数据处理 | 1296 |
| [GlobalMLBuildingFootprints](docs/globalmlbuildingfootprints.md#中文) | 按区域读取卫星影像提取的建筑轮廓，分析覆盖范围与高度估计。 | 数据处理 | 2056 |
| [Google Research (ScaNN)](docs/google-research.md#中文) | 复用 Google Research 的 ScaNN 模块，为大规模向量集合执行相似度检索。 | 数据处理 | 39964 |
| [googlesql](docs/googlesql.md#中文) | 解析并检查 SQL 语句，在本地交互界面测试查询。 | 数据处理 | 2653 |
| [havenask](docs/havenask.md#中文) | 把 Markdown 和 PDF 文档转换为检索索引，用问答接口返回回答和来源文件。 | 数据处理 | 1851 |
| [Hiring Without Whiteboards](docs/hiring-without-whiteboards.md#中文) | 按地点和面试方式查找采用结对编程、带回完成的编程作业等实践考核的公司和团队。 | 数据处理 | 54967 |
| [LanceDB](docs/lancedb.md#中文) | 基于 Lance 列式格式的嵌入式向量与多模态数据库（含 Python/TS/Rust SDK），支持向量检索、全文搜索、SQL 查询与数据版本管理。 | 数据处理 | 11913 |
| [langextract](docs/langextract.md#中文) | 用抽取示例引导语言模型，将非结构化文本转成可回溯原文的记录。 | 数据处理 | 40139 |
| [leveldb](docs/leveldb.md#中文) | 将有序键值存入嵌入式数据库，按键读取或删除数据。 | 数据处理 | 39645 |
| [librealsense](docs/librealsense.md#中文) | 面向 RealSense 深度相机的跨平台 C++/Python SDK（pyrealsense2），支持彩色与深度流采集、相机标定读取及三维视觉感知。 | 数据处理 | 9152 |
| [magika](docs/magika.md#中文) | 用机器学习判断文件内容类型，为数据导入选择解析器。 | 数据处理 | 19161 |
| [mangle](docs/mangle.md#中文) | 用逻辑规则连接多源事实，通过递归查询推导关系。 | 数据处理 | 3007 |
| [MarS](docs/mars.md#中文) | 模拟金融订单序列，用统计报告检查市场风格化事实。 | 数据处理 | 1909 |
| [meridian](docs/meridian.md#中文) | 拟合媒体组合模型，估算营销渠道贡献并比较预算方案。 | 数据处理 | 2318 |
| [Milvus](docs/milvus.md#中文) | 开源向量数据库（支持本地 Lite、单机与分布式部署及 PyMilvus SDK），提供稠密/稀疏向量索引、标量元数据过滤与 RAG 混合检索。 | 数据处理 | 46677 |
| [MMKV](docs/mmkv.md#中文) | 在移动应用中按键保存用户偏好与工具状态，以对应类型读取数据。 | 数据处理 | 18784 |
| [msphpsql](docs/msphpsql.md#中文) | 通过 PHP 驱动查询 SQL Server，把结果集交给应用处理。 | 数据处理 | 1894 |
| [mssql-jdbc](docs/mssql-jdbc.md#中文) | 通过 JDBC 从 Java 连接 SQL Server，执行查询并读取结果集。 | 数据处理 | 1139 |
| [msticpy](docs/msticpy.md#中文) | 在笔记本中查询安全日志，关联和可视化异常事件。 | 数据处理 | 2021 |
| [NeMo-Retriever](docs/nemo-retriever.md#中文) | 将 PDF 内容和元数据提取为分块表格，也能逐页导出 Markdown 供检索。 | 数据处理 | 3157 |
| [Ontology-Playground](docs/ontology-playground.md#中文) | 用图形界面学习本体建模，检查实体与关系构成的图。 | 数据处理 | 3218 |
| [open-location-code](docs/open-location-code.md#中文) | 将经纬度编码成 Plus Code，解码得到位置区域。 | 数据处理 | 4383 |
| [Open3D](docs/open3d.md#中文) | 开源 C++ 与 Python 三维数据处理库（open3d），支持点云读写、体素降采样、表面法线估计、多视角点云配准、三维表面重建与网格可视化。 | 数据处理 | 14409 |
| [OpenCV](docs/opencv.md#中文) | 通用 C++ 与 Python（cv2）计算机视觉基础库，支持图像与视频帧处理、棋盘格/ChArUco 相机内参标定、镜头畸变校正及视觉模型前处理。 | 数据处理 | 92247 |
| [OpenSEO](docs/open-seo.md#中文) | 支持 Docker 与 Cloudflare 部署的自托管 SEO 与网站审计工作台，内置 MCP 服务供智能体查询关键词、排名与外链数据。 | 数据处理 | 27897 |
| [or-tools](docs/or-tools.md#中文) | 把排程约束写成整数变量和关系，用 CP-SAT 求可行解。 | 数据处理 | 16962 |
| [osv.dev](docs/osv-dev.md#中文) | 读取 OSV 公告数据集，按软件包和版本整理受影响依赖。 | 数据处理 | 3186 |
| [PowerBI-JavaScript](docs/powerbi-javascript.md#中文) | 把 Power BI 报表嵌入网页，通过 JavaScript 管理交互。 | 数据处理 | 1140 |
| [Qdrant](docs/qdrant.md#中文) | 提供 REST/gRPC 接口与 Docker 部署的向量搜索引擎，支持稠密、稀疏与多向量混合检索及 JSON 条件过滤。 | 数据处理 | 35603 |
| [Qlib](docs/qlib.md#中文) | 从量化行情数据构建因子，训练预测模型并回测策略。 | 数据处理 | 51730 |
| [raft](docs/raft.md#中文) | 在 GPU 上生成带标签的聚类样本，用矩阵视图交给距离计算组件。 | 数据处理 | 1061 |
| [Resource Radar (Freebie Radar)](docs/freebie-radar.md#中文) | 资源雷达汇总 RSS、GitHub 和社区帖子，用规则和可选的 AI 审核去重、分类和评分，供机器人拉取或推送到 Telegram。 | 数据处理 | 6575 |
| [s2geometry](docs/s2geometry.md#中文) | 在球面上建立空间索引，执行地理区域与位置查询。 | 数据处理 | 2762 |
| [samples](docs/samples.md#中文) | 提供 X API v2 多语言示例，可按搜索条件提取近期帖子作为文本分析输入。 | 数据处理 | 3215 |
| [SandDance](docs/sanddance.md#中文) | 将表格记录映射到可视化标记，交互筛选并比较数据分组。 | 数据处理 | 7171 |
| [SearchCLI](docs/searchcli.md#中文) | 从 JSONL 样本推断数据集结构，配置火山引擎搜索与推荐应用并检查服务状态。 | 数据处理 | 1203 |
| [Sentence Transformers](docs/sentence-transformers.md#中文) | 基于 PyTorch 与 Transformers 的 Python 库，用于推理和微调稠密、稀疏、多向量嵌入模型及 Cross-Encoder 重排序模型。 | 数据处理 | 19289 |
| [sirchmunk](docs/sirchmunk.md#中文) | 用自然语言查询本地源码与文档，返回附带出处的回答和检索记录。 | 数据处理 | 1398 |
| [snappy](docs/snappy.md#中文) | 在原生程序中快速压缩和还原字节块，降低数据流传输开销。 | 数据处理 | 6639 |
| [SPTAG](docs/sptag.md#中文) | 为高维向量构建近似最近邻索引，查询相似记录。 | 数据处理 | 5025 |
| [sql-server-samples](docs/sql-server-samples.md#中文) | 加载示例业务数据库，练习关系查询和分析报表。 | 数据处理 | 11343 |
| [Supabase](docs/supabase.md#中文) | 用 PostgreSQL 搭建应用后端，为网站提供登录、文件存储、实时订阅和自动生成的 API。 | 数据处理 | 116668 |
| [tensorstore](docs/tensorstore.md#中文) | 读写分块多维数组，按切片加载大规模模型和科学数据。 | 数据处理 | 1557 |
| [textfsm](docs/textfsm.md#中文) | 通过状态机模板解析半结构化命令输出，生成表格记录。 | 数据处理 | 1263 |
| [tf-quant-finance](docs/tf-quant-finance.md#中文) | 用张量计算模拟金融过程，批量计算衍生品定价结果。 | 数据处理 | 5725 |
| [The Well](docs/the-well.md#中文) | 提供 PyTorch WellDataset 接口、Hugging Face 流式加载、参考模型与多步预测评估指标的物理时空模拟数据集与基准库。 | 数据处理 | 4577 |
| [timesketch](docs/timesketch.md#中文) | 导入事件记录并建立共享时间线，在笔记本中核对时间顺序。 | 数据处理 | 3499 |
| [TradingAgents](docs/tradingagents.md#中文) | 提供 CLI 与 Python 接口的多智能体金融投研框架，组合基本面、情绪与技术分析师、多空辩论、风控评估及按日期回测。 | 数据处理 | 122872 |
| [TradingAgents-CN](docs/tradingagents-cn.md#中文) | 面向 A 股的多智能体研究辅助系统，社区版提供研究、筛选、课程和模拟交易；应用层采用专有许可。 | 数据处理 | 32957 |
| [Umami](docs/umami.md#中文) | 统计网站访问来源、页面浏览和自定义事件，分析用户从访问到转化的路径。 | 数据处理 | 41149 |
| [Unity Catalog](docs/unitycatalog.md#中文) | 开放的多模态数据与 AI 治理目录，兼容 Hive/Iceberg 接口并提供 bin/uc CLI 与 MCP 端点，供智能体检索受权限治理的业务上下文。 | 数据处理 | 4075 |
| [Vibe Research](docs/vibe-research.md#中文) | 提供本地网页、CLI 与 MCP 接口的 A 股/美股/港股投研工作台，整合自选持仓、公司与产业研究、PDF/Word 研报问答和历史回测。 | 数据处理 | 3720 |
| [Vibe-Trading](docs/vibe-trading.md#中文) | 提供网页对话、CLI、REST API 与 MCP 的个人交易智能体，驱动行情图表、因子与滑点回测、模拟盘/影子账户及多智能体投研。 | 数据处理 | 42541 |
| [wcdb](docs/wcdb.md#中文) | 将移动应用对象映射到 SQLite 表，用 WINQ 按字段条件检索本地记录。 | 数据处理 | 11680 |
| [Weaviate](docs/weaviate.md#中文) | 支持 Docker 与 Kubernetes 部署的混合向量数据库，结合向量检索、关键词过滤、内置模型向量化、重排序与多租户生成式检索。 | 数据处理 | 16952 |
| [WeMM-Embedding](docs/wemm-embedding.md#中文) | 将文字、图片、视频和音频映射到共享向量空间，以余弦相似度检索相关内容。 | 数据处理 | 2004 |
| [woff2](docs/woff2.md#中文) | 在字体文件和 WOFF2 之间转换，为网页准备压缩资源。 | 数据处理 | 1837 |
| [Workout Guide](docs/workout-guide.md#中文) | 包含 302 个动作的可视化资料与 npm 数据包，提供分帧插画、类型化查询、搜索和静态画廊，适合构建运动内容界面。 | 数据处理 | 1440 |
| [World Monitor](docs/worldmonitor.md#中文) | 实时信息与数据聚合仪表盘，提供 MCP 服务器、REST API、CLI 和多语言 SDK，供智能体与脚本查询持续更新的多源数据流。 | 数据处理 | 92392 |
| [zopfli](docs/zopfli.md#中文) | 为静态资源执行压缩，选择 deflate、gzip 或 zlib 格式。 | 数据处理 | 3627 |
| [zvec](docs/zvec.md#中文) | 在进程内创建向量集合，写入文档嵌入并检索相似记录。 | 数据处理 | 16377 |

</details>

<a id="included-terminal"></a>

<details>
<summary><strong>终端与 Shell</strong> · 9 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [ccusage](docs/ccusage.md#中文) | 命令行读取 Claude Code、Codex 等智能体的本地使用记录，按天、周、月或会话汇总令牌用量与估算费用，输出表格或 JSON。 | 终端与 Shell | 20100 |
| [coreutils](docs/coreutils.md#中文) | 在 Windows 安装常用文本和文件命令，通过管理器控制命令别名。 | 终端与 Shell | 5474 |
| [Ghostty](docs/ghostty.md#中文) | 采用原生界面与 GPU 渲染的 macOS/Linux 终端模拟器，支持标签分屏、现代终端协议、AppleScript 及 libghostty 嵌入库。 | 终端与 Shell | 64125 |
| [inshellisense](docs/inshellisense.md#中文) | 在终端解析当前命令，补全子命令与参数。 | 终端与 Shell | 10823 |
| [ipatool](docs/ipatool.md#中文) | 跨平台命令行工具与 MCP 服务，支持搜索 App Store、查询已购应用与历史版本，并下载账号有权获取的 iOS IPA 或 macOS PKG 包。 | 终端与 Shell | 12352 |
| [node-pty](docs/node-pty.md#中文) | 在 Node.js 程序中启动伪终端，收发交互式进程的输入输出。 | 终端与 Shell | 2076 |
| [terminal](docs/terminal.md#中文) | 在多标签终端组织开发环境，同时查看命令输出和智能体任务日志。 | 终端与 Shell | 105793 |
| [terminal-mac](docs/terminal-mac.md#中文) | 为电脑操作 Agent 启动独立 macOS 虚拟机，把画面流式显示在终端，并提供输入控制接口。 | 终端与 Shell | 2795 |
| [WSL](docs/wsl.md#中文) | 在 Windows 上安装 Linux 子系统，为命令行开发和构建提供 Linux 环境。 | 终端与 Shell | 34762 |

</details>

<a id="included-knowledge"></a>

<details>
<summary><strong>知识与学习</strong> · 55 项</summary>

| 项目 | 用途 | 分类 | Star |
| --- | --- | --- | ---: |
| [accelerated-computing-hub](docs/accelerated-computing-hub.md#中文) | 通过可执行笔记本学习 GPU 编程，从数组和内核入门到模拟二维伊辛模型。 | 知识与学习 | 2358 |
| [ADK Documentation](docs/adk-docs.md#中文) | 跟随 ADK 快速入门创建 Python 智能体，测试模拟工具调用。 | 知识与学习 | 1576 |
| [agent-academy](docs/agent-academy.md#中文) | 跟随分阶段课程配置 Copilot Studio 智能体，测试对话任务。 | 知识与学习 | 3884 |
| [agentcore-samples](docs/agentcore-samples.md#中文) | 跟随客服智能体样例配置 AgentCore，练习部署和会话调用。 | 知识与学习 | 3610 |
| [AI Agent Engineering Book](docs/ai-agent-book.md#中文) | 开源《AI Agent 工程实践书》在线教材、电子书、分章 Python 实验与 22 个配套技能包，系统覆盖上下文、记忆、工具调用、评测与持续改进。 | 知识与学习 | 58306 |
| [AI Engineering from Scratch](docs/ai-engineering-from-scratch.md#中文) | 包含 542 节课与 20 个阶段的开源 AI 工程课程，提供在线阅读站、编码代理导师技能（npx skills add）、交互实验及带本地评分器的实战项目。 | 知识与学习 | 82505 |
| [ai-agents-for-beginners](docs/ai-agents-for-beginners.md#中文) | 按课程接入模型与工具，构建能规划并执行任务的智能体。 | 知识与学习 | 84455 |
| [AI-For-Beginners](docs/ai-for-beginners.md#中文) | 通过入门练习理解神经网络，比较训练和推理结果。 | 知识与学习 | 72337 |
| [amazon-sagemaker-examples](docs/amazon-sagemaker-examples.md#中文) | 通过笔记本练习 SageMaker 训练与部署，检查模型和推理端点。 | 知识与学习 | 11042 |
| [aws-graviton-getting-started](docs/aws-graviton-getting-started.md#中文) | 按语言检查 Arm64 迁移条件，比较 Graviton 上的构建与性能结果。 | 知识与学习 | 1073 |
| [Claude Cookbooks](docs/claude-cookbooks.md#中文) | Claude Cookbooks 用 Python 和 Jupyter 笔记本演示 Claude API 的工具调用、分类、检索增强生成（RAG）、摘要和图表解读，提供从输入样本到模型回答的代码示例。 | 知识与学习 | 57013 |
| [code-with-engineering-playbook](docs/code-with-engineering-playbook.md#中文) | 按机器学习工程手册检查实验与交付条件，形成模型上线前的核对清单。 | 知识与学习 | 2772 |
| [codeworld](docs/codeworld.md#中文) | 用 Haskell 编程绘制图形，通过交互练习学习函数式编程。 | 知识与学习 | 1275 |
| [Companion-Space](docs/companion-space.md#中文) | Apache-2.0 开源的本地一对一 AI 交互白板伴学与 FSRS 间隔复习软件（伴学空间），支持拖入书页图片/PDF/PPT 划句开讲、定位概念误解、出题双重核验及接入本地 CLI 订阅或 Ollama。 | 知识与学习 | 1005 |
| [comprehensive-rust](docs/comprehensive-rust.md#中文) | 通过课程练习 Rust 类型与所有权，编译代码验证借用规则。 | 知识与学习 | 33792 |
| [cuda-samples](docs/cuda-samples.md#中文) | 构建和批量测试 CUDA 教学程序，学习内核执行、内存访问和并行计算。 | 知识与学习 | 9885 |
| [CUDALibrarySamples](docs/cudalibrarysamples.md#中文) | 用小矩阵示例学习 cuBLAS 通用矩阵乘法，核对输入布局与输出值。 | 知识与学习 | 2585 |
| [Data-Science-For-Beginners](docs/data-science-for-beginners.md#中文) | 在数据科学课程中清洗样本，分析字段分布并制作图表。 | 知识与学习 | 38523 |
| [dgx-spark-playbooks](docs/dgx-spark-playbooks.md#中文) | 按 DGX Spark 操作指南运行数据分析笔记本，对比 pandas 和 GPU 加速的处理流程。 | 知识与学习 | 1569 |
| [Earthworm](docs/earthworm.md#中文) | 围绕整句打字、翻译默写与主动回忆设计的 AGPL-3.0 开源英语学习全栈 Web 应用，提供 pnpm 前后端单仓、句子课程包数据库导入脚本与基于 Docker Compose（PostgreSQL/Redis/Logto）的自托管部署。 | 知识与学习 | 11388 |
| [edgeai-for-beginners](docs/edgeai-for-beginners.md#中文) | 学习在边缘设备运行小型语言模型，检查本地推理结果。 | 知识与学习 | 1987 |
| [formal-conjectures](docs/formal-conjectures.md#中文) | 构建形式化数学猜想集合，校验 Lean 命题的类型。 | 知识与学习 | 1591 |
| [formal-papers](docs/formal-papers.md#中文) | 复用研究论文的形式化定义，检查机器验证结果和公理依赖。 | 知识与学习 | 1735 |
| [Game-Anything](docs/game-anything.md#中文) | 面向编程智能体的教育游戏开发技能与 ga CLI，将领域知识编码为可游玩的浏览器游戏，并提供 Python/JS 智能体训练与竞技评测环境。 | 知识与学习 | 4276 |
| [Gemini API Cookbook](docs/cookbook.md#中文) | 复用 Gemini API 笔记本，从示例请求学习生成模型调用。 | 知识与学习 | 18351 |
| [generative-ai-for-beginners](docs/generative-ai-for-beginners.md#中文) | 从提示设计入门，按课程示例构建生成式 AI 应用。 | 知识与学习 | 126267 |
| [Generative-AI-for-beginners-dotnet](docs/generative-ai-for-beginners-dotnet.md#中文) | 在 .NET 课程中接入本地模型，编写生成式对话应用。 | 知识与学习 | 3364 |
| [generative-ai-with-javascript](docs/generative-ai-with-javascript.md#中文) | 通过 JavaScript 练习配置模型服务，开发生成式应用。 | 知识与学习 | 1309 |
| [Hanzi Writer](docs/hanzi-writer.md#中文) | 支持简体字与繁体字的 MIT 开源汉字笔顺动画与交互式描红测验 JavaScript/TypeScript 库，提供 ESM/CJS 模块与类型声明，便于在识字卡片与电子字帖网页中嵌入笔顺演示与练习。 | 知识与学习 | 5116 |
| [Human Atlas](docs/human-atlas.md#中文) | 基于 BodyParts3D 数据的浏览器交互式三维人体解剖图谱（支持 Node.js 本地运行），可按解剖系统检索、旋转、单项隔离与展开查看人体结构。 | 知识与学习 | 4571 |
| [IoT-For-Beginners](docs/iot-for-beginners.md#中文) | 沿农产品供应链练习物联网开发，读取传感器并控制执行器。 | 知识与学习 | 17263 |
| [Kolibri](docs/kolibri.md#中文) | 支持完全离线运行的开源教学与学习平台（PyPI/Docker/多平台安装包），内置课堂教练辅导、设备内容管理与 EPUB 电子读物阅读插件。 | 知识与学习 | 1226 |
| [Llama Tutor](docs/llamatutor.md#中文) | 基于 Next.js、Together AI（Llama 3.1 70B）与 Exa 实时网页检索构建的 AI 私人导师 Web 应用，支持网页正文提取与流式 Markdown 个性化问答辅导。 | 知识与学习 | 2056 |
| [Many PPT Skills](docs/many-ppt-skills.md#中文) | 面向智能体的 AI 幻灯片技能登记册与 Python 查询脚本，按可编辑性、讲稿备注、模板与交付格式对比筛选 HTML/PPTX 演示工具。 | 知识与学习 | 81 |
| [mcp-for-beginners](docs/mcp-for-beginners.md#中文) | 实现 MCP 服务端和客户端，通过 Inspector 检查工具发现与调用。 | 知识与学习 | 17972 |
| [ML-For-Beginners](docs/ml-for-beginners.md#中文) | 用样例表格学习经典机器学习，训练并评估回归模型。 | 知识与学习 | 93128 |
| [Oppia](docs/oppia.md#中文) | Oppia 让教师在网页中把题目、答案规则和反馈编成可分享的互动课程。学生在分数等数学练习中提交答案，按回答获得提示并进入相应的下一步。 | 知识与学习 | 7090 |
| [PageLM](docs/pagelm.md#中文) | 受 NotebookLM 启发的开源 AI 学习与教育平台（Node.js/React/LangChain），支持接入本地 Ollama 或云端大模型将 PDF、Word、Markdown 与视频字幕转化为交互式测验、闪卡、笔记、辩论练习与语音播客。 | 知识与学习 | 2098 |
| [PhiCookBook](docs/phicookbook.md#中文) | 通过 Phi 小模型教程配置本地推理，对照示例生成对话回复。 | 知识与学习 | 3917 |
| [小马错题本 (PonyNote)](docs/wrong-notebook.md#中文) | 支持 Docker、NAS、桌面与 Android 自托管的 MIT 开源 AI 错题本，提供拍照识题解析、有声分步 SVG 动画讲题、举一反三变式训练、艾宾浩斯复习与组卷打印导出。 | 知识与学习 | 1145 |
| [PowerApps-Samples](docs/powerapps-samples.md#中文) | 用购物意图数据学习 AI Builder 预测流程，根据访问行为预测是否购买。 | 知识与学习 | 2017 |
| [Project NOMAD](docs/project-nomad.md#中文) | 基于 Docker 编排的离线优先知识、教育与本地 AI 服务器（Apache-2.0），在浏览器控制台中整合 Ollama/OpenAI 兼容本地大模型与 Qdrant RAG 文档问答、Kiwix 离线维基百科、Kolibri 可汗学院课程及 ProtoMaps 离线地图。 | 知识与学习 | 46374 |
| [Qwerty Learner](docs/qwerty-learner.md#中文) | 在浏览器中选择课本词典或导入英语词表，跟着发音练习单词听写和拼写。Qwerty Learner 会记录错词，按记忆情况安排复习，并支持导出错词表。 | 知识与学习 | 24376 |
| [RustTraining](docs/rusttraining.md#中文) | 从源码构建 Rust 培训教材，练习所有权和类型系统。 | 知识与学习 | 15218 |
| [Scientific Agent Skills](docs/scientific-agent-skills.md#中文) | 兼容 Agent Skills 规范的科学计算技能集合，附带 Python 工具脚本、科研数据库检索与结构化数据分析流程。 | 知识与学习 | 57421 |
| [Security-101](docs/security-101.md#中文) | 用图书馆案例练习访问控制，评估 AI 助手如何处理私有记录。 | 知识与学习 | 7188 |
| [trt-samples-for-hackathon-cn](docs/trt-samples-for-hackathon-cn.md#中文) | 用等价的 Python 和 C++ 示例学习构建 TensorRT 网络、分配缓冲区与执行推理。 | 知识与学习 | 1679 |
| [TypeScript-Website](docs/typescript-website.md#中文) | 在交互式编辑器中试验 TypeScript 语法，查看编译结果。 | 知识与学习 | 2575 |
| [TypeWords](docs/typewords.md#中文) | 在 TypeWords 网页端导入课文做逐句英语听写，也可跟打或对照双语译文背诵。单词练习会统计拼写错误，自动把错词收入错词本。 | 知识与学习 | 12852 |
| [vscode-docs](docs/vscode-docs.md#中文) | 学习为 VS Code 任务选择模型与工具，审阅智能体生成的跨文件改动。 | 知识与学习 | 6727 |
| [Web-Dev-For-Beginners](docs/web-dev-for-beginners.md#中文) | 练习页面布局与事件处理，构建可交互的植物箱网页。 | 知识与学习 | 97372 |
| [WeSmartFlow](docs/wesmartflow.md#中文) | 将学习问题转成互动讲解、复习卡片和二维或三维教学视频。 | 知识与学习 | 1068 |
| [WhatTheHack](docs/whatthehack.md#中文) | 通过挑战式教材组织 Azure OpenAI 实践，按验收条件构建生成式应用。 | 知识与学习 | 1913 |
| [WindowsAppSDK-Samples](docs/windowsappsdk-samples.md#中文) | 复用 Windows ML 样例执行本地 ONNX 推理，比较硬件加速路径。 | 知识与学习 | 1041 |
| [WinUI-Gallery](docs/winui-gallery.md#中文) | 从结构化清单查找 WinUI 控件示例，预览效果并复用实现。 | 知识与学习 | 3809 |

</details>

[返回分类导航](#categories)

<a id="contributing"></a>

## 新增或更新词条

在 `docs/<项目名>.md` 中维护一份双语词条，写明仓库、AI 任务用途、功能、环境要求、使用限制、入门方式和来源，并记录 Star 快照、近期维护活动与评估日期。同步更新两份目录，保持用途、分类与 Star 快照一致。

提交前运行以下离线检查（Python 3.10+，仅使用标准库）：

```bash
python3 scripts/check_catalog.py
python3 -m unittest discover -s tests
```

检查覆盖目录与词条的一致性、本地链接及证据结构。AI 任务用途、活动来源、Star 数据及外链可用性仍需人工核对。GitHub Actions 会运行相同检查。

| 位置 | 内容 |
| --- | --- |
| [README.md](README.md) / [README.zh-CN.md](README.zh-CN.md) | 英文（默认）与简体中文说明和目录 |
| [docs/](docs/) | 每个项目一份双语词条 |
| [assets/readme/](assets/readme/) | 首页插图 |

## 许可证

本仓库采用 [Apache License 2.0](LICENSE)。各工具保留自己的许可证，具体范围见词条与上游条款。

[返回顶部](#ai-station) · [分类浏览](#categories) · [English](README.md)
