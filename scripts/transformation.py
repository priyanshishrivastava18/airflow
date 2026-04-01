# # =========================
# # 🔧 TRANSFORM FUNCTIONS
# # =========================

# def transform_customers(df):
#     """
#     Transform customers table:
#     - Drop duplicates
#     - Lowercase column names
#     - Clean string columns
#     - Fill missing values
#     """
#     df = df.drop_duplicates()
    
#     # Lowercase column names
#     df.columns = [col.lower() for col in df.columns]

#     # Clean string columns
#     str_cols = ['first_name', 'last_name', 'address', 'email', 'phone_number']
#     for col in str_cols:
#         if col in df.columns:
#             df[col] = df[col].astype(str).str.strip().fillna("unknown")
    
#     # Fill numeric columns (if any) with 0
#     numeric_cols = ['customer_id']
#     for col in numeric_cols:
#         if col in df.columns:
#             df[col] = df[col].fillna(0)
    
#     return df


# def transform_orders(df):
#     """
#     Transform orders table:
#     - Drop duplicates
#     - Lowercase column names
#     - Fill missing numeric values
#     - Parse order_date as datetime
#     """
#     df = df.drop_duplicates()

#     # Lowercase column names
#     df.columns = [col.lower() for col in df.columns]

#     # Fill numeric columns
#     numeric_cols = ['order_id', 'customer_id', 'total_price']
#     for col in numeric_cols:
#         if col in df.columns:
#             df[col] = df[col].fillna(0)

#     # Convert order_date to datetime
#     if 'order_date' in df.columns:
#         df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    
#     return df

# transformation.py















# import pandas as pd

# # =========================
# # 🔧 TRANSFORM FUNCTION
# # =========================
# def transform_data(df):
#     # Drop duplicates
#     df = df.drop_duplicates()

#     # Lowercase column names
#     df.columns = [col.lower() for col in df.columns]

#     # Clean string columns and fill nulls
#     for col in df.columns:
#         if df[col].dtype == 'object':
#             df[col] = df[col].astype(str).str.strip()  # Remove spaces
#             df[col] = df[col].replace('nan', 'unknown')  # Handle 'nan' strings
#             df[col] = df[col].fillna('unknown')
#         else:
#             df[col] = df[col].fillna(0)  # Fill numeric columns with 0
#     return df

# # =========================
# # ▶️ LOAD EXTRACTED DATA
# # =========================
# if __name__ == "__main__":
#     # Option 1: Read from CSVs saved by extraction
#     # df_customers = pd.read_csv("customers.csv")
#     # df_orders = pd.read_csv("orders.csv")

#     # Option 2: If extraction function available, call it again
#     from etl import extract_table  # Make sure etl.py is in same folder
#     df_customers = extract_table("customers")
#     df_orders = extract_table("orders")

#     # =========================
#     # 🔄 APPLY TRANSFORMATION
#     # =========================
#     df_customers_clean = transform_data(df_customers)
#     df_orders_clean = transform_data(df_orders)

#     # =========================
#     # 🖨 VERIFY OUTPUT
#     # =========================
#     print("Transformed Customers:")
#     print(df_customers_clean.head())

#     print("\nTransformed Orders:")
#     print(df_orders_clean.head())

import pandas as pd
from scripts.etl import extract_table  # Make sure etl.py is in same folder

# =========================
# 🔧 TRANSFORM FUNCTION
# =========================
def transform_data(df):
    df = df.drop_duplicates()
    df.columns = [col.lower() for col in df.columns]

    for col in df.columns:
        # If column contains ANY string → treat as string column
        if df[col].apply(lambda x: isinstance(x, str)).any():
            df[col] = df[col].fillna('unknown')
            df[col] = df[col].astype(str).str.strip()
        else:
            df[col] = df[col].fillna(0)

    return df

# =========================
# 🔄 FUNCTION TO GET CLEANED DATA
# =========================
def get_transformed_data():
    df_customers = extract_table("customers")
    df_orders = extract_table("orders")

    df_customers_clean = transform_data(df_customers)
    df_orders_clean = transform_data(df_orders)

    return df_customers_clean, df_orders_clean

# =========================
# 🖨 TEST RUN
# =========================
if __name__ == "__main__":
    df_customers_clean, df_orders_clean = get_transformed_data()
    print("Transformed Customers:")
    print(df_customers_clean.head())

    print("\nTransformed Orders:")
    print(df_orders_clean.head())