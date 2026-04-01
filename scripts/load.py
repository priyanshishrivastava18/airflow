# # load.py
# import pandas as pd
# from sqlalchemy import create_engine

# # =========================
# # 🔗 POSTGRES CONNECTION
# # =========================
# def get_postgres_engine():
#     """
#     Create SQLAlchemy engine to connect to PostgreSQL
#     """
#     engine = create_engine(
#         "postgresql+psycopg2://admin:admin@localhost:5432/retail_analytics_db"
#     )
#     return engine

# # =========================
# # 📤 LOAD FUNCTION
# # =========================
# def load_to_postgres(df, table_name, if_exists='replace'):
#     """
#     Load a DataFrame into PostgreSQL

#     Args:
#         df (pd.DataFrame): Data to load
#         table_name (str): Destination table name
#         if_exists (str): 'replace', 'append', or 'fail'
#     """
#     engine = get_postgres_engine()
#     with engine.connect() as conn:
#         df.to_sql(
#             name=table_name,
#             con=conn,
#             if_exists=if_exists,
#             index=False,
#             method='multi'
#         )
#     print(f"Loaded {table_name} ✅")

# # =========================
# # ▶️ MAIN LOAD PIPELINE
# # =========================
# if __name__ == "__main__":
#     # -----------------------
#     # 1️⃣ IMPORT TRANSFORMED DATA
#     # -----------------------
#     from transformation import df_customers_clean, df_orders_clean  # Make sure transformation.py is in same folder

#     # -----------------------
#     # 2️⃣ LOAD STAGING TABLES
#     # -----------------------
#     load_to_postgres(df_customers_clean, "stg_customers")
#     load_to_postgres(df_orders_clean, "stg_orders")

#     # -----------------------
#     # 3️⃣ LOAD INTERMEDIATE TABLES
#     # -----------------------
#     # Example: join customers and orders
#     df_customers_orders = df_orders_clean.merge(
#         df_customers_clean,
#         left_on="customer_id",
#         right_on="customer_id",
#         how="left"
#     )
#     load_to_postgres(df_customers_orders, "int_customers_orders")

#     # -----------------------
#     # 4️⃣ LOAD FINAL ANALYTICAL TABLES
#     # -----------------------
#     # Dimensional table: customers
#     df_dim_customers = df_customers_clean[["customer_id", "first_name", "last_name", "email", "phone_number"]]
#     load_to_postgres(df_dim_customers, "dim_customers")

#     # Fact table: orders
#     df_fct_orders = df_orders_clean[["order_id", "customer_id", "order_date", "total_price"]]
#     load_to_postgres(df_fct_orders, "fct_orders")

#     # Aggregated table: total sales per customer
#     df_agg_sales = df_orders_clean.groupby("customer_id")[["total_price"]].sum().reset_index()
#     df_agg_sales.rename(columns={"total_price": "total_sales"}, inplace=True)
#     load_to_postgres(df_agg_sales, "agg_customer_sales")

from transformation import get_transformed_data
from sqlalchemy import create_engine

# =========================
# 🐘 POSTGRES CONNECTION
# =========================
def get_postgres_engine():
    return create_engine(
        "postgresql+psycopg2://postgres:postgres@localhost:5433/retail_analytics_db"
    )

# =========================
# 📤 LOAD FUNCTION
# =========================
def load_to_postgres(df, table_name):
    engine = get_postgres_engine()
    with engine.connect() as conn:
        df.to_sql(
            table_name,
            con=conn,
            if_exists='replace',
            index=False,
            method='multi'
        )
    print(f"Loaded {table_name} ✅")

# =========================
# ▶️ RUN LOAD
# =========================
if __name__ == "__main__":
    df_customers_clean, df_orders_clean = get_transformed_data()

    # Load staging tables first
    load_to_postgres(df_customers_clean, "stg_customers")
    load_to_postgres(df_orders_clean, "stg_orders")