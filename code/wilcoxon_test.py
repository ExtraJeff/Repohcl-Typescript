import csv
from scipy.stats import wilcoxon

def read_csv(file_path):
    data = {'function': [], 'module': [], 'repo': []}
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['metric'] == 'LLM_as_judge':
                level = row['level']
                score = float(row['score'])
                if level in data:
                    data[level].append(score)
    return data

def cliffs_delta(x, y):
    n1, n2 = len(x), len(y)
    d = 0.0
    for i in range(n1):
        for j in range(n2):
            if x[i] > y[j]:
                d += 1
            elif x[i] < y[j]:
                d -= 1
    return d / (n1 * n2)

def interpret_cliffs_delta(d):
    abs_d = abs(d)
    if abs_d < 0.147:
        return "negligible"
    elif abs_d < 0.33:
        return "small"
    elif abs_d < 0.474:
        return "medium"
    else:
        return "large"

file1 = 'RepoHCL_rounded.csv'
file2 = 'Typedoc_rounded.csv'

data1 = read_csv(file1)
data2 = read_csv(file2)

print("=" * 70)
print("Wilcoxon Signed-Rank Test + Cliff's Delta Analysis")
print("Comparison: RepoHCL_rounded.csv vs baseline_LLM_rounded.csv")
print("Metric: LLM_as_judge")
print("=" * 70)

for level in ['function', 'module', 'repo']:
    x = data1[level]
    y = data2[level]
    
    print(f"\n--- {level.capitalize()} Level ---")
    print(f"Sample size (RepoHCL): {len(x)}")
    print(f"Sample size (baseline): {len(y)}")
    print(f"Mean (RepoHCL): {sum(x)/len(x):.4f}")
    print(f"Mean (baseline): {sum(y)/len(y):.4f}")
    print(f"Mean difference: {(sum(x)/len(x) - sum(y)/len(y)):.4f}")
    
    stat, p_value = wilcoxon(x, y, alternative='greater')
    d = cliffs_delta(x, y)
    effect_size = interpret_cliffs_delta(d)
    
    print(f"\nWilcoxon Signed-Rank Test (one-sided: RepoHCL > baseline):")
    print(f"  Test statistic: {stat:.2f}")
    print(f"  p-value: {p_value:.6f}")
    
    print(f"\nCliff's Delta:")
    print(f"  Delta value: {d:.4f}")
    print(f"  Effect size interpretation: {effect_size}")
    
    alpha = 0.05
    if p_value < alpha:
        print(f"\n✓ Result: RepoHCL scores are significantly higher than baseline (p < {alpha})")
    else:
        print(f"\n✗ Result: No significant difference found (p >= {alpha})")
    print("-" * 50)

print("\nNote: repo level has only 11 data points (one per project)")
print("=" * 70)