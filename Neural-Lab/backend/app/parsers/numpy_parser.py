import io
import numpy as np

MAX_ARRAY_ELEMENTS = 150_000_000

def _array_info(name, array):
    if array.dtype.hasobject:
        raise ValueError("Object arrays are not supported")

    if array.size > MAX_ARRAY_ELEMENTS:
        raise ValueError(f"Array '{name}' exceeds the element limit: {array.size:,} elements; maximum allowed: {MAX_ARRAY_ELEMENTS:,}")

    preview = array.reshape(-1)[:10].tolist()

    return {
        "name": name,
        "shape": list(array.shape),
        "dtype": str(array.dtype),
        "ndim": int(array.ndim),
        "size": int(array.size),
        "preview": preview,
    }

def parse_numpy(filename: str, content: bytes, file_format: str):
    try:
        buffer = io.BytesIO(content)

        if file_format == "npy":
            array = np.load(buffer, allow_pickle=False)
            info = _array_info("data", array)

            return {
                "name": filename,
                "format": "npy",
                "data_type": "tensor",
                "arrays": [info],
            }

        archive = np.load(buffer, allow_pickle=False)

        try:
            arrays = [_array_info(key, archive[key]) for key in archive.files]
        finally:
            archive.close()

        if not arrays:
            raise ValueError("NPZ archive contains no arrays")

        return {
            "name": filename,
            "format": "npz",
            "data_type": "tensor",
            "arrays": arrays,
        }

    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Invalid NumPy file: {exc}")
