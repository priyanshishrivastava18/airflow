from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:postgres@localhost:5433/retail_analytics_db"
)
try:
    conn = engine.connect()
    print("Connected to PostgreSQL ✅")
    conn.close()
except Exception as e:
    print("Connection Failed ❌")
    print(e)