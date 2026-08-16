import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches

projects = [
    'Type Challenges', 'Zod', 'Nano ID', 'MobX', 'VSCodeVim',
    'Editor.js', 'NestJS', 'Storybook', 'TypeScript', 'pnpm'
]
metrics = ['LLM_as_judge', 'Semantic Similar', 'METEOR']

data = {
    'LLM_as_judge': {
        'Type Challenges': [0.75, 0.51, 0.22],
        'Zod': [0.85, 0.69, 0.11],
        'Nano ID': [0.7, 0.67, 0.28],
        'MobX': [0.75, 0.67, 0.44],
        'VSCodeVim': [0.78, 0.38, 0.46],
        'Editor.js': [0.73, 0.48, 0.46],
        'NestJS': [0.79, 0.52, 0.43],
        'Storybook': [0.72, 0.53, 0.64],
        'TypeScript': [0.69, 0.39, 0.46],
        'pnpm': [0.79, 0.55, 0.57]
    },
    'Semantic Similar': {
        'Type Challenges': [0.53, 0.54, 0.26],
        'Zod': [0.51, 0.4, 0.33],
        'Nano ID': [0.73, 0.61, 0.46],
        'MobX': [0.65, 0.48, 0.58],
        'VSCodeVim': [0.55, 0.54, 0.4],
        'Editor.js': [0.71, 0.57, 0.51],
        'NestJS': [0.68, 0.6, 0.32],
        'Storybook': [0.29, 0.68, 0.5],
        'TypeScript': [0.56, 0.55, 0.53],
        'pnpm': [0.68, 0.57, 0.53]
    },
    'METEOR': {
        'Type Challenges': [0.29, 0.21, 0.3],
        'Zod': [0.42, 0.08, 0.13],
        'Nano ID': [0.32, 0.25, 0.08],
        'MobX': [0.34, 0.18, 0.25],
        'VSCodeVim': [0.23, 0.1, 0.11],
        'Editor.js': [0.75, 0.53, 0.47],
        'NestJS': [0.6, 0.42, 0.52],
        'Storybook': [0.3, 0.22, 0.11],
        'TypeScript': [0.16, 0.28, 0.12],
        'pnpm': [0.31, 0.25, 0.09]
    },
}

colors = ['#1F77B4', '#FF7F0E', '#55A868']  # Func=蓝, Module=绿, Repo=红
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
plt.savefig('Codewiki.png', dpi=150, bbox_inches='tight')
plt.show()
