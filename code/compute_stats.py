import json

repohcl = {
    'LLM_as_judge': {
        'Type Challenges': [0.84, 0.60, 0.30], 'Zod': [0.95, 0.78, 0.10],
        'Nano ID': [0.83, 0.77, 0.36], 'MobX': [0.81, 0.75, 0.55],
        'VSCodeVim': [0.85, 0.48, 0.55], 'Editor.js': [0.85, 0.59, 0.55],
        'NestJS': [0.89, 0.62, 0.55], 'Storybook': [0.82, 0.64, 0.75],
        'Next.js': [0.75, 0.63, 0.75], 'TypeScript': [0.75, 0.48, 0.55],
        'pnpm': [0.88, 0.65, 0.65]
    },
    'Semantic Similar': {
        'Type Challenges': [0.64, 0.66, 0.38], 'Zod': [0.64, 0.51, 0.45],
        'Nano ID': [0.81, 0.73, 0.56], 'MobX': [0.75, 0.55, 0.65],
        'VSCodeVim': [0.63, 0.64, 0.48], 'Editor.js': [0.81, 0.64, 0.59],
        'NestJS': [0.79, 0.71, 0.46], 'Storybook': [0.42, 0.79, 0.60],
        'Next.js': [0.67, 0.66, 0.42], 'TypeScript': [0.66, 0.64, 0.62],
        'pnpm': [0.80, 0.67, 0.66]
    },
    'METEOR': {
        'Type Challenges': [0.36, 0.24, 0.30], 'Zod': [0.47, 0.09, 0.14],
        'Nano ID': [0.37, 0.27, 0.06], 'MobX': [0.38, 0.19, 0.25],
        'VSCodeVim': [0.25, 0.13, 0.14], 'Editor.js': [0.85, 0.65, 0.55],
        'NestJS': [0.70, 0.45, 0.65], 'Storybook': [0.32, 0.24, 0.09],
        'Next.js': [0.28, 0.29, 0.12], 'TypeScript': [0.21, 0.29, 0.12],
        'pnpm': [0.32, 0.32, 0.12]
    },
    'BLEU-4': {
        'Type Challenges': [0.17, 0.02, 0.04], 'Zod': [0.37, 0.03, 0.03],
        'Nano ID': [0.13, 0.01, 0.01], 'MobX': [0.38, 0.12, 0.05],
        'VSCodeVim': [0.26, 0.02, 0.03], 'Editor.js': [0.10, 0.02, 0.02],
        'NestJS': [0.29, 0.10, 0.10], 'Storybook': [0.31, 0.02, 0.04],
        'Next.js': [0.29, 0.11, 0.03], 'TypeScript': [0.13, 0.01, 0.02],
        'pnpm': [0.09, 0.07, 0.02]
    },
    'ROUGE_L': {
        'Type Challenges': [0.34, 0.17, 0.11], 'Zod': [0.66, 0.15, 0.12],
        'Nano ID': [0.28, 0.18, 0.06], 'MobX': [0.28, 0.17, 0.11],
        'VSCodeVim': [0.39, 0.17, 0.13], 'Editor.js': [0.40, 0.24, 0.11],
        'NestJS': [0.85, 0.19, 0.13], 'Storybook': [0.28, 0.22, 0.20],
        'Next.js': [0.28, 0.22, 0.08], 'TypeScript': [0.27, 0.20, 0.14],
        'pnpm': [0.26, 0.20, 0.12]
    }
}

