## AI 辅助行业资讯分析系统搭建过程记录：以芯片半导体为例（[English Version](#english-version)）

> 本仓库 `c-narcissus/ai-industry-intelligence-build-log` 记录的是一个人与 AI 在 7 天内协作搭建“行业资讯分析系统 Demo”的全过程。芯片半导体只是示例行业，本项目重点展示的是 **系统搭建过程、任务拆解方法、Prompt 迭代、工作流设计、阶段性产出和复盘记录**，而不是发布可直接使用的半导体行业研究结论。

![Day 1 全球半导体全产业链关系图（AI 生成）](<Day_1 半导体世界观建立_记录/DAY 1全球半导体全产业链关系图(简明版)_AI生成.png>)

![Day 2 信息源雷达图（AI 生成）](<Day_2 构建半导体实时情报源与采集底座_记录/Day 2 信息源雷达图(高实时版)_ai生成.png>)

## 项目定位

本项目是一个 **过程记录型 Demo / PoC / 学习样例**。

它试图回答的问题不是“AI 能不能直接做出一份可靠的半导体行业报告”，而是：

> 如果一个人想快速搭建一个行业资讯分析系统，能否借助 AI，在 7 天内完成从任务规划、行业地图、信息源、采集底座、事件分类、预警规则、多智能体工作流到报告模板的完整 Demo 搭建过程？

因此，本仓库展示的重点是：

- 如何与 AI 一起定义问题；
- 如何把一个复杂行业拆成可分析的系统；
- 如何逐步搭建行业资讯采集和分析流程；
- 如何设计 Prompt、Agent、数据结构和报告模板；
- 如何保留完整过程记录，便于复盘和迁移到其他行业。

---

## 这个仓库是什么

本仓库主要包含：

- 7 天内与 AI 协作的完整过程记录；
- 每日任务目标、关键讨论和阶段性产出；
- 半导体行业产业地图、信息源矩阵、采集底座和事件分类样例；
- 多智能体工作流、Prompt 模板和数据结构设计；
- 部分 PPT、图表、Markdown、表格和示例报告；

换句话说，仓库的主角不是“AI 生成的内容”，而是：

> **人与 AI 如何一步步搭建一个行业分析系统 Demo。**

---

## 这个仓库不是什么

本仓库不是：

- 半导体行业研究报告；
- 投资分析报告；
- 商业咨询报告；
- 法律、政策或技术建议；
- 可直接部署的生产级系统；
- 权威行业数据库；
- AI 自动生成内容准确性的证明。

仓库中的行业资料、公司信息、产业链判断、事件分析、预测判断和报告样例，均属于 **Demo 材料**，仅用于展示系统搭建方法和工作流。勿用于其他用途。

---

## 免责声明

> 本项目仅用于展示 AI 辅助行业分析系统搭建过程。芯片半导体内容仅为案例素材，正确性、完整性和实时性未经专业核验，不构成投资、商业、法律、政策或技术建议，请勿用于任何实际决策或其他用途。

---

## 7 天任务总览

本项目采用 **Day 0 + Day 1–Day 7** 的记录方式。

- **Day 0**：项目定位和 Demo 规划，是准备阶段；
- **Day 1–Day 7**：正式的 7 天执行记录；
- 每一天都保留完整 AI 对话、关键决策、产出文件和复盘说明。

| 阶段 | 主题 | 核心问题 | 主要产出 |
|---|---|---|---|
| Day 0 | Demo 任务规划与 GitHub 定位 | 这个项目到底展示什么？ | 项目定位、免责声明、仓库叙事、7 天路线 |
| Day 1 | 建立半导体产业地图与行业世界观 | 行业是什么？产业链如何运转？ | 产业链地图、术语表、核心公司清单、PPT 草稿 |
| Day 2 | 构建半导体实时资讯源与采集底座 | 最新信息从哪里来？如何持续采集？ | Source Registry、信息源分层、采集字段、实时性策略 |
| Day 3 | 建立事件分类、实体体系与预警规则 | 什么信息重要？如何判断优先级？ | 事件 Taxonomy、实体字段、S0–S3 规则、评分模型 |
| Day 4 | 设计多智能体分析工作流与 Prompt 体系 | 系统如何分工分析？ | Agent 架构、数据流、Prompt 模板、人工审核流程 |
| Day 5（待完成） | 搭建最小可运行 MVP 流程 | 如何跑通采集—分类—分析—报告链路？ | MVP 流程、样例事件库、轻量自动化方案、测试样例 |
| Day 6（待完成） | 建立报告模板、展示材料与复用组件 | 如何把分析结果变成可展示产出？ | 快讯/日报/周报/专题模板、PPT 样例、可复用 Prompt/Skill |
| Day 7（待完成） | 汇总 GitHub 仓库、复盘与迁移路线 | 如何把过程整理成公开示范项目？ | README、目录结构、产出索引、局限性说明、30/90 天路线图 |

