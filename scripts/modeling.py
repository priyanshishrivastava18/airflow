import pandas as pd
from sqlalchemy import create_engine

# =========================
# 🐘 POSTGRES CONNECTION
# =========================
def get_postgres_engine():
    return create_engine(
        "postgresql+psycopg2://postgres:postgres@localhost:5433/retail_analytics_db"
    )

# =========================
# 📥 LOAD STAGING DATA
# =========================
def load_staging_tables():
    engine = get_postgres_engine()

    df_customers = pd.read_sql("SELECT * FROM stg_customers", engine)
    df_orders = pd.read_sql("SELECT * FROM stg_orders", engine)

    return df_customers, df_orders

# =========================
# 🧱 CREATE DIM TABLE
# =========================
def create_dim_customers(df_customers):
    dim_customers = df_customers.copy()

    # Add surrogate key (optional)
    dim_customers["customer_key"] = range(1, len(dim_customers) + 1)

    return dim_customers

# =========================
# 📊 CREATE FACT TABLE
# =========================
def create_fact_orders(df_orders, dim_customers):
    fact_orders = df_orders.merge(
        dim_customers[["customer_id", "customer_key"]],
        on="customer_id",
        how="left"
    )

    return fact_orders

# =========================
# 📤 LOAD TO POSTGRES
# =========================
def load_to_postgres(df, table_name):
    engine = get_postgres_engine()

    df.to_sql(
        table_name,
        con=engine,
        if_exists='replace',
        index=False
    )

    print(f"{table_name} loaded ✅")

# =========================
# 📊 CREATE AGG TABLE
# =========================
def create_agg_customer_metrics(fact_orders):
    agg_df = fact_orders.groupby("customer_key").agg(
        total_orders=("order_id", "count"),
        total_spent=("total_price", "sum"),
        avg_order_value=("total_price", "mean")
    ).reset_index()

    return agg_df    

# =========================
# 🚀 RUN MODELING
# =========================
def run_modeling():
    df_customers, df_orders = load_staging_tables()

    dim_customers = create_dim_customers(df_customers)
    fact_orders = create_fact_orders(df_orders, dim_customers)
    agg_customer_metrics = create_agg_customer_metrics(fact_orders)

    load_to_postgres(dim_customers, "dim_customers")
    load_to_postgres(fact_orders, "fact_orders")
    load_to_postgres(agg_customer_metrics, "agg_customer_metrics")

    print("🎉 Data Modeling Completed")

# =========================
# ▶️ RUN
# =========================
if __name__ == "__main__":
    run_modeling()