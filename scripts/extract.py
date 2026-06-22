import pandas as pd
from datetime import datetime
from transform import transform_orders
from load import load_orders

LAST_RUN_FILE = "C:/Users/Vishnu Misala/Downloads/DE Project/DE_ecommerce_poc/config/last_run.txt"
ORDERS_FILE = "C:/Users/Vishnu Misala/Downloads/DE Project/DE_ecommerce_poc//data/raw/orders.csv" 

def get_last_run_time():
    with open(LAST_RUN_FILE, "r") as f:
        last_run = f.read().strip()
    return pd.to_datetime(last_run)

def extract_orders():
    print("📥 Extracting orders data...")

    df = pd.read_csv(ORDERS_FILE)

    # Convert timestamp column
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])

    return df


def filter_incremental(df, last_run_time):
    print(f"⏱ Filtering data after {last_run_time}")

    # For now, use purchase timestamp (we'll improve later)
    filtered_df = df[df['order_purchase_timestamp'] > last_run_time]

    print(f"✅ Extracted {len(filtered_df)} new records")

    return filtered_df


if __name__ == "__main__":
    last_run_time = get_last_run_time()
    
    df = extract_orders()
    df_filtered = filter_incremental(df, last_run_time)

    df_transformed = transform_orders(df_filtered)

    load_orders(df_transformed)