import io
import pandas as pd

def parse_csv(filename: str, content: bytes):
    try:
        frame = pd.read_csv(io.BytesIO(content))
    except Exception as exc:
        raise ValueError(f"Invalid CSV file: {exc}")

    if frame.empty or len(frame.columns) == 0:
        raise ValueError("CSV file has no usable data")

    if len(frame.columns) > 1000:
        raise ValueError("CSV contains too many columns")

    preview = frame.head(10).astype(object).where(
        frame.head(10).notna(), None
    ).values.tolist()

    return {
        "name": filename,
        "format": "csv",
        "data_type": "tabular",
        "shape": [int(frame.shape[0]), int(frame.shape[1])],
        "columns": [str(column) for column in frame.columns],
        "preview": preview,
        "missing_values": int(frame.isna().sum().sum()),
        "dtypes": [str(dtype) for dtype in frame.dtypes],
    }
