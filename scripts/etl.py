# import pyodbc
# import pandas as pd
# from sqlalchemy import create_engine

# # =========================
# # 🔗 SQL SERVER CONNECTION
# # =========================
# def get_sqlserver_connection():
#     return pyodbc.connect(
#         "DRIVER={ODBC Driver 17 for SQL Server};"
#         "SERVER=localhost,1433;"
#         "DATABASE=retail_ops_db;"
#         "UID=sa;"
#         "PWD=YourStrong@Pass123;"
#         "TrustServerCertificate=yes;"
#     )

# # =========================
# # 🐘 POSTGRES CONNECTION
# # =========================
# def get_postgres_engine():
#     return create_engine(
#         "postgresql+psycopg2://admin:admin@localhost:5432/retail_analytics_db"
#     )

# # =========================
# # 📥 EXTRACT FUNCTION
# # =========================
# def extract_table(table_name):
#     conn = get_sqlserver_connection()
#     query = f"SELECT * FROM dbo.{table_name}"
#     df = pd.read_sql(query, conn)
#     conn.close()
#     print(f"Extracted {table_name} ✅")
#     return df

# # =========================
# # 🔧 TRANSFORM FUNCTION
# # =========================
# def transform_data(df):
#     df = df.drop_duplicates()

#     # Lowercase columns
#     df.columns = [col.lower() for col in df.columns]

#     # Clean + null handling
#     for col in df.columns:
#         if df[col].dtype == 'object':
#             df[col] = df[col].astype(str).str.strip()
#             df[col] = df[col].fillna("unknown")
#         else:
#             df[col] = df[col].fillna(0)

#     return df
# # =========================
# # 📤 LOAD FUNCTION
# # =========================
# def load_to_postgres(df, table_name):
#     engine = get_postgres_engine()

#     with engine.connect() as conn:
#         df.to_sql(
#             table_name,
#             con=conn,
#             if_exists='replace',
#             index=False,
#             method='multi'
#         )

#     print(f"Loaded {table_name} to PostgreSQL ✅")
# # =========================
# # 🚀 MAIN ETL PIPELINE
# # =========================
# def run_etl():
#     tables = [
#         "customers",
        
#         "orders",
        
#     ]

#     for table in tables:
#         print(f"\nProcessing {table}...")

#         df = extract_table(table)
#         df = transform_data(df)
#         load_to_postgres(df, f"stg_{table}")

#     print("\n🎉 ETL PIPELINE COMPLETED SUCCESSFULLY")

# # =========================
# # ▶️ RUN SCRIPT
# # =========================
# if __name__ == "__main__":
#     print("Script started...")
#     run_etl()

import pyodbc
import pandas as pd

# =========================
# 🔗 SQL SERVER CONNECTION
# =========================
def get_sqlserver_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost,1433;"  # Use 'sqlserver' if running inside Docker container network
        "DATABASE=retail_analytics_db;"
        "UID=sa;"
        "PWD=YourStrong!Passw0rd;"
        "TrustServerCertificate=yes;"
    )

# =========================
# 📥 EXTRACT FUNCTION
# =========================
def extract_table(table_name):
    conn = get_sqlserver_connection()
    query = f"SELECT * FROM dbo.{table_name}"
    df = pd.read_sql(query, conn)
    conn.close()
    print(f"Extracted table: {table_name} ✅")
    return df

# =========================
# ▶️ RUN EXTRACTION
# =========================
if __name__ == "__main__":
    tables = ["customers", "orders"]  # Add your table names here

    for table in tables:
        df = extract_table(table)
        print(df.head())  # Preview first 5 rows