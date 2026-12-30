import io
import pandas as pd

def _tabular_result(filename, file_format, frame):
    if frame.empty or len(frame.columns) == 0:
        raise ValueError("File contains no usable tabular data")
    if len(frame.columns) > 1000:
        raise ValueError("File contains too many columns")

    preview_frame = frame.head(10)
    preview = preview_frame.astype(object).where(
        preview_frame.notna(), None
    ).values.tolist()

    return {
        "name": filename,
        "format": file_format,
        "data_type": "tabular",
        "shape": [int(frame.shape[0]), int(frame.shape[1])],
        "columns": [str(column) for column in frame.columns],
        "preview": preview,
        "missing_values": int(frame.isna().sum().sum()),
        "dtypes": [str(dtype) for dtype in frame.dtypes],
    }

def parse_excel(filename: str, content: bytes):
    try:
        frame = pd.read_excel(io.BytesIO(content), sheet_name=0)
        return _tabular_result(filename, "excel", frame)
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Invalid Excel file: {exc}")
