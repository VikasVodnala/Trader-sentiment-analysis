import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os
import sys

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from data_loader import load_merged_data
from analyzer import calculate_sentiment_summary, calculate_trader_profiles, calculate_trader_sentiment_matrix

# Configure style for high-end aesthetics
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16,
    'figure.dpi': 150,
    'axes.facecolor': '#f8f9fa',
    'figure.facecolor': '#ffffff'
})

# Custom Harmonious Color Palette
SENTIMENT_PALETTE = {
    'Extreme Fear': '#d9383a',    # Rich Crimson Red
    'Fear': '#e07a5f',            # Muted Coral
    'Neutral': '#f4f1de',         # Cream/Sand
    'Greed': '#81b29a',           # Pastel Green
    'Extreme Greed': '#3d405b'    # Deep Slate Indigo/Green
}

# General palettes for charts
COHORT_PALETTE = {
    'Smart Money (Elite)': '#2a9d8f',       # Muted Teal
    'Consistent/Profitable': '#e9c46a',     # Warm Gold
    'Unprofitable/Novice': '#e76f51'        # Coral/Terracotta
}

def plot_sentiment_over_time(df, output_dir):
    """
    Plots the Fear & Greed index over time with shaded background areas for sentiment regimes.
    """
    # Get daily sentiment values
    daily_sent = df.groupby('date').first().reset_index()
    daily_sent['date'] = pd.to_datetime(daily_sent['date'])
    daily_sent = daily_sent.sort_values('date')
    
    plt.figure(figsize=(12, 6))
    
    # Plot line
    plt.plot(daily_sent['date'], daily_sent['value'], color='#2b2d42', linewidth=2, label='Fear & Greed Index')
    
    # Fill background based on thresholds
    # Fear & Greed thresholds: Extreme Fear < 25, Fear < 45, Neutral 46-55, Greed 56-75, Extreme Greed > 75
    plt.axhspan(0, 25, color='#d9383a', alpha=0.1, label='Extreme Fear (<25)')
    plt.axhspan(25, 45, color='#e07a5f', alpha=0.1, label='Fear (25-45)')
    plt.axhspan(45, 55, color='#f4f1de', alpha=0.1, label='Neutral (45-55)')
    plt.axhspan(55, 75, color='#81b29a', alpha=0.15, label='Greed (55-75)')
    plt.axhspan(75, 100, color='#3d405b', alpha=0.1, label='Extreme Greed (>75)')
    
    plt.title('Bitcoin Fear & Greed Index Over Time (2023 - 2025)', pad=15)
    plt.xlabel('Date')
    plt.ylabel('Index Score')
    plt.ylim(0, 100)
    plt.legend(loc='lower left', frameon=True, facecolor='white', framealpha=0.9)
    plt.tight_layout()
    
    path = os.path.join(output_dir, "01_sentiment_over_time.png")
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Saved: {path}")

def plot_pnl_by_sentiment(sent_summary, output_dir):
    """
    Generates a double panel plot for Total PnL and Win Rate across sentiment zones.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Define colors for bars matching categories
    order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    colors = [SENTIMENT_PALETTE[c] for c in order]
    
    # 1. Total PnL Bar Chart
    sns.barplot(
        data=sent_summary, 
        x='Sentiment', 
        y='Total PnL ($)', 
        order=order, 
        palette=colors,
        ax=ax1,
        hue='Sentiment',
        legend=False
    )
    ax1.set_title('Realized Closed PnL by Market Sentiment')
    ax1.set_ylabel('Total Closed PnL ($)')
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:,}".format(int(x))))
    
    # Add values on top of bars
    for p in ax1.patches:
        val = p.get_height()
        ax1.annotate(f"${val:,.0f}", 
                     (p.get_x() + p.get_width() / 2., val), 
                     ha='center', va='center', 
                     xytext=(0, 8), 
                     textcoords='offset points', 
                     fontsize=9, fontweight='semibold')
                     
    # 2. Win Rate Bar Chart
    sns.barplot(
        data=sent_summary, 
        x='Sentiment', 
        y='Win Rate', 
        order=order, 
        palette=colors,
        ax=ax2,
        hue='Sentiment',
        legend=False
    )
    ax2.set_title('Average Win Rate by Market Sentiment')
    ax2.set_ylabel('Win Rate (%)')
    ax2.set_ylim(0, 1.0)
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:.0%}".format(x)))
    
    # Add values on top of bars
    for p in ax2.patches:
        val = p.get_height()
        ax2.annotate(f"{val:.1%}", 
                     (p.get_x() + p.get_width() / 2., val), 
                     ha='center', va='center', 
                     xytext=(0, 8), 
                     textcoords='offset points', 
                     fontsize=9, fontweight='semibold')
                     
    plt.tight_layout()
    path = os.path.join(output_dir, "02_performance_by_sentiment.png")
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Saved: {path}")

def plot_long_short_ratio(sent_summary, output_dir):
    """
    Plots the aggregate Long/Short trade ratio across sentiments.
    """
    plt.figure(figsize=(8, 5))
    
    order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    colors = [SENTIMENT_PALETTE[c] for c in order]
    
    sns.barplot(
        data=sent_summary, 
        x='Sentiment', 
        y='Long/Short Ratio', 
        order=order, 
        palette=colors,
        hue='Sentiment',
        legend=False
    )
    
    # Add baseline
    plt.axhline(1.0, color='red', linestyle='--', linewidth=1.5, label='Equal Long/Short (1.0)')
    
    plt.title('Aggregate Long/Short Trade Ratio vs Sentiment', pad=15)
    plt.ylabel('Long/Short Ratio (Count)')
    plt.ylim(0, 1.6)
    plt.legend()
    
    # Add values on top of bars
    ax = plt.gca()
    for p in ax.patches:
        val = p.get_height()
        ax.annotate(f"{val:.2f}x", 
                     (p.get_x() + p.get_width() / 2., val), 
                     ha='center', va='center', 
                     xytext=(0, 8), 
                     textcoords='offset points', 
                     fontsize=9, fontweight='bold')
                     
    plt.tight_layout()
    path = os.path.join(output_dir, "03_long_short_ratio.png")
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Saved: {path}")

def plot_trader_cohorts(profiles_df, output_dir):
    """
    Visualizes the PnL and trade sizes across trader cohorts.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))
    
    # 1. Boxplot of PnL by Cohort (log scale or symmetric log to handle outliers)
    sns.boxplot(
        data=profiles_df, 
        x='Cohort', 
        y='Total PnL ($)', 
        palette=COHORT_PALETTE,
        ax=ax1,
        hue='Cohort',
        legend=False
    )
    ax1.set_title('Closed PnL Distribution by Cohort')
    ax1.set_ylabel('Total PnL ($)')
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "${:,.0f}".format(x)))
    
    # 2. Scatter plot of Trade count vs Total PnL colored by Cohort
    sns.scatterplot(
        data=profiles_df, 
        x='Trade Count', 
        y='Total PnL ($)', 
        hue='Cohort', 
        palette=COHORT_PALETTE,
        s=100, 
        alpha=0.8,
        ax=ax2
    )
    ax2.set_title('Trader Activity vs Profitability')
    ax2.set_xlabel('Total Trades Executed')
    ax2.set_ylabel('Total PnL ($)')
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "${:,.0f}".format(x)))
    ax2.axhline(0, color='grey', linestyle='--', linewidth=0.8)
    
    plt.tight_layout()
    path = os.path.join(output_dir, "04_cohort_analysis.png")
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Saved: {path}")

