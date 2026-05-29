# Day3：半导体情报系统事件本体与预警分级体系

生成日期：2026-05-28

## 0. 结论先行

Day3 的最合理交付不是“只做一个分类表”，而是一个能被采集 Agent、分类 Agent、影响分析 Agent、预警 Agent 和报告 Agent 共同使用的 **事件本体 + 分级规则 + 证据约束 + 信息可得性矩阵 + 知识图谱种子层**。

本包已经包含：

- `schema/event_ontology.yaml`：事件本体、实体类型、关系类型、事件类型。
- `schema/severity_rules.yaml`：S0-S3 打分公式、阈值、硬规则、降级/升级规则。
- `data/information_access_matrix.csv`：信息可获得难度与付费依赖评估。
- `data/public_source_priority_matrix.csv`：公开源优先级矩阵。
- `data/seed_nodes.csv` / `data/seed_edges.csv` / `data/semiconductor_seed_graph.graphml`：本地 GraphRAG/知识图谱种子。
- `data/event_examples.jsonl`：三条事件样例。
- `skills/`：两个可安装 skill。

---

## 1. 事件对象定义

每条事件必须落到如下 JSON 结构：

```json
{
  "event_id": "2026-05-28-NVDA-BIS-H200",
  "timestamp_utc": "2026-05-28T00:00:00Z",
  "title": "BIS调整高端AI芯片对华出口许可规则",
  "event_type": "policy_legal",
  "subtype": "export_control",
  "entities": ["BIS", "Nvidia", "AMD", "China", "H200"],
  "segments": ["AI accelerator", "export control"],
  "facts": [],
  "claims": [],
  "source_refs": [],
  "impact_paths": [],
  "severity_score": 0,
  "severity": "S0/S1/S2/S3",
  "confidence_score": 0,
  "confidence": "High/Medium/Low",
  "information_access": "Easy/Medium/Hard/PaidOnly/Private",
  "public_verifiability": "official_url/public_multi_source/paid_only/private",
  "next_checkpoints": [],
  "citations": [],
  "status": "confirmed/preliminary/weak_signal/needs_crosscheck"
}
```

---

## 2. 事件分类体系

一级事件建议保留 12 类：市场需求、供应产能、价格库存、技术路线、财务经营、政策法律、地缘贸易、自然/运营风险、投融资/并购、舆情/社交弱信号、人才/组织、安全/合规。

关键设计：

1. **事件类别负责“发生了什么”。**
2. **供应链节点负责“影响哪里”。**
3. **影响路径负责“如何传导”。**
4. **分级规则负责“多急、多大、多可信”。**

完整定义见 `schema/event_ontology.yaml`。

---

## 3. S0-S3 预警分级

| 等级 | 含义 | 典型触发 | 推送要求 |
|---|---|---|---|
| S0 | 重大突发/系统性风险/政策硬约束/关键供应中断 | 出口禁令、实体清单、核心fab停产、HBM/CoWoS关键供应中断、台积电/三星/ASML/Nvidia级别突发 | 15分钟内快讯 + 人工审核 |
| S1 | 重要行业事件，可能影响核心公司、价格、产能、订单或政策边界 | 财报指引大幅变化、价格显著波动、关键扩产、出口许可变化、核心客户CapEx变化 | 1小时内快讯或专题草稿 |
| S2 | 常规重要事件，纳入日报 | 新品发布、一般合作、行业会议、非核心公司扩产、弱信号已初步验证 | 日报 |
| S3 | 背景资料/趋势文章/知识库更新 | 访谈、科普、行业背景、单一弱信号 | 周报/知识库 |

---

## 4. 分级依据与公式

### 4.1 严重度公式

```text
severity_score =
0.22*market_or_capacity_impact
+ 0.18*supply_chain_centrality
+ 0.16*event_type_base_risk
+ 0.12*entity_importance
+ 0.10*source_confidence
+ 0.08*novelty
+ 0.08*time_urgency
+ 0.06*public_verifiability
```

阈值：S0 ≥ 85；S1 = 70–84；S2 = 45–69；S3 < 45。

### 4.2 置信度公式