---

## 已归档产出索引

当前仓库已登记 **Day 0–Day 4** 五个文件夹中的产出和 ChatGPT 交互记录。除非另有说明，下列文件均为 **AI 辅助生成 / ChatGPT 交互生成的 Demo 材料**，内容 **未经专业核验**，仅用于展示搭建过程、提示词迭代和阶段性产出形态。

| 阶段 | 文件夹 | 文件 | 内容标注 |
|---|---|---|---|
| Day 0 | `Day_0 demo任务规划_记录` | `Day0 chatgpt交互记录.mp4` | ChatGPT 交互录屏；`process-record`；`demo-only` |
| Day 0 | `Day_0 demo任务规划_记录` | `半导体行业分析师思维方式_AI生成.pdf` | AI 生成演示资料；`ai-generated`；`unverified`；`demo-only` |
| Day 0 | `Day_0 demo任务规划_记录` | `industry-analyst-thinking-skill-v1.zip` | AI 辅助生成的 Skill / 方法包样例；`ai-generated`；`sample-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `DAY1 chatgpt交互记录.mp4` | ChatGPT 交互录屏；`process-record`；`demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `DAY 1全球半导体全产业链关系图(简明版)_AI生成.png` | AI 生成图示；`ai-generated`；`unverified`；`demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `半导体世界观_小白速懂_AI生成.pdf` | AI 生成演示资料；`ai-generated`；`unverified`；`demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `中国大陆半导体产业链图谱_AI生成.pdf` | AI 生成演示资料；`ai-generated`；`unverified`；`demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `industry_day1_worldview_builder_skill.zip` | AI 辅助生成的 Skill / 方法包样例；`ai-generated`；`sample-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `DAY2 chatgpt交互记录.mp4` | ChatGPT 交互录屏；`process-record`；`demo-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `Day 2 信息源雷达图(高实时版)_ai生成.png` | AI 生成图示；`ai-generated`；`unverified`；`demo-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `cross_industry_day2_intelligence_builder_skill.zip` | AI 辅助生成的跨行业资讯源 Skill / 方法包样例；`ai-generated`；`sample-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `Cross-Industry Day2 Intelligence Builder Skill 使用方法举例_AI生成.txt` | AI 生成使用方法示例；`ai-generated`；`sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `Day3_事件本体与预警分级体系_半导体情报系统_AI生成.md` | AI 生成事件本体与预警分级说明；`ai-generated`；`unverified`；`demo-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `industry-event-ontology-alerting/SKILL.md` | AI 辅助生成的通用行业事件本体 Skill；`ai-generated`；`sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `industry-event-ontology-alerting/scripts/score_event.py` | AI 辅助生成的事件评分脚本样例；`ai-generated`；`sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/SKILL.md` | AI 辅助生成的半导体事件本体 Skill；`ai-generated`；`sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/scripts/score_event.py` | AI 辅助生成的半导体事件评分脚本样例；`ai-generated`；`sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/references/event_ontology.yaml` | AI 辅助生成的事件本体配置样例；`ai-generated`；`sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/references/severity_rules.yaml` | AI 辅助生成的预警分级规则样例；`ai-generated`；`sample-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `DAY4_chatgpt交互记录.mp4` | ChatGPT 交互录屏；`process-record`；`demo-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `Agent_MultiAgent_SOTA_半导体资讯系统_AI生成.pdf` | AI 生成多智能体与 SOTA 说明资料；`ai-generated`；`unverified`；`demo-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `semiconductor-intel-codex-builder.zip` | AI 辅助生成的 Codex Builder Skill / 方法包样例；`ai-generated`；`sample-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `semiconductor-intel-codex-builder skill使用方法举例_AI生成.txt` | AI 生成使用方法示例；`ai-generated`；`sample-only` |

## 核心方法论

本项目希望展示的不是“AI 替代行业分析师”，而是：

> **AI 可以帮助人类更快地定义问题、搭建框架、生成草稿、发现遗漏，并将零散信息整理成可复盘、可迭代的行业分析流程。**

核心流程如下：

```text
任务定义
  ↓
行业地图
  ↓
信息源与采集底座
  ↓
事件分类与预警规则
  ↓
多智能体分析工作流
  ↓
MVP 原型链路
  ↓
报告模板与展示材料
  ↓
人工审核
  ↓
复盘与迁移
```

---

## 人工审核原则

本项目强调：AI 输出必须经过人工审核。

---

## License

本项目仅用于学习、研究和方法展示。  
本项目遵循 MIT-0。

---

## 再次说明

本仓库展示的是：

