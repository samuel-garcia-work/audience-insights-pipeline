import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def create_visualizations(df, output_dir: Path):
    """This function generates two separate charts: frequency and average views."""
    sns.set_theme(style="whitegrid")
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 16))

    # graph 1: Most Trending Categories
    sns.countplot(
        data=df, 
        y="category_name", 
        ax=ax1,
        palette="magma",
        order=df['category_name'].value_counts().index
    )
    ax1.set_title('Volume: Top Trending Categories by Frequency', fontsize=16)
    ax1.set_xlabel('Number of Times on Trending List')

    # graph 2: Average Views per Category (Performance)
    sns.barplot(
        data=df, 
        y="category_name", 
        x="views", 
        ax=ax2,
        palette="viridis", 
        errorbar=None,
        order=df.groupby('category_name')['views'].mean().sort_values(ascending=False).index
    )
    ax2.set_title('Performance: Average View Count per Category', fontsize=16)
    ax2.set_xlabel('Average Views')

    plt.tight_layout()
    
    save_path = output_dir / "uk_youtube_insights.png"
    plt.savefig(save_path, dpi=300)
    plt.close()
    print(f"Combined insights graph saved to: {save_path}")