import matplotlib.pyplot as plt
import seaborn as sns
from typing import List, Dict

class ProjectConfig:
    COLOR_PALETTE = {
        'primary': '#FF6B9D', 'secondary': '#A8E6CF', 'accent': '#FFB347',
        'neutral': '#E6E6FA', 'dark': '#4A5568', 'light': '#F7FAFC',
        'success': '#68D391', 'warning': '#F6E05E', 'info': '#63B3ED', 'danger': '#FC8181'
    }

    CATEGORICAL_COLORS = [
        '#FF6B9D', '#A8E6CF', '#FFB347', '#E6E6FA',
        '#63B3ED', '#68D391', '#F6E05E', '#FC8181',
        '#D69E2E', '#9F7AEA', '#38B2AC', '#ED8936'
    ]

    PLOT_STYLE = {
        'figure.figsize': (12, 8), 'axes.facecolor': '#F7FAFC', 'figure.facecolor': 'white',
        'axes.edgecolor': '#E2E8F0', 'axes.linewidth': 1.2, 'xtick.color': '#4A5568',
        'ytick.color': '#4A5568', 'axes.labelcolor': '#2D3748', 'axes.titlecolor': '#2D3748',
        'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.titlesize': 14, 'axes.labelsize': 12,
        'xtick.labelsize': 10, 'ytick.labelsize': 10, 'legend.fontsize': 10,
        'axes.grid': True, 'grid.color': '#E2E8F0', 'grid.alpha': 0.7, 'grid.linewidth': 0.8
    }

    YEARS_RANGE = (2010, 2020)
    LINUX_ANALYSIS_YEARS = (2018, 2022)
    TOP_GAMES_COUNT = 10
    TOP_PUBLISHERS_COUNT = 5

    @classmethod
    def setup_matplotlib_style(cls):
        plt.rcParams.update(cls.PLOT_STYLE)

    @classmethod
    def get_color_palette(cls, n_colors: int = None) -> List[str]:
        if not n_colors:
            return cls.CATEGORICAL_COLORS
        return cls.CATEGORICAL_COLORS[:n_colors] * (n_colors // len(cls.CATEGORICAL_COLORS) + 1)

    @classmethod
    def create_custom_style(cls) -> Dict:
        return {
            'axes.spines.top': False, 'axes.spines.right': False,
            'axes.spines.left': True, 'axes.spines.bottom': True,
            'axes.linewidth': 1.5, 'axes.edgecolor': cls.COLOR_PALETTE['dark'],
            'xtick.major.size': 6, 'ytick.major.size': 6,
            'xtick.minor.size': 3, 'ytick.minor.size': 3
        }

sns.set_style("whitegrid")
sns.set_palette(ProjectConfig.CATEGORICAL_COLORS)
ProjectConfig.setup_matplotlib_style()