def plot_archetype_case_studies(df, output_dir):
    """
    Plots performance comparison for the three specific trader archetypes:
    1. Contrarian Smart Money (0xb1231a4a...)
    2. Selective Accumulator (0xbaaaf657...)
    3. Stubborn Short-Seller (0x8170715b...)
    """
    # Specific account IDs identified
    contrarian_id = "0xb1231a4a2dd02f2276fa3c5e2a2f3436e6bfed23"
    accumulator_id = "0xbaaaf6571ab7d571043ff1e313a9609a10637864"
    short_seller_id = "0x8170715b3b381dffb7062c0298972d4727a0a63b"
    
    archetypes = {
        'Contrarian Smart Money\n(0xb1231a4a)': contrarian_id,
        'Selective Accumulator\n(0xbaaaf657)': accumulator_id,
        'Stubborn Short-Seller\n(0x8170715b)': short_seller_id
    }
    
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), sharey=False)
    
    order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    colors = [SENTIMENT_PALETTE[c] for c in order]
    
    for idx, (label, acct) in enumerate(archetypes.items()):
        ax = axes[idx]
        trader_df = df[df['Account'] == acct]
        
        # Group and calculate PnL
        trader_pnl = trader_df.groupby('classification')['Closed PnL'].sum().reindex(order).fillna(0.0).reset_index()
        
        sns.barplot(
            data=trader_pnl, 
            x='classification', 
            y='Closed PnL', 
            palette=colors,
            ax=ax,
            hue='classification',
            legend=False
        )
        
        ax.set_title(label, fontsize=12, pad=10)
        ax.set_xlabel('')
        ax.set_ylabel('Realized PnL ($)' if idx == 0 else '')
        ax.set_xticks(range(len(order)))
        ax.set_xticklabels(order, rotation=45, ha='right', fontsize=9)
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "${:,.0f}".format(x)))
        ax.axhline(0, color='black', linewidth=0.8, linestyle='-')
        
        # Add labels
        for p in ax.patches:
            val = p.get_height()
            if abs(val) > 100:  # Only label significant bars
                ax.annotate(f"${val:,.0f}" if val >= 0 else f"-${abs(val):,.0f}", 
                             (p.get_x() + p.get_width() / 2., val), 
                             ha='center', va='bottom' if val >= 0 else 'top', 
                             xytext=(0, 4 if val >= 0 else -12), 
                             textcoords='offset points', 
                             fontsize=8, fontweight='semibold')
                             
    plt.suptitle('Trader Archetypes: Performance Breakdown by Sentiment Category', y=0.98)
    plt.tight_layout()
    path = os.path.join(output_dir, "05_archetype_case_studies.png")
    plt.savefig(path, dpi=200)
    plt.close()
    print(f"Saved: {path}")

def main():
    # Make sure output path exists
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reports", "images")
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Loading data to generate plots in: {output_dir}")
    df = load_merged_data()
    
    # Calculate stats
    sent_summary = calculate_sentiment_summary(df)
    profiles_df = calculate_trader_profiles(df)
    
    # Generate all plots
    plot_sentiment_over_time(df, output_dir)
    plot_pnl_by_sentiment(sent_summary, output_dir)
    plot_long_short_ratio(sent_summary, output_dir)
    plot_trader_cohorts(profiles_df, output_dir)
    plot_archetype_case_studies(df, output_dir)
    print("All visualizations generated successfully!")

if __name__ == "__main__":
    main()
