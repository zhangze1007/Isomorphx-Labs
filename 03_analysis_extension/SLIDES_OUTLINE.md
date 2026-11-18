# UMDAC Datathon 2026 — Deck Outline v1

**叙事线：数据可信度 → 分类结构 → 异常画像 → 时间与网络 → 风险行动**
建议主线 15 页 ≈ 12 分钟 + 备份页应对 Q&A。图表引用：fig01–12 = 审计包，fig13–19 = Analysis Extension。
每页格式：**核心信息（一句话 takeaway）→ 要点 → exhibit → 主讲**。

---

## Act 0 · 开场（2 页，1.5 min）

### S01 · 标题页
- 标题建议："**10,000,000 笔交易，一条完整的规则链** — UMDAC Datathon 2026 SWIFT 数据分析"
- 团队 + 三个岗位一行带过（BA / Data Engineer / Data Analyst）
- 主讲：组长开场

### S02 · 一页讲完整个故事（elevator slide）
- takeaway："我们把一份 4.6 GB 的原始数据变成了：可复现的规则重构 + 19 条 findings + 实时 dashboard"
- 三段式：①数据可信（哈希验证）②结构可解释（规则闭合）③风险可行动（异常画像）
- exhibit：三列图标式排版（✓ 数据 / ⚙ 规则 / ⚠ 风险）
- 主讲：BA。这页是评委的第一印象，其余 13 页都是它的展开

---

## Act 1 · 数据可信度（2 页，2 min）

### S03 · 数据与完整性 — "同一个文件，五个独立读取器"
- takeaway：10,000,000 行数据（+1 表头），SHA-256 `86762A76…` 三重验证，全队文件逐字节一致
- 要点：五个读取器同答 10M（DuckDB / pandas / Polars / csv 模块 / 派生库）；4,952,194,328 字节物理证据；**附一句温和提示：任何工具直接看行数都可能骗你（Excel 行上限 1,048,576、物理换行 8,380 万）**——不点名任何人
- exhibit：五读取器对照表（MANIFEST/Stage-2 报告可导）
- 主讲：Data Engineer（顺便展示复现脚本）

### S04 · 分析窗口与统计口径 — "93 天，但 April 只有 1 天"
- takeaway：窗口 = 2023-04-30 → 2023-07-31（93 天）；April 贡献 1 天 6,161 行；月度对比必须归一化
- 要点：Sat 434,935 / Sun 683,541；**统计口径声明：n=10M 下 p 值无信息量，全篇报效应量 + 95% CI**（评委加分点）
- exhibit：fig09/fig10（月归一化）+ 一行口径说明
- 主讲：BA

---

## Act 2 · 分类与规则结构（4 页，3.5 min）

### S05 · 交易分类 — "类型与参与者数几乎是一把锁"
- takeaway：Direct 63.2% / Indirect 32.6% / Covered 4.2%；类型 ↔ 参与者数 Cramér's V = 0.71
- 要点：6,323,280 Direct 全部恰好 2 参与者；party combo 占比 56.04/15.15/6.11/22.71%
- exhibit：fig11 + D1_type_participants_contingency 摘要
- 主讲：Data Analyst（她之前做的 Transaction Classification 文档直接升级）

### S06 · 货币与 FX — "转换规则完全闭合"
- takeaway：重构的 FX 规则 Σ预测 = Σ观测 = 12,045,967，0 例外；NR 平局用字母序（AUD）确定性化解
- 要点：228 行 home-currency map；NA→NAD n=2,677 的 pandas 坑（keep_default_na=False）作为 governance 案例
- exhibit：fig01（fx confusion heatmap）+ R11 摘要表
- 主讲：BA

### S07 · 路径与路由 — "被隐藏的跳数，其实完全可恢复"
- takeaway：767,204 条 gapped 路径上，'...' 标记数 == 隐藏跳数（0 例外，恒等式）
- 要点：endpoint mismatch 4.99%（498,399 / 499,265），其中 95.17% 跨国；path 终点缺失 99.59%
- exhibit：fig12 + fig19
- 主讲：Data Engineer

### S08 · 时长画像 — "中位数 56 秒，但尾巴到 6 小时"
- takeaway：min 2 s（2,098 行）→ max 21,649 s；p95 = 3,403 s；bootstrap CI [55, 57]
- 要点：R13 duration ladder（type×participants 中位数网格）；隐藏跳数 1→4 跳时长 140→505 s（路径复杂度驱动时长）
- exhibit：fig02/fig03 + fig19 右轴
- 主讲：Data Analyst

---

## Act 3 · 异常画像（4 页，3.5 min）— 全 deck 最高潮

### S09 · 异常全景 — "0.07% 有标签，99.93% 是空白"
- takeaway：7,006 行带标签（6 类：Romance 2,476 / FatFinger 1,940 / CEO 945 / Duplicate 679 / AcctReplace 649 / Recall 317）
- 要点：fig05（rate per 100k）；A1 romance multiplicity buckets；A2 twin keys
- exhibit：fig05 + 标签构成表
- 主讲：Data Analyst

