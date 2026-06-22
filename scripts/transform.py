import pandas as pd

def transform_orders(df):
    print("🔄 Transforming data...")
    df = df.copy()
    # Convert timestamp
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])

    # Add updated_at (for future incremental logic)
    df['updated_at'] = df['order_purchase_timestamp']

    # Example cleaning (basic)
    df = df.drop_duplicates()
    df = df.where(pd.notnull(df), None)
    print(f"✅ Transformed {len(df)} records")

    return df