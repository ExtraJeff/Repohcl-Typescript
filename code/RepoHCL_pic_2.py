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
        'Type Challenges': [0.88, 0.69, 0.42],
        'Zod':              [0.98, 0.82, 0.21],
        'Nano ID':          [0.87, 0.83, 0.47],
        'MobX':             [0.86, 0.79, 0.64],
        'VSCodeVim':        [0.89, 0.56, 0.62],
        'Editor.js':        [0.89, 0.66, 0.63],
        'NestJS':           [0.92, 0.68, 0.63],
        'Storybook':        [0.86, 0.70, 0.80],
        'TypeScript':       [0.80, 0.57, 0.61],
        'pnpm':             [0.92, 0.71, 0.70]
    },
    'Semantic Similar': {
        'Type Challenges': [0.72, 0.74, 0.50],
        'Zod':              [0.70, 0.58, 0.55],
        'Nano ID':          [0.85, 0.78, 0.64],
        'MobX':             [0.79, 0.64, 0.71],
        'VSCodeVim':        [0.70, 0.70, 0.57],
        'Editor.js':        [0.86, 0.70, 0.68],
        'NestJS':           [0.84, 0.78, 0.57],
        'Storybook':        [0.52, 0.84, 0.66],
        'TypeScript':       [0.72, 0.70, 0.70],
        'pnpm':             [0.84, 0.73, 0.73]
    },
    'METEOR': {
        'Type Challenges': [0.40, 0.30, 0.34],
        'Zod':              [0.51, 0.15, 0.19],
        'Nano ID':          [0.40, 0.32, 0.12],
        'MobX':             [0.43, 0.25, 0.29],
        'VSCodeVim':        [0.29, 0.17, 0.20],
        'Editor.js':        [0.87, 0.68, 0.58],
        'NestJS':           [0.72, 0.48, 0.68],
        'Storybook':        [0.37, 0.30, 0.14],
        'TypeScript':       [0.26, 0.34, 0.17],
        'pnpm':             [0.36, 0.36, 0.16]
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
plt.savefig('RepoHCL_pic_2.png', dpi=150, bbox_inches='tight')
plt.show()
