import io
import numpy as np
from scipy.io import loadmat

MAX_ARRAY_ELEMENTS = 150_000_000

def _info(name, array):
    array = np.asarray(array)

    if array.dtype.hasobject:
        return None

    if array.size > MAX_ARRAY_ELEMENTS:
        raise ValueError(f"MAT array '{name}' exceeds the element limit")

    return {
        "name": str(name),
        "shape": list(array.shape),
        "dtype": str(array.dtype),
        "ndim": int(array.ndim),
        "size": int(array.size),
        "preview": array.reshape(-1)[:10].tolist(),
    }

def parse_mat(filename: str, content: bytes):
    arrays = []

    try:
        try:
            data = loadmat(io.BytesIO(content))
            for name, value in data.items():
                if not name.startswith("__") and isinstance(value, np.ndarray):
                    info = _info(name, value)
                    if info is not None:
                        arrays.append(info)

        except (NotImplementedError, ValueError):
            import h5py

            def visit(name, item):
                if isinstance(item, h5py.Dataset):
                    if item.size > MAX_ARRAY_ELEMENTS:
                        raise ValueError(
                            f"MAT array '{name}' exceeds the element limit"
                        )
                    if h5py.check_dtype(ref=item.dtype) is not None:
                        return
                    value = item[()]
                    info = _info(name, value)
                    if info is not None:
                        arrays.append(info)

            with h5py.File(io.BytesIO(content), "r") as file:
                file.visititems(visit)

        if not arrays:
            raise ValueError("MAT file contains no supported numeric arrays")

        return {
            "name": filename,
            "format": "mat",
            "data_type": "tensor",
            "arrays": arrays,
        }

    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Invalid MATLAB file: {exc}")
