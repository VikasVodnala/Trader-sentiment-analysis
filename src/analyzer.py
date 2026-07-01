import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr
import os
import sys

# Add src to path just in case
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from data_loader import load_merged_data

def calculate_win_rate(pnl_series):
    """Calculates the win rate (percentage of positive PnL trades out of non-zero PnL trades)."""
    non_zero = pnl_series[pnl_series != 0]
    if len(non_zero) == 0:
        return np.nan
    return (non_zero > 0).sum() / len(non_zero)

def calculate_long_short_ratio(df):
    """Calculates the ratio of Long (Buy) positions to Short (Sell) positions."""
    # We can infer direction from the 'Direction' column or 'Side' column
    # Let's count 'Open Long', 'Close Long', 'Buy' as Long trades, and 'Open Short', 'Close Short', 'Sell' as Short trades
    longs = (df['Direction'].str.contains('Long', case=False, na=False) | (df['Side'] == 'BUY')).sum()
    shorts = (df['Direction'].str.contains('Short', case=False, na=False) | (df['Side'] == 'SELL')).sum()
    return longs / shorts if shorts > 0 else np.nan

def calculate_sentiment_summary(df):
    """
    Computes trading performance statistics grouped by sentiment classification.
    """
    summary = []
    classifications = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    
    for cls in classifications:
        group = df[df['classification'] == cls]
        if len(group) == 0:
            continue
            
        total_trades = len(group)
        total_pnl = group['Closed PnL'].sum()
        avg_pnl = group['Closed PnL'].mean()
        win_rate = calculate_win_rate(group['Closed PnL'])
        avg_size = group['Size USD'].mean()
        total_volume = group['Size USD'].sum()
        total_fees = group['Fee'].sum()
        ls_ratio = calculate_long_short_ratio(group)
        
        summary.append({
            'Sentiment': cls,
            'Trade Count': total_trades,
            'Total Volume ($)': total_volume,
            'Avg Size ($)': avg_size,
            'Total PnL ($)': total_pnl,
            'Avg PnL ($)': avg_pnl,
            'Win Rate': win_rate,
            'Long/Short Ratio': ls_ratio,
            'Total Fees ($)': total_fees
        })
        
    return pd.DataFrame(summary)

def calculate_trader_profiles(df):
    """
    Profiles each unique account, calculating overall statistics and classifying them into cohorts.
    """
    profiles = []
    
    for account, group in df.groupby('Account'):
        total_trades = len(group)
        total_pnl = group['Closed PnL'].sum()
        win_rate = calculate_win_rate(group['Closed PnL'])
        avg_size = group['Size USD'].mean()
        total_volume = group['Size USD'].sum()
        ls_ratio = calculate_long_short_ratio(group)
        total_fees = group['Fee'].sum()
        
        # Classification into cohorts
        if total_pnl > 500000:
            cohort = "Smart Money (Elite)"
        elif total_pnl >= 0:
            cohort = "Consistent/Profitable"
        else:
            cohort = "Unprofitable/Novice"
            
        profiles.append({
            'Account': account,
            'Trade Count': total_trades,
            'Total Volume ($)': total_volume,
            'Avg Size ($)': avg_size,
            'Total PnL ($)': total_pnl,
            'Win Rate': win_rate,
            'Long/Short Ratio': ls_ratio,
            'Total Fees ($)': total_fees,
            'Cohort': cohort
        })
        
    profiles_df = pd.DataFrame(profiles)
    # Sort by total PnL descending
    profiles_df = profiles_df.sort_values(by='Total PnL ($)', ascending=False).reset_index(drop=True)
    return profiles_df

def calculate_trader_sentiment_matrix(df, profiles_df=None):
    """
    Calculates performance metrics for each trader account broken down by sentiment classification.
    """
    if profiles_df is None:
        profiles_df = calculate_trader_profiles(df)
        
    matrix_rows = []
    classifications = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    
    for _, trader in profiles_df.iterrows():
        acct = trader['Account']
        cohort = trader['Cohort']
        trader_df = df[df['Account'] == acct]
        
        for cls in classifications:
            group = trader_df[trader_df['classification'] == cls]
            if len(group) == 0:
                matrix_rows.append({
                    'Account': acct,
                    'Cohort': cohort,
                    'Sentiment': cls,
                    'Trade Count': 0,
                    'Total PnL ($)': 0.0,
                    'Win Rate': np.nan,
                    'Long/Short Ratio': np.nan,
                    'Avg Size ($)': 0.0
                })
                continue
                
            total_trades = len(group)
            total_pnl = group['Closed PnL'].sum()
            win_rate = calculate_win_rate(group['Closed PnL'])
            ls_ratio = calculate_long_short_ratio(group)
            avg_size = group['Size USD'].mean()
            
            matrix_rows.append({
                'Account': acct,
                'Cohort': cohort,
                'Sentiment': cls,
                'Trade Count': total_trades,
                'Total PnL ($)': total_pnl,
                'Win Rate': win_rate,
                'Long/Short Ratio': ls_ratio,
                'Avg Size ($)': avg_size
            })
            
    return pd.DataFrame(matrix_rows)

def calculate_daily_correlation(df):
    """
    Aggregates data by date to compute daily metrics, then calculates 
    Pearson and Spearman correlations between Fear & Greed value and performance.
    """
    daily_stats = []
    
    for date_val, group in df.groupby('date'):
        # Sentiment value is constant for a given date
        sent_val = group['value'].iloc[0]
        sent_class = group['classification'].iloc[0]
        
        total_pnl = group['Closed PnL'].sum()
        win_rate = calculate_win_rate(group['Closed PnL'])
        total_vol = group['Size USD'].sum()
        ls_ratio = calculate_long_short_ratio(group)
        trade_count = len(group)
        
        daily_stats.append({
            'date': date_val,
            'Sentiment Value': sent_val,
            'Sentiment Class': sent_class,
            'Daily PnL ($)': total_pnl,
            'Daily Win Rate': win_rate,
            'Daily Volume ($)': total_vol,
            'Daily Long/Short Ratio': ls_ratio,
            'Daily Trade Count': trade_count
        })
        
    daily_df = pd.DataFrame(daily_stats).dropna()
    
    # Calculate correlations
    metrics = ['Daily PnL ($)', 'Daily Win Rate', 'Daily Volume ($)', 'Daily Long/Short Ratio', 'Daily Trade Count']
    corr_results = []
    
    for m in metrics:
        p_val_corr, p_val_sig = pearsonr(daily_df['Sentiment Value'], daily_df[m])
        s_val_corr, s_val_sig = spearmanr(daily_df['Sentiment Value'], daily_df[m])
        
        corr_results.append({
            'Metric': m,
            'Pearson r': p_val_corr,
            'Pearson p-value': p_val_sig,
            'Spearman rho': s_val_corr,
            'Spearman p-value': s_val_sig
        })
        
    return pd.DataFrame(corr_results), daily_df

if __name__ == "__main__":
    print("Testing analysis module...")
    df = load_merged_data()
    
    print("\n--- Sentiment Summary ---")
    sent_summary = calculate_sentiment_summary(df)
    print(sent_summary.to_string())
    
    print("\n--- Trader Cohorts ---")
    profiles = calculate_trader_profiles(df)
    print(profiles['Cohort'].value_counts())
    
    print("\n--- Daily Correlation Results ---")
    corr_results, _ = calculate_daily_correlation(df)
    print(corr_results.to_string())
