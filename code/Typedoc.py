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
        'Type Challenges': [0.81, 0.52, 0.34],
        'Zod': [0.94, 0.86, 0.2],
        'Nano ID': [0.83, 0.67, 0.41],
        'MobX': [0.78, 0.74, 0.47],
        'VSCodeVim': [0.89, 0.56, 0.55],
        'Editor.js': [0.87, 0.5, 0.55],
        'NestJS': [0.86, 0.59, 0.69],
        'Storybook': [0.86, 0.54, 0.88],
        'TypeScript': [0.74, 0.44, 0.66],
        'pnpm': [0.83, 0.57, 0.77]
    },
    'Semantic Similar': {
        'Type Challenges': [0.61, 0.64, 0.46],
        'Zod': [0.61, 0.56, 0.42],
        'Nano ID': [0.78, 0.64, 0.43],
        'MobX': [0.79, 0.45, 0.54],
        'VSCodeVim': [0.67, 0.69, 0.39],
        'Editor.js': [0.79, 0.72, 0.64],
        'NestJS': [0.82, 0.68, 0.52],
        'Storybook': [0.43, 0.7, 0.68],
        'TypeScript': [0.7, 0.63, 0.64],
        'pnpm': [0.8, 0.66, 0.62]
    },
    'METEOR': {
        'Type Challenges': [0.38, 0.23, 0.39],
        'Zod': [0.5, 0.14, 0.21],
        'Nano ID': [0.32, 0.34, 0.15],
        'MobX': [0.39, 0.27, 0.3],
        'VSCodeVim': [0.23, 0.1, 0.19],
        'Editor.js': [0.88, 0.65, 0.68],
        'NestJS': [0.72, 0.49, 0.68],
        'Storybook': [0.29, 0.18, 0.11],
        'TypeScript': [0.2, 0.2, 0.17],
        'pnpm': [0.37, 0.28, 0.19]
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
plt.savefig('Typedoc.png', dpi=150, bbox_inches='tight')
plt.show()
