import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scripts.etl import extract_table


def test_extract_customers():
    df = extract_table("customers")

    # ✅ Basic checks
    assert df is not None
    assert not df.empty

    # ✅ Schema validation
    expected_columns = [
        "customer_id",
        "first_name",
        "last_name",
        "address",
        "email",
        "phone_number"
    ]

    for col in expected_columns:
        assert col in df.columns