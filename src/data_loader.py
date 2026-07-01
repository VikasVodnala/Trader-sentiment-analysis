import pandas as pd
import os

# Define default paths relative to this file or absolute based on workspace
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
HYPERLIQUID_PATH = os.path.join(DATA_DIR, "hyperliquid_trader_data.csv")
SENTIMENT_PATH = os.path.join(DATA_DIR, "bitcoin_sentiment_data.csv")

def load_trader_data(file_path=HYPERLIQUID_PATH):
    """Loads and preprocesses Hyperliquid trader data."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Hyperliquid data not found at: {file_path}")
    
    df = pd.read_csv(file_path)
    # Parse Timestamp IST (DD-MM-YYYY HH:MM)
    df['parsed_datetime'] = pd.to_datetime(df['Timestamp IST'], format='%d-%m-%Y %H:%M', errors='coerce')
    df['date'] = df['parsed_datetime'].dt.date
    return df

def load_sentiment_data(file_path=SENTIMENT_PATH):
    """Loads and preprocesses Bitcoin Fear & Greed sentiment data."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Sentiment data not found at: {file_path}")
        
    df = pd.read_csv(file_path)
    # Parse date (YYYY-MM-DD)
    df['parsed_date'] = pd.to_datetime(df['date'], format='%Y-%m-%d', errors='coerce').dt.date
    return df

def load_merged_data(hl_path=HYPERLIQUID_PATH, sent_path=SENTIMENT_PATH, start_date=None, end_date=None):
    """
    Loads, processes, and merges trader execution data with market sentiment data.
    Optionally filters by a date range (datetime.date or string in YYYY-MM-DD format).
    """
    hl_df = load_trader_data(hl_path)
    sent_df = load_sentiment_data(sent_path)
    
    # Drop raw string date column from sentiment to avoid conflict with hl_df's date
    sent_df = sent_df.drop(columns=['date'])
    
    # Merge on the date column
    # hl_df has 'date' column of type datetime.date
    # sent_df has 'parsed_date' of type datetime.date
    merged = pd.merge(hl_df, sent_df, left_on='date', right_on='parsed_date', how='inner')
    
    # Clean columns (drop redundant)
    merged = merged.drop(columns=['parsed_date'])
    
    # Sort chronologically
    merged = merged.sort_values(by='parsed_datetime').reset_index(drop=True)
    
    # Filter by date range if provided
    if start_date:
        start = pd.to_datetime(start_date).date()
        merged = merged[merged['date'] >= start]
    if end_date:
        end = pd.to_datetime(end_date).date()
        merged = merged[merged['date'] <= end]
        
    return merged.reset_index(drop=True)

if __name__ == "__main__":
    # Test loader script
    print("Testing data loader...")
    try:
        merged_df = load_merged_data()
        print(f"Data loaded successfully! Merged shape: {merged_df.shape}")
        print("Date Range:", merged_df['date'].min(), "to", merged_df['date'].max())
        print("\nColumns in merged dataset:")
        print(merged_df.columns.tolist())
    except Exception as e:
        print(f"Error during loading: {e}")