codewiki = {
    'LLM_as_judge': {
        'Type Challenges': [0.75, 0.51, 0.22], 'Zod': [0.85, 0.69, 0.11],
        'Nano ID': [0.7, 0.67, 0.28], 'MobX': [0.75, 0.67, 0.44],
        'VSCodeVim': [0.78, 0.38, 0.46], 'Editor.js': [0.73, 0.48, 0.46],
        'NestJS': [0.79, 0.52, 0.43], 'Storybook': [0.72, 0.53, 0.64],
        'Next.js': [0.65, 0.56, 0.68], 'TypeScript': [0.69, 0.39, 0.46],
        'pnpm': [0.79, 0.55, 0.57]
    },
    'Semantic Similar': {
        'Type Challenges': [0.53, 0.54, 0.26], 'Zod': [0.51, 0.4, 0.33],
        'Nano ID': [0.73, 0.61, 0.46], 'MobX': [0.65, 0.48, 0.58],
        'VSCodeVim': [0.55, 0.54, 0.4], 'Editor.js': [0.71, 0.57, 0.51],
        'NestJS': [0.68, 0.6, 0.32], 'Storybook': [0.29, 0.68, 0.5],
        'Next.js': [0.54, 0.55, 0.33], 'TypeScript': [0.56, 0.55, 0.53],
        'pnpm': [0.68, 0.57, 0.53]
    },
    'METEOR': {
        'Type Challenges': [0.29, 0.21, 0.3], 'Zod': [0.42, 0.08, 0.13],
        'Nano ID': [0.32, 0.25, 0.08], 'MobX': [0.34, 0.18, 0.25],
        'VSCodeVim': [0.23, 0.1, 0.11], 'Editor.js': [0.75, 0.53, 0.47],
        'NestJS': [0.6, 0.42, 0.52], 'Storybook': [0.3, 0.22, 0.11],
        'Next.js': [0.25, 0.26, 0.1], 'TypeScript': [0.16, 0.28, 0.12],
        'pnpm': [0.31, 0.25, 0.09]
    },
    'BLEU-4': {
        'Type Challenges': [0.13, 0.04, 0.03], 'Zod': [0.32, 0.04, 0.04],
        'Nano ID': [0.12, 0.02, 0.03], 'MobX': [0.3, 0.11, 0.06],
        'VSCodeVim': [0.23, 0.04, 0.05], 'Editor.js': [0.11, 0.04, 0.0],
        'NestJS': [0.28, 0.12, 0.08], 'Storybook': [0.24, 0.01, 0.05],
        'Next.js': [0.28, 0.1, 0.02], 'TypeScript': [0.1, 0.02, 0.01],
        'pnpm': [0.1, 0.06, 0.03]
    },
    'ROUGE_L': {
        'Type Challenges': [0.32, 0.18, 0.07], 'Zod': [0.56, 0.12, 0.1],
        'Nano ID': [0.24, 0.17, 0.08], 'MobX': [0.28, 0.13, 0.11],
        'VSCodeVim': [0.34, 0.15, 0.12], 'Editor.js': [0.34, 0.25, 0.07],
        'NestJS': [0.77, 0.16, 0.09], 'Storybook': [0.28, 0.19, 0.19],
        'Next.js': [0.27, 0.2, 0.07], 'TypeScript': [0.28, 0.17, 0.13],
        'pnpm': [0.23, 0.18, 0.1]
    }
}

typedoc = {
    'LLM_as_judge': {
        'Type Challenges': [0.81, 0.52, 0.34], 'Zod': [0.94, 0.86, 0.2],
        'Nano ID': [0.83, 0.67, 0.41], 'MobX': [0.78, 0.74, 0.47],
        'VSCodeVim': [0.89, 0.56, 0.55], 'Editor.js': [0.87, 0.5, 0.55],
        'NestJS': [0.86, 0.59, 0.69], 'Storybook': [0.86, 0.54, 0.88],
        'Next.js': [0.73, 0.64, 0.77], 'TypeScript': [0.74, 0.44, 0.66],
        'pnpm': [0.83, 0.57, 0.77]
    },
    'Semantic Similar': {
        'Type Challenges': [0.61, 0.64, 0.46], 'Zod': [0.61, 0.56, 0.42],
        'Nano ID': [0.78, 0.64, 0.43], 'MobX': [0.79, 0.45, 0.54],
        'VSCodeVim': [0.67, 0.69, 0.39], 'Editor.js': [0.79, 0.72, 0.64],
        'NestJS': [0.82, 0.68, 0.52], 'Storybook': [0.43, 0.7, 0.68],
        'Next.js': [0.71, 0.6, 0.37], 'TypeScript': [0.7, 0.63, 0.64],
        'pnpm': [0.8, 0.66, 0.62]
    },
    'METEOR': {
        'Type Challenges': [0.38, 0.23, 0.39], 'Zod': [0.5, 0.14, 0.21],
        'Nano ID': [0.32, 0.34, 0.15], 'MobX': [0.39, 0.27, 0.3],
        'VSCodeVim': [0.23, 0.1, 0.19], 'Editor.js': [0.88, 0.65, 0.68],
        'NestJS': [0.72, 0.49, 0.68], 'Storybook': [0.29, 0.18, 0.11],
        'Next.js': [0.29, 0.31, 0.15], 'TypeScript': [0.2, 0.2, 0.17],
        'pnpm': [0.37, 0.28, 0.19]
    },
    'BLEU-4': {
        'Type Challenges': [0.17, 0, 0.1], 'Zod': [0.42, 0.06, 0.1],
        'Nano ID': [0.12, 0, 0.07], 'MobX': [0.38, 0.11, 0.1],
        'VSCodeVim': [0.26, 0, 0.06], 'Editor.js': [0.11, 0.05, 0.04],
        'NestJS': [0.27, 0.06, 0.19], 'Storybook': [0.32, 0, 0.12],
        'Next.js': [0.29, 0.08, 0.05], 'TypeScript': [0.09, 0.08, 0.07],
        'pnpm': [0.12, 0.02, 0.06]
    },
    'ROUGE_L': {
        'Type Challenges': [0.3, 0.17, 0.14], 'Zod': [0.69, 0.16, 0.17],
        'Nano ID': [0.27, 0.15, 0.06], 'MobX': [0.32, 0.26, 0.11],
        'VSCodeVim': [0.41, 0.2, 0.2], 'Editor.js': [0.44, 0.33, 0.18],
        'NestJS': [0.8, 0.13, 0.19], 'Storybook': [0.3, 0.21, 0.26],
        'Next.js': [0.27, 0.28, 0.16], 'TypeScript': [0.26, 0.19, 0.22],
        'pnpm': [0.3, 0.25, 0.19]
    }
}