> **一个 AI 辅助行业资讯分析系统 Demo 的搭建过程。**

它不是半导体行业结论库，也不是可直接用于实际决策的系统，勿要将其用于其他用途。

请将本项目视为一个学习记录、方法演示和原型搭建样例。

---

## English Version

> This repository, `c-narcissus/ai-industry-intelligence-build-log`, records the process of a human and AI collaboratively building an “industry information analysis system Demo” over 7 days. The semiconductor industry is used only as a sample domain. The focus of this project is the build process, task decomposition, prompt iteration, workflow design, staged outputs, and process records, not verified semiconductor industry conclusions.

![Day 1 Global Semiconductor Value Chain Map, AI-generated](<Day_1 半导体世界观建立_记录/DAY 1全球半导体全产业链关系图(简明版)_AI生成.png>)

![Day 2 Information Source Radar Chart, AI-generated](<Day_2 构建半导体实时情报源与采集底座_记录/Day 2 信息源雷达图(高实时版)_ai生成.png>)

## Project Positioning

This project is a **process-record Demo / PoC / learning sample**.

It does not try to answer whether AI can directly produce a reliable semiconductor industry report. Instead, it asks:

> If one person wants to quickly build an industry information analysis system, can AI help complete a full Demo workflow in 7 days, from task planning, industry mapping, source discovery, collection foundations, event classification, alert rules, multi-agent workflows, to report templates?

This repository mainly demonstrates:

- how to define the problem together with AI;
- how to decompose a complex industry into analyzable systems;
- how to gradually build an industry information collection and analysis workflow;
- how to design prompts, agents, data structures, and report templates;
- how to preserve process records for review and transfer to other industries.

## What This Repository Is

This repository mainly contains:

- process records of 7 days of collaboration with AI;
- daily goals, key discussions, and staged outputs;
- sample semiconductor industry maps, information source matrices, collection foundations, and event classification materials;
- multi-agent workflow designs, prompt templates, and data structure designs;
- selected PPT, charts, Markdown files, tables, and sample materials.

The main subject of the repository is not “AI-generated content”, but:

> **How a human and AI step by step build an industry analysis system Demo.**

## What This Repository Is Not

This repository is not:

- a semiconductor industry research report;
- an investment analysis report;
- a commercial consulting report;
- legal, policy, or technical advice;
- a production-ready deployable system;
- an authoritative industry database;
- proof that AI-generated content is accurate.

Industry materials, company information, value-chain judgments, event analysis, forecasts, and sample reports in this repository are all **Demo materials**. They are only used to demonstrate system-building methods and workflows. Do not use them for any other purpose.

## Disclaimer

> This project is only for demonstrating the process of building an AI-assisted industry analysis system. Semiconductor-related content is only case material. Its accuracy, completeness, and timeliness have not been professionally verified. It does not constitute investment, business, legal, policy, or technical advice. Do not use it for real decisions or any other purpose.

## 7-Day Task Overview

This project uses a **Day 0 + Day 1-Day 7** record structure.

- **Day 0**: project positioning and Demo planning;
- **Day 1-Day 7**: formal 7-day execution records;
- each day preserves AI conversations, key decisions, output files, and review notes.

| Stage | Topic | Core Question | Main Outputs |
|---|---|---|---|
| Day 0 | Demo task planning and GitHub positioning | What does this project actually demonstrate? | Project positioning, disclaimer, repository narrative, 7-day roadmap |
| Day 1 | Build semiconductor industry map and worldview | What is the industry? How does the value chain work? | Industry chain map, glossary, core company list, PPT draft |
| Day 2 | Build real-time semiconductor information sources and collection foundation | Where does current information come from? How can it be collected continuously? | Source Registry, source layering, collection fields, timeliness strategy |
| Day 3 | Build event taxonomy, entity system, and alert rules | What information matters? How should priority be judged? | Event taxonomy, entity fields, S0-S3 rules, scoring model |
| Day 4 | Design multi-agent analysis workflow and prompt system | How should the system divide analytical work? | Agent architecture, data flow, prompt templates, human review flow |
| Day 5 (To Do) | Build a minimal runnable MVP workflow | How can collection, classification, analysis, and reporting be connected? | MVP workflow, sample event library, lightweight automation, test samples |
| Day 6 (To Do) | Build report templates, presentation materials, and reusable components | How can analysis results become presentable outputs? | Flash/daily/weekly/topic templates, PPT samples, reusable prompts/skills |
| Day 7 (To Do) | Package the GitHub repository, review, and migration path | How can the process be organized as a public demo project? | README, directory structure, output index, limitations, 30/90-day roadmap |

## Archived Output Index