```text
confidence_score =
0.35*source_confidence
+ 0.20*source_independence
+ 0.15*evidence_specificity
+ 0.15*public_verifiability
+ 0.10*historical_source_accuracy
+ 0.05*recency
```

**严重度和置信度分开计算。** 高影响但低置信的事件进入人工核验，不应自动发布确定性结论。

---

## 5. 硬规则

- 官方最终政策/监管文件影响 AI 芯片、先进设备、关键材料、核心公司：最低 S1；若立即改变出货/市场准入：S0。
- 核心 fab、存储、先进封装、关键材料已证实停产/火灾/地震/停电/网络攻击：最低 S1；全球瓶颈产能明显受影响：S0。
- 社交/匿名/论坛源未经官方或两家可靠媒体验证：最高 S2。
- 仅付费报告且无公开交叉验证：最高 S1，并标记“付费源待公开验证”。
- 单一低可信来源：最高 S3。
- S0/S1 必须输出二阶影响与下一步验证信号，否则降级为“待分析”。

---

## 6. 信息可得性策略

### 6.1 优先使用公开源

公开源优先级：

1. 官方政策/监管/公司 IR/交易所公告。
2. 行业协会公开数据。
3. 一线新闻与专业产业媒体。
4. 中文产业媒体。
5. 社交、招聘、论坛弱信号。

### 6.2 付费数据的替代路径

| 难获取信息 | 付费源常见入口 | 公开替代指标 |
|---|---|---|
| HBM/DRAM/NAND 合约价 | TrendForce/Omdia/Gartner | 存储厂财报 ASP/毛利/库存表述、公开现货报价、客户采购表述 |
| CoWoS 实际产能 | DigiTimes/SemiAnalysis/券商调研 | TSMC CapEx、月营收、设备/基板供应商扩产、招聘、法说会问答 |
| 设备订单客户分布 | Bloomberg/券商/产业链调研 | ASML/AMAT/Lam/KLA/TEL bookings/backlog、客户CapEx、出口许可文件 |
| 先进制程良率 | TechInsights/供应链调研 | 公司量产节点表述、客户新品发布时间、毛利率、缺陷/延迟公开信号 |
| 客户真实订单 | 私有渠道/券商 | 财报 backlog、长协公告、月营收、供应商同步扩产 |

---

## 7. 是否构建知识图谱 / GraphRAG？

建议：**现在构建元信息图谱 + 种子图谱，不急于构建完整本地 GraphRAG 语料索引。**

理由：

- Day3 的核心是本体与规则，先把结构固定。
- 还缺 Day2 完整 150+ source registry 的真实 URL、抓取频率、字段映射和历史事件语料。
- 完整 GraphRAG 需要语料切分、实体/关系抽取、community summary、向量索引、评估集，否则容易变成漂亮但不可控的图。

本包已构建：

- 半导体供应链/公司/技术/政策/来源/事件类型的 seed graph。
- CSV、JSON、GraphML、Neo4j Cypher bootstrap。
- 后续可在 Codex 中用 skill 把它升级为 Neo4j + LightRAG / Microsoft GraphRAG。

---

## 8. 最佳实践吸收

从金融/量化/投资 agent 与 GraphRAG SOTA 总结出的原则：

1. **不要让 LLM 直接决定预警等级。** LLM 抽取事实与建议分数，规则引擎最终判级。
2. **多 agent 分工应围绕产出链条，而不是炫技。** 采集、去重、实体识别、分类、影响分析、事实核查即可。
3. **把数据源、事件、影响路径和报告全部可追溯化。** 没 citation 的 fact 不进报告。
4. **GraphRAG 的价值在跨文档、多跳、影响链推理。** 对半导体最适合用来回答“某政策影响哪些供应链节点和公司”。
5. **S0/S1 保留 human-in-the-loop。** 这类事件影响大，自动化系统应先给结论草案和证据包。

---

## 9. Day4 可直接衔接

Day4 系统架构可按 6 个核心 Agent 实现：

```text
Source Collector -> Dedup/Cluster -> Entity/Event Classifier -> Impact Analyzer -> Alert Scorer -> QA/Report Agent
```

其中 Alert Scorer 读取 `severity_rules.yaml`，Impact Analyzer 读取 `seed_graph`，QA/Report Agent 使用 `prompts/fact_check_prompt.md`。