projects = ['Type Challenges','Zod','Nano ID','MobX','VSCodeVim','Editor.js','NestJS','Storybook','Next.js','TypeScript','pnpm']
metrics = ['LLM_as_judge','Semantic Similar','METEOR','BLEU-4','ROUGE_L']

print("="*100)
print("AVERAGE SCORES ACROSS 11 PROJECTS")
print("="*100)

for tool_name, data in [('RepoHCL', repohcl), ('CodeWiki', codewiki), ('TypeDoc', typedoc)]:
    print(f"\n{'='*50}")
    print(f"  {tool_name}")
    print(f"{'='*50}")
    print(f"{'Metric':<20} {'Func':>8} {'Module':>8} {'Repo':>8}")
    print("-"*50)
    for metric in metrics:
        func_avg = sum(data[metric][p][0] for p in projects) / 11
        mod_avg = sum(data[metric][p][1] for p in projects) / 11
        repo_avg = sum(data[metric][p][2] for p in projects) / 11
        print(f"{metric:<20} {func_avg:>8.4f} {mod_avg:>8.4f} {repo_avg:>8.4f}")

print(f"\n{'='*100}")
print("DELTA: CodeWiki - RepoHCL (negative = CodeWiki lower)")
print(f"{'='*100}")
for metric in metrics:
    for g, gran in enumerate(['Func','Module','Repo']):
        r_avg = sum(repohcl[metric][p][g] for p in projects) / 11
        c_avg = sum(codewiki[metric][p][g] for p in projects) / 11
        delta = c_avg - r_avg
        print(f"{metric:<20} {gran:<8} RepoHCL={r_avg:.4f} CodeWiki={c_avg:.4f} Delta={delta:+.4f}")

print(f"\n{'='*100}")
print("DELTA: TypeDoc - RepoHCL (positive = TypeDoc higher)")
print(f"{'='*100}")
for metric in metrics:
    for g, gran in enumerate(['Func','Module','Repo']):
        r_avg = sum(repohcl[metric][p][g] for p in projects) / 11
        t_avg = sum(typedoc[metric][p][g] for p in projects) / 11
        delta = t_avg - r_avg
        print(f"{metric:<20} {gran:<8} RepoHCL={r_avg:.4f} TypeDoc={t_avg:.4f} Delta={delta:+.4f}")

print(f"\n{'='*100}")
print("KEY INSIGHT: TypeDoc instances where Repo > Module (unusual)")
print(f"{'='*100}")
for metric in metrics:
    for p in projects:
        f, m, r = typedoc[metric][p]
        if r > m:
            print(f"  {metric} {p}: Func={f:.2f} Module={m:.2f} Repo={r:.2f} ***")

# Also check BLEU-4 zeros
print(f"\n{'='*100}")
print("TypeDoc BLEU-4 = 0 instances (Function level)")
print(f"{'='*100}")
for p in projects:
    if typedoc['BLEU-4'][p][0] == 0:
        print(f"  {p}: Func BLEU-4 = 0")

print(f"\nCodeWiki BLEU-4 = 0 instances")
for metric in metrics:
    for p in projects:
        for g in range(3):
            if codewiki[metric][p][g] == 0:
                print(f"  {metric} {p} [{['Func','Module','Repo'][g]}]: = 0")
