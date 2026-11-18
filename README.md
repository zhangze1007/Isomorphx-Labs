# UMDAC Datathon 2026 — Team Repository

> 私有仓库：队友分析材料 + 四个交付包（审计 / 分析扩展 / 验证 / 商业洞察），供 **dashboard** 和 **slide** 制作时快速定位到正确的数字和文件。
> **数据集为合成数据（fictitious payment data）**——仓库里所有统计量描述的是数据生成器的行为，不是真实 SWIFT 网络统计。

**版本：** v1.0 · 2026-11-18 · 组装自各包发布时的快照（zip 原件见 `99_archives/`）

---

## 🚀 30 秒导航（按角色）

| 你是 | 先读这一份 | 然后 | 数据/文件 |
|---|---|---|---|
| **Cheryl（Power BI）** | `05_business_insights/06_POWER_BI_INSIGHT_HANDOVER.md` | `05_business_insights/04_BUSINESS_INSIGHT_MATRIX.xlsx` → `VISUALISATION_PLAN` 表 | `03_analysis_extension/evidence/` 里的 12 个 PBI CSV |
| **Shelley（Slides）** | `05_business_insights/05_SLIDE_CONTENT_HANDOVER.md` | `04_validation_and_outline/UMDAC_Datathon2026_Preliminary_Slide_Outline.md`（S01–S17 结构） | 数字出处：`04_validation/VALIDATION_REPORT_N01_N07.md` |
| **Yee Syuen（分析/验证）** | `01_teammate_analysis/README.md` | `05_business_insights/02_FINDING_BY_FINDING_ASSESSMENT.md` §6（N08–N10 待验证） | `04_validation/validation_evidence/` |
| **全队 / Lead** | `00_official_brief/`（赛制原文） | `05_business_insights/01_EXECUTIVE_SUMMARY.md`（总体结论） | — |

---

## 🎯 7 条核心洞察（I1–I7）索引

| # | 洞察 | 关键数字（已验证） | Slide | PBI feed（`03_analysis_extension/evidence/`） | 详述位置 |
|---|---|---|---|---|---|
| **I1** | 极值尾部就是异常人群 | 88% top-100 带标签 [80.2–93.0]；≥$100M 带标签 54.18%（162/299）；FF ≥$100k（1,118 行）= 全部金额的 18.0% | S11 | `D4_top100_amounts.csv`, `D4_log_amount_histogram.csv` | `02` §4.2 |
| **I2** | CEO 诈骗是唯一大额诈骗类型 | 中位数 $20,602.13 = 5.6250× 基线；CI [$14,529, $29,018]，n=945 | S10 | `D1_anomaly_mw_effect.csv` | `02` §4.4 |
| **I3** | Romance 是小额（**不是**高频） | 中位数 $109.45 = 0.0299× [97.02, 127.01]，n=2,476；4.95 行/账户 vs 基线 25.57 | S10 | `D1_anomaly_amount_profile.csv` | `02` §4.3 |
| **I4** | 关系网：无中心节点，强关系复用 | HHI 0.0020/0.0027；1,293,631 对；93.3% 行在重复对中（中位 ≈ 7 行/对） | S13 | `D3_pairs_top20_count.csv`, `D3_bic_concentration_summary.csv` | `02` §4.7 |
| **I5** | 类型不是捷径 | 标签×类型 V=0.0032（实际可忽略关联）vs 类型×参与方 V=0.7071 | S15 | `D1_type_anomaly_contingency.csv` | `02` §4.1 |
| **I6** | 复杂度有代价：时长阶梯 | 140→505 s（1–4 跳）；3 跳异常率 0.215% vs 0.071%（z=3.53, p=0.0004）；4–6 跳不可估计 | S08 | `D1_gap_extra_profile.csv` | `02` §4.5 |
| **I7** | 可信度框架：规则链闭合 | 5 个读取器 → 10,000,000 行；FX 规则 Σ预测=Σ实际=12,045,967，0 例外；验证 59/62 PASS | S01/S04/S06 | 无（叙事） | `02` §5 + `04` |

