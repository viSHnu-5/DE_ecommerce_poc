from airflow import DAG
from airflow.operators import PythonOperator
from datetime import datetime
import sys
import os

# Add project path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scripts.extract import extract_orders, filter_incremental, get_last_run_time
from scripts.transform import transform_orders
from scripts.load import load_orders

def run_pipeline():
    last_run_time = get_last_run_time()
    df = extract_orders()
    df_filtered = filter_incremental(df, last_run_time)
    df_transformed = transform_orders(df_filtered)
    load_orders(df_transformed)

default_args = {
    'owner': 'vishnu',
}

with DAG(
    dag_id='ecommerce_pipeline',
    start_date=datetime(2023, 1, 1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    pipeline_task = PythonOperator(
        task_id='run_etl_pipeline',
        python_callable=run_pipeline
    )