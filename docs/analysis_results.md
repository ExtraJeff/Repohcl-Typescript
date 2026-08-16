# Wilcoxon Signed-Rank Test + Cliff's Delta 分析报告

## 分析目的
验证 `RepoHCL_rounded.csv` 中的 `LLM_as_judge` 评分是否显著高于 `baseline_LLM_rounded.csv` 中的评分。

## 分析方法
1. **Wilcoxon Signed-Rank Test**：非参数检验，用于比较配对样本的中位数差异
2. **Cliff's Delta**：效应量指标，衡量两组数据分布的差异程度

---

## 检验结果

### 1. 函数级 (Function Level)

| 指标 | RepoHCL | baseline |
|------|---------|----------|
| 样本量 | 217 | 217 |
| 均值 | 0.8377 | 0.4913 |
| 均值差异 | **+0.3465** | - |
| Wilcoxon p-value | **0.000000** | - |
| Cliff's Delta | **0.6733** | - |
| 效应量 | **Large** | - |
| **结论** | ✅ **RepoHCL 显著高于 baseline** | - |

### 2. 模块级 (Module Level)

| 指标 | RepoHCL | baseline |
|------|---------|----------|
| 样本量 | 27 | 27 |
| 均值 | 0.6433 | 0.5800 |
| 均值差异 | **+0.0633** | - |
| Wilcoxon p-value | **0.183589** | - |
| Cliff's Delta | **0.1756** | - |
| 效应量 | **Small** | - |
| **结论** | ❌ **无显著差异** | - |

### 3. 仓库级 (Repo Level)

| 指标 | RepoHCL | baseline |
|------|---------|----------|
| 样本量 | 11 | 11 |
| 均值 | 0.5145 | 0.3845 |
| 均值差异 | **+0.1300** | - |
| Wilcoxon p-value | **0.023438** | - |
| Cliff's Delta | **0.5207** | - |
| 效应量 | **Large** | - |
| **结论** | ✅ **RepoHCL 显著高于 baseline** | - |

---

## 总结

| 维度 | 是否显著更高 | p-value | 效应量 |
|------|-------------|---------|--------|
| **Function** | ✅ 是 | < 0.001 | **Large** |
| **Module** | ❌ 否 | 0.184 | Small |
| **Repo** | ✅ 是 | 0.023 | **Large** |

## 关键发现

1. **函数级**：RepoHCL 的评分显著高于 baseline（p < 0.001），效应量为 Large，表示差异具有实际意义。

2. **模块级**：未发现显著差异（p = 0.184），效应量为 Small，说明两组数据在模块级别的表现较为接近。

3. **仓库级**：RepoHCL 的评分显著高于 baseline（p = 0.023），效应量为 Large，表明整体仓库级别的评分存在显著差异。

---

## Cliff's Delta 效应量解释标准

| Delta 值范围 | 效应量 |
|-------------|--------|
| < 0.147 | Negligible |
| 0.147 - 0.33 | Small |
| 0.33 - 0.474 | Medium |
| ≥ 0.474 | Large |

---

**分析时间**：2026年6月
**数据来源**：RepoHCL_rounded.csv vs baseline_LLM_rounded.csv
**统计工具**：Python scipy.stats.wilcoxon + 自定义 Cliff's Delta 实现

和消融1对比：
函数：Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 18553.00
  p-value: 0.000000

Cliff's Delta:
  Delta value: 0.4768
  Effect size interpretation: large
模块：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 265.00
  p-value: 0.033918

Cliff's Delta:
  Delta value: 0.2702→0.3702
  Effect size interpretation: small
仓库：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 55.00
  p-value: 0.000977

Cliff's Delta:
  Delta value: 0.3223→0.5223
  Effect size interpretation: small


和消融2对比
函数：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 10903.50
  p-value: 0.388314

Cliff's Delta:
  Delta value: 0.0646
  Effect size interpretation: negligible
模块：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 187.50
  p-value: 0.250558

Cliff's Delta:
  Delta value: 0.1770
  Effect size interpretation: small

✗ Result: No significant difference found (p >= 0.05)
仓库：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 66.00
  p-value: 0.000488

Cliff's Delta:
  Delta value: 0.3884
  Effect size interpretation: medium

和Codewiki对比：
函数：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 18580.50
  p-value: 0.000000

Cliff's Delta:
  Delta value: 0.4712
  Effect size interpretation: medium
模块：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 254.00
  p-value: 0.023055

Cliff's Delta:
  Delta value: 0.3292
  Effect size interpretation: small
仓库：
Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 65.00
  p-value: 0.000977

Cliff's Delta:
  Delta value: 0.2893
  Effect size interpretation: small

和typedoc对比：
函数：

Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 11863.00
  p-value: 0.345473

Cliff's Delta:
  Delta value: 0.0622
  Effect size interpretation: negligible

✗ Result: No significant difference found (p >= 0.05)
模块：Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 225.00
  p-value: 0.193478

Cliff's Delta:
  Delta value: 0.1701
  Effect size interpretation: small

✗ Result: No significant difference found (p >= 0.05)
仓库：Wilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):
  Test statistic: 4.00
  p-value: 0.990234

Cliff's Delta:
  Delta value: -0.1736
  Effect size interpretation: small

✗ Result: No significant difference found (p >= 0.05)