from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

# Add scripts folder to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../scripts')))

# Import functions
from scripts.etl import extract_table
from scripts.transformation import transform_data
from scripts.load import load_to_postgres
from scripts.modeling import run_modeling

# =========================
# 🧠 DAG DEFAULT CONFIG
# =========================
default_args = {
    'owner': 'priyanshi',
    'start_date': datetime(2024, 1, 1),
    'retries': 1
}

# =========================
# 🚀 DEFINE DAG
# =========================
with DAG(
    dag_id='retail_etl_pipeline',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    # =========================
    # 📥 EXTRACT TASK
    # =========================
    def extract():
        customers = extract_table("customers")
        orders = extract_table("orders")

        customers.to_csv("/tmp/customers.csv", index=False)
        orders.to_csv("/tmp/orders.csv", index=False)

    extract_task = PythonOperator(
        task_id='extract_task',
        python_callable=extract
    )

    # =========================
    # 🔧 TRANSFORM TASK
    # =========================
    def transform():
        import pandas as pd

        df_customers = pd.read_csv("/tmp/customers.csv")
        df_orders = pd.read_csv("/tmp/orders.csv")

        df_customers_clean = transform_data(df_customers)
        df_orders_clean = transform_data(df_orders)

        df_customers_clean.to_csv("/tmp/customers_clean.csv", index=False)
        df_orders_clean.to_csv("/tmp/orders_clean.csv", index=False)

    transform_task = PythonOperator(
        task_id='transform_task',
        python_callable=transform
    )

    # =========================
    # 📤 LOAD TASK
    # =========================
    def load():
        import pandas as pd

        df_customers = pd.read_csv("/tmp/customers_clean.csv")
        df_orders = pd.read_csv("/tmp/orders_clean.csv")

        load_to_postgres(df_customers, "stg_customers")
        load_to_postgres(df_orders, "stg_orders")

    load_task = PythonOperator(
        task_id='load_task',
        python_callable=load
    )

    # =========================
    # 🧱 MODEL TASK
    # =========================
    model_task = PythonOperator(
        task_id='model_task',
        python_callable=run_modeling
    )

    # =========================
    # 🔗 TASK FLOW
    # =========================
    extract_task >> transform_task >> load_task >> model_task