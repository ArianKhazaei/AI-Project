import io
import pandas as pd
from app.parsers.tabular_parser import tabular_result

def parse_parquet(filename: str, content: bytes):
    try:
        frame = pd.read_parquet(io.BytesIO(content), engine="pyarrow")
        return tabular_result(filename, "parquet", frame)
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Invalid Parquet file: {exc}")
