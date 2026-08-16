import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches

projects = [
    'Type Challenges', 'Zod', 'Nano ID', 'MobX', 'VSCodeVim',
    'Editor.js', 'NestJS', 'Storybook',  'TypeScript', 'pnpm'
]
metrics = ['LLM_as_judge', 'Semantic Similar', 'METEOR']

data = {
    'LLM_as_judge': {
        'Type Challenges': [0.75, 0.60, 0.28],
        'Zod': [0.40, 0.80, 0.25],
        'Nano ID': [0.65, 0.70, 0.40],
        'MobX': [0.85, 0.55, 0.45],
        'VSCodeVim': [0.50, 0.44, 0.25],
        'Editor.js': [0.20, 0.40, 0.25],
        'NestJS': [0.40, 0.55, 0.34],
        'Storybook': [0.30, 0.66, 0.53],
        'Next.js':          [0.70, 0.55, 0.61],
        'TypeScript': [0.32, 0.40, 0.53],
        'pnpm': [0.25, 0.55, 0.20]
    },
    'Semantic Similar': {
        'Type Challenges': [0.08, 0.12, 0.20],
        'Zod': [0.07, 0.75, 0.40],
        'Nano ID': [0.15, 0.44, 0.50],
        'MobX': [0.02, 0.68, 0.40],
        'VSCodeVim': [0.16, 0.66, 0.42],
        'Editor.js': [0.00, 0.13, 0.17],
        'NestJS': [0.08, 0.50, 0.28],
        'Storybook': [0.22, 0.20, 0.03],
        'Next.js': [0.48, 0.30, 0.24],
        'TypeScript': [0.12, 0.36, 0.08],
        'pnpm': [0.12, 0.70, 0.49]
    },
    'METEOR': {
        'Type Challenges': [0.36, 0.24, 0.30],
        'Zod': [0.03, 0.15, 0.05],
        'Nano ID': [0.37, 0.27, 0.06],
        'MobX': [0.00, 0.21, 0.20],
        'VSCodeVim': [0.25, 0.13, 0.14],
        'Editor.js': [0.85, 0.65, 0.55],
        'NestJS': [0.00, 0.19, 0.14],
        'Storybook': [0.32, 0.24, 0.09],
        'Next.js': [0.18, 0.16, 0.10],
        'TypeScript': [0.04, 0.09, 0.02],
        'pnpm': [0.05, 0.19, 0.08]
    },
  
}

colors = ['#1F77B4', '#FF7F0E', '#55A868'] 
categories = ['Func', 'Module', 'Repo']

fig, axes = plt.subplots(len(projects), len(metrics), figsize=(12, 14), dpi=100)
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

for i, project in enumerate(projects):
    for j, metric in enumerate(metrics):
        ax = axes[i, j]
        bars = ax.barh(categories, data[metric][project], color=colors, height=0.5)
        
        # 数据标签
        for bar in bars:
            width = bar.get_width()
            ax.text(width + 0.01, bar.get_y() + bar.get_height()/2,
                    f'{width:.2f}', va='center', ha='left', fontsize=10)
        
        # X轴刻度 
        ax.set_xlim(0, 1.0)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.set_xticklabels(['0', '0.25', '0.5', '0.75', '1.0'], fontsize=8)
        
        # 单元格边框
        for spine in ['top', 'right', 'left', 'bottom']:
            ax.spines[spine].set_visible(True)
            ax.spines[spine].set_linewidth(0.5)
        
        # 隐藏Y轴刻度
        ax.set_yticks([])
        
        # 左侧仓库名
        if j == 0:
            ax.set_ylabel(project, fontsize=14, rotation=0, ha='right', va='center', labelpad=10)
        
        # 顶部指标标题
        if i == 0:
            ax.set_title(metric, fontsize=14, pad=3)
        
        # 水平网格线
        ax.xaxis.grid(True, linestyle='-', alpha=0.3, color='black')
        ax.set_axisbelow(True)

legend_patches = [
    mpatches.Patch(color=colors[0], label='Func'),
    mpatches.Patch(color=colors[1], label='Module'),
    mpatches.Patch(color=colors[2], label='Repo')
]
fig.legend(handles=legend_patches, loc='lower center', fontsize=11, ncol=3,
           bbox_to_anchor=(0.5, 0.02), frameon=True)

plt.subplots_adjust(left=0.22, right=0.98, top=0.95, bottom=0.07, hspace=0.25, wspace=0.15)
plt.savefig('LLM.png', dpi=150, bbox_inches='tight')
plt.show()