from pathlib import Path

SUPPORTED_FORMATS = {
    "csv", "npy", "npz",
    "xlsx", "xls",
    "json", "mat", "parquet"
}

def detect_format(filename: str) -> str:
    extension = Path(filename).suffix.lower().lstrip(".")

    if extension not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported format: .{extension}. "
            f"Supported formats: {', '.join(sorted(SUPPORTED_FORMATS))}"
        )

    return extension
