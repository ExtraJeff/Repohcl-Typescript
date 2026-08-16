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
        'Type Challenges': [0.73, 0.52, 0.21],
        'Zod': [0.86, 0.67, 0.10],
        'Nano ID': [0.71, 0.69, 0.26],
        'MobX': [0.73, 0.66, 0.45],
        'VSCodeVim': [0.77, 0.39, 0.44],
        'Editor.js': [0.75, 0.5, 0.45],
        'NestJS': [0.78, 0.54, 0.44],
        'Storybook': [0.71, 0.55, 0.66],
        'TypeScript': [0.67, 0.37, 0.45],
        'pnpm': [0.77, 0.54, 0.55]
    },
    'Semantic Similar': {
        'Type Challenges': [0.52, 0.56, 0.28],
        'Zod': [0.53, 0.41, 0.34],
        'Nano ID': [0.71, 0.62, 0.48],
        'MobX': [0.66, 0.46, 0.57],
        'VSCodeVim': [0.54, 0.56, 0.39],
        'Editor.js': [0.7, 0.55, 0.5],
        'NestJS': [0.7, 0.62, 0.34],
        'Storybook': [0.31, 0.69, 0.51],
        'TypeScript': [0.54, 0.53, 0.52],
        'pnpm': [0.69, 0.56, 0.55]
    },
    'METEOR': {
        'Type Challenges': [0.3, 0.23, 0.28],
        'Zod': [0.43, 0.09, 0.12],
        'Nano ID': [0.31, 0.24, 0.06],
        'MobX': [0.35, 0.17, 0.24],
        'VSCodeVim': [0.24, 0.11, 0.13],
        'Editor.js': [0.76, 0.54, 0.45],
        'NestJS': [0.61, 0.4, 0.54],
        'Storybook': [0.29, 0.21, 0.09],
        'TypeScript': [0.18, 0.27, 0.11],
        'pnpm': [0.29, 0.26, 0.1]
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
plt.savefig('ablation1.png', dpi=150, bbox_inches='tight')
plt.show()