The current repository has registered outputs and ChatGPT interaction records from **Day 0-Day 4**. Unless otherwise noted, the following files are **AI-assisted / ChatGPT-generated Demo materials**. They are **professionally unverified** and are only used to show the build process, prompt iteration, and staged output forms.

| Stage | Folder | File | Content Marking |
|---|---|---|---|
| Day 0 | `Day_0 demo任务规划_记录` | `Day0 chatgpt交互记录.mp4` | ChatGPT interaction recording; `process-record`; `demo-only` |
| Day 0 | `Day_0 demo任务规划_记录` | `半导体行业分析师思维方式_AI生成.pdf` | AI-generated demo material; `ai-generated`; `unverified`; `demo-only` |
| Day 0 | `Day_0 demo任务规划_记录` | `industry-analyst-thinking-skill-v1.zip` | AI-assisted skill / method package sample; `ai-generated`; `sample-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `DAY1 chatgpt交互记录.mp4` | ChatGPT interaction recording; `process-record`; `demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `DAY 1全球半导体全产业链关系图(简明版)_AI生成.png` | AI-generated chart; `ai-generated`; `unverified`; `demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `半导体世界观_小白速懂_AI生成.pdf` | AI-generated demo material; `ai-generated`; `unverified`; `demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `中国大陆半导体产业链图谱_AI生成.pdf` | AI-generated demo material; `ai-generated`; `unverified`; `demo-only` |
| Day 1 | `Day_1 半导体世界观建立_记录` | `industry_day1_worldview_builder_skill.zip` | AI-assisted skill / method package sample; `ai-generated`; `sample-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `DAY2 chatgpt交互记录.mp4` | ChatGPT interaction recording; `process-record`; `demo-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `Day 2 信息源雷达图(高实时版)_ai生成.png` | AI-generated chart; `ai-generated`; `unverified`; `demo-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `cross_industry_day2_intelligence_builder_skill.zip` | AI-assisted cross-industry information source skill / method package sample; `ai-generated`; `sample-only` |
| Day 2 | `Day_2 构建半导体实时情报源与采集底座_记录` | `Cross-Industry Day2 Intelligence Builder Skill 使用方法举例_AI生成.txt` | AI-generated usage example; `ai-generated`; `sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `Day3_事件本体与预警分级体系_半导体情报系统_AI生成.md` | AI-generated event ontology and alerting notes; `ai-generated`; `unverified`; `demo-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `industry-event-ontology-alerting/SKILL.md` | AI-assisted general industry event ontology skill; `ai-generated`; `sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `industry-event-ontology-alerting/scripts/score_event.py` | AI-assisted event scoring script sample; `ai-generated`; `sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/SKILL.md` | AI-assisted semiconductor event ontology skill; `ai-generated`; `sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/scripts/score_event.py` | AI-assisted semiconductor event scoring script sample; `ai-generated`; `sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/references/event_ontology.yaml` | AI-assisted event ontology config sample; `ai-generated`; `sample-only` |
| Day 3 | `Day_3 设计事件本体与预警分级体系` | `semiconductor-event-ontology-alerting/references/severity_rules.yaml` | AI-assisted alert severity rules sample; `ai-generated`; `sample-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `DAY4_chatgpt交互记录.mp4` | ChatGPT interaction recording; `process-record`; `demo-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `Agent_MultiAgent_SOTA_半导体资讯系统_AI生成.pdf` | AI-generated multi-agent and SOTA notes; `ai-generated`; `unverified`; `demo-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `semiconductor-intel-codex-builder.zip` | AI-assisted Codex Builder skill / method package sample; `ai-generated`; `sample-only` |
| Day 4 | `Day_4 设计多智能体系统架构` | `semiconductor-intel-codex-builder skill使用方法举例_AI生成.txt` | AI-generated usage example; `ai-generated`; `sample-only` |

## Core Methodology

This project does not claim that AI replaces industry analysts. Instead, it demonstrates that:

> **AI can help humans define problems faster, build frameworks, draft materials, discover omissions, and organize fragmented information into a reviewable and iterative industry analysis workflow.**

Core workflow:

```text
Task definition
  ↓
Industry map
  ↓
Information sources and collection foundation
  ↓
Event taxonomy and alert rules
  ↓
Multi-agent analysis workflow
  ↓
MVP prototype pipeline
  ↓
Report templates and presentation materials
  ↓
Human review
  ↓
Review and migration
```

## Human Review Principle

This project emphasizes that AI output must be reviewed by humans.

## License

This project is only for learning, research, and method demonstration.  
This project follows MIT-0.

## Final Note

This repository demonstrates:

> **The build process of an AI-assisted industry information analysis system Demo.**

It is not a semiconductor industry conclusion base, nor is it a system that can be directly used for real decisions. Do not use it for any other purpose.

Please treat this project as a learning record, method demonstration, and prototype-building sample.