> 路径约定：`02` = `05_business_insights/02_FINDING_BY_FINDING_ASSESSMENT.md`；`04` = `04_validation_and_outline/`；`05` = `05_business_insights/05_SLIDE_CONTENT_HANDOVER.md`。

---

## 📁 目录地图

```
00_official_brief/            赛制原文：Handbook / Judging Criteria / Rules / Submission Format / Case Study
01_teammate_analysis/         队友 R 分析线（Yee Syuen）：handover_package、最早版 a_DATATHON、分类分析 docx
02_audit_package/             审计包：修订后的规则重构 dossier、CHANGELOG、27 个证据 CSV、SQL、图表、MANIFEST
03_analysis_extension/        分析扩展包：FINDINGS_SUMMARY.xlsx（19 findings）、D1–D5 证据 CSV、fig13–19
04_validation_and_outline/    验证包：VALIDATION_REPORT（v12, 59/62 PASS）、17 页 Slide Outline、validation_evidence
05_business_insights/         商业洞察包：01 执行摘要 / 02 逐条评估 / 03 外部研究 / 04 矩阵 xlsx / 05 幻灯片交接 / 06 PBI 交接
99_archives/                  以上各包的原始 zip（byte-identical 快照，含队友 handover_package.zip / a_DATATHON.zip）
```

---

## ⚠️ 证据纪律（写进 slide / dashboard 之前必读）

1. **状态章**：每个数字必须带状态——
   `AUDIT-VERIFIED`（审计包 F 系列）· `VERIFIED`（v12 验证）· `PARTIALLY VERIFIED — 用修正措辞`（N01/N03/N05）· `DESCRIPTIVE — awaiting validation`（N08–N10）。
2. **五条强制措辞**（见 `05_business_insights/05_SLIDE_CONTENT_HANDOVER.md` §0）：
   - N01 "practically negligible association"，**不写** "independent"；
   - N03 "small-amount"，**不写** "high-frequency"（4.95 < 25.57 行/账户）；
   - N05 "association"，**不写** "driver"；4–6 跳标 "not estimable"；
   - N06 周末差异 **not significant**（z=1.84, p=0.067）；
   - N07 "reuse is the norm"，不写 "dominant hub"。
3. **合成数据声明**：所有图表/页面脚注注明 "synthetic dataset — not real SWIFT statistics"。
4. **原始 CSV 不入库**（4.6 GB）：向主办方获取；SHA-256 `86762A76473BF7FFEDE73BF794274E94663A84CC9254E5923578DBF4300D8363`；`1,048,575` 是 Excel 行上限，不是数据行数（数据 10,000,000 行）。
5. **数字口径优先级**：`04_validation`（v12 验证）> `03_analysis_extension`（v11 findings）> `01_teammate_analysis`（R 线并行佐证）> 任何叙述稿。基线中位数统一 **$3,661.90**。
6. **外部引用**：只用 `05_business_insights/03_REAL_WORLD_RESEARCH.md` 里 SRC-01…SRC-11（均已核验）；UNV 候选一律不引。

---

## 🔁 复现入口

| 内容 | 入口 |
|---|---|
| 审计证据 | `02_audit_package/MANIFEST.md` |
| 分析扩展（v11） | `03_analysis_extension/build/` + `FINDINGS_SUMMARY.xlsx` |
| 验证（v12） | `04_validation_and_outline/build/v12_validate.py` / `v12b_tie_diagnostic.py` |
| 队友 R 线 | `01_teammate_analysis/README.md`（R 4.6.0 + data.table） |

---

## 📌 仓库管理约定

- 新增文件请放对应编号目录；共享结论先进 `05_business_insights/`，不要散落在根目录。
- 提交信息格式：`[区域] 简述`（如 `[dashboard] add bic concentration page`）。
- 改动已发布的数字前，先同步 `04_validation/VALIDATION_REPORT_N01_N07.md`——避免 slide/dashboard 口径漂移。
- 大文件（原始 CSV、RDS、DuckDB）永不提交（`.gitignore` 已覆盖）。
