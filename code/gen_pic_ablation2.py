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
        'Type Challenges': [0.85, 0.57, 0.02],
        'Zod': [0.94, 0.74, 0.09],
        'Nano ID': [0.82, 0.73, 0.32],
        'MobX': [0.82, 0.71, 0.50],
        'VSCodeVim': [0.84, 0.46, 0.01],
        'Editor.js': [0.84, 0.56, 0.49],
        'NestJS': [0.90, 0.59, 0.49],
        'Storybook': [0.81, 0.61, 0.67],
        'TypeScript': [0.76, 0.46, 0.03],
        'pnpm': [0.87, 0.62, 0.58]
    },
    'Semantic Similar': {
        'Type Challenges': [0.63, 0.63, 0.34],
        'Zod': [0.65, 0.48, 0.01],
        'Nano ID': [0.82, 0.70, 0.50],
        'MobX': [0.74, 0.52, 0.58],
        'VSCodeVim': [0.62, 0.61, 0.43],
        'Editor.js': [0.82, 0.61, 0.53],
        'NestJS': [0.78, 0.67, 0.41],
        'Storybook': [0.43, 0.75, 0.54],
        'TypeScript': [0.65, 0.61, 0.55],
        'pnpm': [0.81, 0.64, 0.59]
    },
    'METEOR': {
        'Type Challenges': [0.37, 0.23, 0.01],
        'Zod': [0.46, 0.09, 0.12],
        'Nano ID': [0.36, 0.26, 0.05],
        'MobX': [0.37, 0.18, 0.22],
        'VSCodeVim': [0.26, 0.12, 0.12],
        'Editor.js': [0.84, 0.62, 0.49],
        'NestJS': [0.71, 0.43, 0.58],
        'Storybook': [0.33, 0.23, 0.08],
        'TypeScript': [0.22, 0.28, 0.11],
        'pnpm': [0.31, 0.30, 0.11]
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
plt.savefig('ablation2.png', dpi=150, bbox_inches='tight')
plt.show()