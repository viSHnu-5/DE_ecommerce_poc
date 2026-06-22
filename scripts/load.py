import psycopg2
from psycopg2.extras import execute_values
import yaml

# 🔹 Load config
def load_config():
    with open("C:/Users/Vishnu Misala/Downloads/DE Project/DE_ecommerce_poc/config/config.yaml", "r") as f:
        return yaml.safe_load(f)

config = load_config()
DB_CONFIG = config["database"]


def load_orders(df):
    print("📤 Loading data into PostgreSQL...")

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # Convert DataFrame to list of tuples
    values = [tuple(row) for row in df.to_numpy()]

    insert_query = """
        INSERT INTO orders (
            order_id,
            customer_id,
            order_status,
            order_purchase_timestamp,
            order_approved_at,
            order_delivered_carrier_date,
            order_delivered_customer_date,
            order_estimated_delivery_date,
            updated_at
        ) VALUES %s
        ON CONFLICT (order_id) DO UPDATE SET
            customer_id = EXCLUDED.customer_id,
            order_status = EXCLUDED.order_status,
            order_purchase_timestamp = EXCLUDED.order_purchase_timestamp,
            order_approved_at = EXCLUDED.order_approved_at,
            order_delivered_carrier_date = EXCLUDED.order_delivered_carrier_date,
            order_delivered_customer_date = EXCLUDED.order_delivered_customer_date,
            order_estimated_delivery_date = EXCLUDED.order_estimated_delivery_date,
            updated_at = EXCLUDED.updated_at;
    """

    execute_values(cur, insert_query, values)

    conn.commit()
    cur.close()
    conn.close()

    print(f"✅ Loaded {len(df)} records")