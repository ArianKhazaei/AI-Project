import io
import json
import pandas as pd
from app.parsers.tabular_parser import tabular_result

def parse_json(filename: str, content: bytes):
    try:
        data = json.loads(content.decode("utf-8-sig"))

        if isinstance(data, list):
            if not data or not all(isinstance(item, dict) for item in data):
                raise ValueError("JSON must contain a non-empty list of objects")
            frame = pd.DataFrame(data)

        elif isinstance(data, dict):
            if not data or not all(
                isinstance(value, (list, tuple)) for value in data.values()
            ):
                raise ValueError("JSON object must contain column arrays")
            frame = pd.DataFrame(data)

        else:
            raise ValueError("Unsupported JSON structure")

        if any(isinstance(value, (dict, list)) for value in frame.values.flatten()):
            raise ValueError("Nested JSON values are not supported")

        return tabular_result(filename, "json", frame)

    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Invalid JSON file: {exc}")