### S10 · 类型独立性 — "按交易类型筛异常是死路"
- takeaway：异常 × 交易类型 Cramér's V = **0.0032**（n=10M）——骗局均匀分布在 Direct/Indirect/Covered
- 要点：列联表热图；对比 S05 的 V=0.71 形成"结构维度 vs 风险维度"的反差叙事
- exhibit：D1_type_anomaly_contingency
- 主讲：BA

### S11 · 金额画像 — "不同骗局需要不同的探照灯"
- takeaway：**FatFinger 中位数 71×（≈$260k）；CEO 5.6×；Romance 0.03×（≈$109）**
- 要点：MW 秩效应（z = +36 / +17.6 / −54.6）；高频小额 vs 低频大额两种监测视角
- exhibit：**fig15（本 deck 最佳单图）** + D1_anomaly_amount_profile
- 主讲：BA

### S12 · 尾部即风险 — "最大的 100 笔，88 笔是 FatFinger"
- takeaway：Top-100 金额 88% 带标签（CI 80.2–93.0%）；≥$100k 的 fat-finger 行（1,118 笔）占**全部支付价值 18.0%**
- 要点：skew 1,108 / kurtosis 1.45M / max $15.66B / p99 $1.22M；dashboard 一律中位数+对数轴
- exhibit：fig16 + fig06 + TOP100_AMOUNTS 表截图
- 主讲：BA

---

## Act 4 · 时间与网络（2 页，1.5 min）

### S13 · 时间模式 — "周末只有 1/3 的量，但异常率略升（不显著）"
- takeaway：峰值日 2023-06-23（220,212 行）；周末日均 41k vs 工作日 135k；周日 > 周六
- 要点：周末异常率 0.0744% vs 工作日 0.0695%，CI 重叠 → 诚实标注" suggestive, ns"；小时×星期热图给 dashboard
- exhibit：fig14 + fig13
- 主讲：Data Analyst

### S14 · 网络结构 — "没有枢纽，但关系高度重复"
- takeaway：8,392/8,266 个 BIC，HHI 0.002（碎片化）但 Gini 0.86–0.88；**1,293,631 个交易对，93.3% 的行来自重复对**
- 要点：账户不对称 391,132 发送 vs 2,590,877 接收（6.6×）——少数重复付款方、海量一次性收款方
- exhibit：fig17 + fig18 + D3_top_accounts
- 主讲：Data Engineer

---

## Act 5 · 行动与收尾（3 页，2 min）

### S15 · 风险启示（BA 落点）
- 四条建议：①监测分型——FatFinger 看大额、Romance 看高频小额、CEO 看中大额 ②价值风险用分位数/CI 而非均值 ③重复交易对做关系白名单/黑名单 ④数据治理：大 CSV 禁经 Excel、pandas 读 NA 国家码需 keep_default_na=False
- exhibit：四象限卡片排版
- 主讲：BA

### S16 · Dashboard 演示页
- takeaway："findings 全部可交互复现"
- 要点：现场过 3 个视图（日量+异常率、hour×dow 热图、Top pairs）；数据源 = PBI_FEED 12 张聚合小表
- exhibit：dashboard 截图/现场切换
- 主讲：Data Analyst（dashboard 负责人）

### S17 · 局限与下一步
- 要点：99.93% 无标签（半监督/规则扩展是自然延伸）；合成数据特征（_FAKE_ 前缀账户）；April 单日效应；p 值政策重申
- 收尾一句："**规则链闭合、证据可复现、结论可行动**"
- 主讲：组长

---

## 备份页（放 deck 末尾，Q&A 用）
- B1 统计附录：MW 效应表 + Wilson/Bootstrap CI（STATS_ANNEX sheet）
- B2 Top-100 金额表（TOP100_AMOUNTS）
- B3 覆盖矩阵：7 领域 × 已有/新增/开放（COVERAGE_MATRIX）——展示工作完整性
- B4 复现步骤：audit SQL 包 + v11 build 脚本
- B5 1,048,575 事件的技术复盘（若评委问数据完整性细节，五读取器表在此）

---

## 10 分钟压缩版（若限时）
S02 → S03 → S05 → S06 → S11 → S12 → S15 → S16（8 页，其余略过）

## 分工小结
| 角色 | 主讲页 |
|---|---|
| 组长（开场/收尾） | S01, S17 |
| BA（你） | S02, S04, S06, S10–S12, S15 |
| Data Engineer | S03, S07, S14 |
| Data Analyst | S05, S08, S09, S13, S16 |

> 制作提示：S02/S11/S12/S15 是评委记忆点，视觉投入集中在这四页；数字一律带 CI；每页右下角放证据文件名小字（可复现的信任感）。
