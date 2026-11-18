# 01 — 队友分析线（R / data.table 技术验证）

> 这条线的作用是**独立佐证**：用 R 从原始 CSV 重建结构、跑统计检验，验证「路径 / 参与方 / 转换 / 时长」这些字段站不站得住。
> 它**不是** dashboard 或 slide 的数字来源。对外数字一律用 `04_validation_and_outline/` 的 v12 验证值。

---

## 📂 目录内容

| 路径 | 是什么 | 状态 |
|---|---|---|
| `handover_package/` | **主交付**。4 个 R 脚本 + 10 个验证 CSV + 14 个 EDA CSV + 4 个统计 CSV + 文档（`documentation/`） | 完整，34/34 文件 |
| `a_DATATHON/` | **最早版**单脚本产出的 15 个计数 CSV（转换数、参与方数、重复行、最长交易…） | 历史存档，数字与主交付有差异（见下） |
| `Transaction_Classification_Analysis.docx` | 交易类型 × 参与方结构 × 时长 × 金额的描述性分析文档 | 参考 |
| `loose_originals/column_map.csv` | 与 `handover_package/documentation/column_map.csv` 不同版本，唯一未去重的散件 | 参考 |

`handover_package/` 细分：

```
scripts/            01_load_and_map.R → 02_data_validation.R → 03_exploratory_analysis.R → 04_statistical_testing.R
scripts/archive/    01_load_and_map_backup.R（最初的长脚本，保留不动）
validation/         10 个结构规则验证 CSV（见下表）
eda/                14 个描述统计 CSV（金额/时长/币种/小时/星期/月度/路径）
statistics/         4 个统计检验 CSV（卡方、非参数、成对金额、Spearman）
documentation/      column_map.csv · file_inventory.csv · README_handover.txt · handover_status.txt · R_environment.txt
```

---

## ⚙️ 复现条件（想自己跑一遍才需要）

- **R 4.6.0** (2026-04-24 ucrt) + `data.table 1.18.6.1`，Windows 11 x64，`Asia/Kuala_Lumpur` 时区；时间戳按 **UTC** 分析。
- 脚本里写死了原作者机器路径：`setwd("C:/Users/yeet/Documents/a_DATATHON")`。换机器**必须先改这一行**。
- 输入数据不在仓库里（见根 README 第 4 条）：需要 `swift_umdac_datathon_2026_fictitious_payment_data.csv`（4.6 GB，10,000,000 行），以及脚本生成的 `clean_data.rds` / `analysis_data.rds`（这两个 RDS 也已 `.gitignore`）。

---

## ✅ 结构验证结论（10 个 CSV 的要点）

| 规则 / 检查 | 结果 |
|---|---|
| Direct 恰好 2 参与方 · Indirect ≥3 · Covered ≥3 | 0 violations，全 **PASS** |
| 转换数 ≤ 参与方数 − 1 | 0 violations（Direct 6,323,280 / Indirect 3,260,758 / Covered 415,962 全部合规） |
| 路径长度 ≥ 参与方数 | 0 violations |
| 缺失值 | 全部列 0（`DISCLAIMER` 有 9,999,999 空白，是设计如此，非缺陷） |
| 数值合法性（金额/时长/参与方/转换） | 0 invalid |
| 订单方 / 受益方类型 | 0 invalid |
| 路径复算 `BIC8_PATH` vs `PARTICIPANT_COUNT` | 9,232,796 匹配（92.33%）；767,204 不匹配，**全部是 `path_longer`，`path_shorter` = 0** |
| 重复行 | 存在 **1 对**完全重复，**已按约定保留**——未经团队/主办方同意不要删 |

按类型的路径不匹配率：Direct 4.99%（315,266）· Indirect 12.29%（400,676）· Covered 12.32%（51,262）——三者相加 = 767,204，与总计一致。

## 📊 统计检验结论（4 个 CSV）

| 检验 | 结果 |
|---|---|
| 交易类型 × 转换规则 | χ²=328,832，V=**0.1813**（弱关联） |
| 交易类型 × 带标签异常 | χ²=86.0，V=**0.0029** → 实际可忽略（与 N01 一致，**写 "practically negligible association"**） |
| 星期 × 异常 / 小时 × 异常 | V=0.0017 / 0.0034，均为极小效应 |
| 异常类型 × 交易类型 | χ²=189.1，V=**0.1162** |
| Kruskal-Wallis：金额 × 异常类型 | p 打印为 0（数值下溢，非真 0） |
| Wilcoxon：Indirect vs Covered 转换数 | p=6.43e-12 |
| Spearman：参与方数 × 时长 | ρ=**0.2352** |
| Spearman：转换数 × 时长 | ρ=**0.1878** |

---

## ⚠️ 使用纪律（重要）

1. **口径优先级**：`04_validation_and_outline/`（v12）> `03_analysis_extension/`（v11）> 本目录（并行佐证）> 任何叙述稿。两者冲突时用 v12，并把本目录数字降级为 "corroborating R track"。
2. **基线中位数统一 $3,661.90**。R 线的金额描述统计未做同一口径的分层，不要直接引用其均值/中位数上 slide。
3. **`a_DATATHON/` 是最早版**，计数与主交付 `handover_package/` 不完全一致（例如重复行、转换计数的早期口径）。只作历史对照，不作引用。
4. **"p = 0" 不是真的 0**——是数值下溢。写成 `p < 1e-300` 或直接不报 p 值。
5. 这些检验是**大样本下的显著性**（n 最大 10,000,000）；效应量（Cramér's V、ρ）才是能上 slide 的东西。
6. 数据集是**合成数据**：所有数值描述的是生成器行为，不是真实 SWIFT 网络。

---

## 🔗 这条线能支持哪些洞察

| 洞察 | 本目录可用的佐证 | 对外数字仍取自 |
|---|---|---|
| I1 尾部集中 | `eda_amount_summary.csv`、`eda_amount_by_anomaly.csv`、`a_DATATHON/top5_transactions.csv` | `04_validation` / `03_analysis_extension` |
| I3 Romance 小额 | `stat_pairwise_amount_anomaly.csv`（ROMANCE 与其他类型两两显著） | `03_analysis_extension/evidence/D1_anomaly_amount_profile.csv` |
| I5 类型不是捷径 | `stat_chisquare_results.csv`（类型×异常 V=0.0029） | `04_validation`（V=0.0032） |
| I6 复杂度有代价 | `eda_duration_by_type.csv`、`eda_path_by_type.csv`、Spearman ρ | `03_analysis_extension/evidence/D1_gap_extra_profile.csv` |
| I4 关系网 | `eda_path_summary.csv`、`eda_path_by_type.csv`（无中心节点迹象） | `03_analysis_extension/evidence/D3_*` |

> 完整洞察索引见根 `README.md`；逐条评估见 `05_business_insights/02_FINDING_BY_FINDING_ASSESSMENT.md`。
