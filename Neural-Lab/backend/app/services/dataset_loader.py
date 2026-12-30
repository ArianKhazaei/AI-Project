from app.services.dataset_detector import detect_format
from app.parsers.csv_parser import parse_csv
from app.parsers.numpy_parser import parse_numpy
from app.parsers.excel_parser import parse_excel
from app.parsers.json_parser import parse_json
from app.parsers.mat_parser import parse_mat
from app.parsers.parquet_parser import parse_parquet

def load_dataset(filename: str, content: bytes):
    file_format = detect_format(filename)

    if file_format == "csv":
        return parse_csv(filename, content)

    if file_format in ("npy", "npz"):
        return parse_numpy(filename, content, file_format)

    if file_format in ("xlsx", "xls"):
        return parse_excel(filename, content)

    if file_format == "json":
        return parse_json(filename, content)

    if file_format == "mat":
        return parse_mat(filename, content)

    if file_format == "parquet":
        return parse_parquet(filename, content)

    raise ValueError(f"Unsupported file format: {file_format}")
