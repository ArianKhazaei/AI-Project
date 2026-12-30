from uuid import uuid4
from math import prod
import numpy as np
import pandas as pd
import torch

from app.services.dataset_splitter import split_indices

PREPARED_DATASETS = {}


def _numeric_features(frame, columns):
    if not columns:
        raise ValueError("At least one input feature must be selected")
    missing = [column for column in columns if column not in frame.columns]
    if missing:
        raise ValueError(f"Input columns not found: {missing}")
    try:
        return frame[columns].apply(pd.to_numeric, errors="raise").to_numpy(dtype=np.float32)
    except Exception as exc:
        raise ValueError(f"Input features must be numeric: {exc}")


def _classification_target(values):
    values = np.asarray(values)
    if values.ndim == 2 and values.shape[1] == 1:
        values = values.reshape(-1)
    if values.ndim != 1:
        raise ValueError("Classification target must contain one column")
    if pd.isna(values).any():
        raise ValueError("Target contains missing values")
    labels, classes = pd.factorize(values, sort=True)
    if len(classes) < 2:
        raise ValueError("Classification requires at least two classes")
    return labels.astype(np.int64), len(classes)


def _regression_target(values):
    try:
        target = np.asarray(values, dtype=np.float32)
    except Exception as exc:
        raise ValueError(f"Regression target must be numeric: {exc}")
    if target.ndim == 1:
        target = target.reshape(-1, 1)
    if target.ndim != 2:
        raise ValueError("Regression target must be a 1D or 2D array")
    return target


def _validate_values(name, values):
    if values.size == 0:
        raise ValueError(f"{name} is empty")
    if not np.isfinite(values).all():
        raise ValueError(f"{name} contains NaN or infinite values")


def _normalization_dimensions(x):
    if x.ndim == 2:
        return (0,)
    if x.ndim >= 4:
        return (0, *range(2, x.ndim))
    return tuple(range(x.ndim))


def _fit_normalization(x, method, step):
    method = str(method or "none").lower().replace("-", "_")
    if method in ("none", "off", "identity"):
        return {"method": "none"}

    dims = _normalization_dimensions(x)
    if method in ("minmax", "min_max"):
        feature_range = step.get("feature_range", [0.0, 1.0])
        if not isinstance(feature_range, (list, tuple)) or len(feature_range) != 2:
            raise ValueError("Min-Max feature_range must contain [min, max]")
        low, high = map(float, feature_range)
        if not np.isfinite([low, high]).all() or high <= low:
            raise ValueError("Invalid Min-Max feature_range")
        minimum = torch.amin(x, dim=dims, keepdim=True)
        maximum = torch.amax(x, dim=dims, keepdim=True)
        return {
            "method": "min_max", "feature_range": [low, high],
            "min_tensor": minimum, "max_tensor": maximum,
        }

    if method in ("standard", "standardization", "standardize", "z_score"):
        mean = torch.mean(x, dim=dims, keepdim=True)
        std = torch.std(x, dim=dims, keepdim=True, unbiased=False)
        return {"method": "standardization", "mean_tensor": mean, "std_tensor": std}

    raise ValueError(f"Unsupported normalization method: {method}")


def _transform_normalization(x, stats):
    method = stats["method"]
    if method == "none":
        return x
    if method == "min_max":
        minimum, maximum = stats["min_tensor"], stats["max_tensor"]
        span = maximum - minimum
        safe_span = torch.where(span == 0, torch.ones_like(span), span)
        low, high = stats["feature_range"]
        return ((x - minimum) / safe_span) * (high - low) + low
    mean, std = stats["mean_tensor"], stats["std_tensor"]
    safe_std = torch.where(std == 0, torch.ones_like(std), std)
    return (x - mean) / safe_std


def _normalization_metadata(stats):
    result = {"method": stats["method"], "fit_scope": "train"}
    for key in ("min_tensor", "max_tensor", "mean_tensor", "std_tensor"):
        if key in stats:
            result[key.replace("_tensor", "")] = (
                stats[key].detach().cpu().reshape(-1).tolist()
            )
    if "feature_range" in stats:
        result["feature_range"] = stats["feature_range"]
    return result


def _normalize_tensor(x, method, step):
    stats = _fit_normalization(x, method, step)
    return _transform_normalization(x, stats), _normalization_metadata(stats)


def _apply_operation(x, step):
    operation = str(step.get("operation", step.get("type", ""))).lower()
    if operation == "flatten":
        return torch.flatten(x, start_dim=1)

    if operation == "permute":
        dimensions = step.get("dimensions", step.get("dims"))
        sample_dimensions = x.ndim - 1
        if not isinstance(dimensions, (list, tuple)):
            raise ValueError("Permute requires a dimensions list")
        try:
            dimensions = [int(value) for value in dimensions]
        except (TypeError, ValueError):
            raise ValueError("Permute dimensions must be integers")
        expected = list(range(sample_dimensions))
        if len(dimensions) != sample_dimensions or sorted(dimensions) != expected:
            raise ValueError(f"Permute must contain each sample dimension exactly once: {expected}")
        return x.permute(0, *(dimension + 1 for dimension in dimensions))

    if operation == "reshape":
        dimensions = step.get("dimensions", step.get("dims"))
        if not isinstance(dimensions, (list, tuple)) or not dimensions:
            raise ValueError("Reshape requires a non-empty dimensions list")
        try:
            dimensions = [int(value) for value in dimensions]
        except (TypeError, ValueError):
            raise ValueError("Reshape dimensions must be integers")
        if any(d == 0 or d < -1 for d in dimensions) or dimensions.count(-1) > 1:
            raise ValueError("Invalid reshape dimensions")
        current_elements = prod(x.shape[1:])
        known_elements = prod(d for d in dimensions if d != -1)
        if -1 in dimensions:
            if known_elements == 0 or current_elements % known_elements:
                raise ValueError("Reshape element count mismatch")
            dimensions[dimensions.index(-1)] = current_elements // known_elements
        target_elements = prod(dimensions)
        if current_elements != target_elements:
            raise ValueError(
                f"Reshape element count mismatch: current sample has {current_elements} "
                f"elements, requested shape {dimensions} requires {target_elements}"
            )
        return x.reshape(x.shape[0], *dimensions)

    raise ValueError(f"Unsupported preprocessing operation: {operation}")


def _get_preprocessing_steps(preprocessing):
    if preprocessing is None:
        preprocessing = {}
    if not isinstance(preprocessing, dict):
        raise ValueError("Preprocessing configuration must be an object")
    steps = preprocessing.get("steps")
    if steps is not None:
        if not isinstance(steps, list):
            raise ValueError("Preprocessing steps must be a list")
        return steps

    steps = []
    normalization = preprocessing.get("normalization", {})
    if isinstance(normalization, str):
        normalization = {"method": normalization}
    if normalization:
        if not isinstance(normalization, dict):
            raise ValueError("Normalization configuration must be an object")
        steps.append({"type": "normalization", **normalization})
    operations = preprocessing.get("operations", [])
    if not isinstance(operations, list):
        raise ValueError("Preprocessing operations must be a list")
    steps.extend(operations)
    return steps


def _apply_preprocessing(x, preprocessing):
    steps = _get_preprocessing_steps(preprocessing)
    metadata = []
    for index, step in enumerate(steps):
        if not isinstance(step, dict):
            raise ValueError(f"Preprocessing step {index + 1} is invalid")
        step_type = str(step.get("type", step.get("operation", ""))).lower()
        if step_type in ("normalization", "normalize"):
            x, details = _normalize_tensor(x, step.get("method", "none"), step)
            metadata.append({"type": "normalization", **details})
        else:
            before_shape = list(x.shape[1:])
            x = _apply_operation(x, step)
            metadata.append({
                "type": "operation", "operation": step_type,
                "input_sample_shape": before_shape,
                "output_sample_shape": list(x.shape[1:]),
            })
        if not torch.isfinite(x).all():
            raise ValueError(f"Preprocessing step {index + 1} produced NaN or infinite values")
    return x.contiguous(), metadata


def _apply_split_preprocessing(splits, preprocessing):
    steps = _get_preprocessing_steps(preprocessing)
    metadata = []
    for index, step in enumerate(steps):
        if not isinstance(step, dict):
            raise ValueError(f"Preprocessing step {index + 1} is invalid")
        step_type = str(step.get("type", step.get("operation", ""))).lower()

        if step_type in ("normalization", "normalize"):
            method = step.get("method", "none")
            stats = _fit_normalization(splits["train"], method, step)
            for name in ("train", "validation", "test"):
                splits[name] = _transform_normalization(splits[name], stats).contiguous()
                if not torch.isfinite(splits[name]).all():
                    raise ValueError(
                        f"Normalization produced NaN or infinite values in {name}"
                    )
            metadata.append({"type": "normalization", **_normalization_metadata(stats)})
        else:
            before_shape = list(splits["train"].shape[1:])
            for name in ("train", "validation", "test"):
                splits[name] = _apply_operation(splits[name], step).contiguous()
                if not torch.isfinite(splits[name]).all():
                    raise ValueError(
                        f"Preprocessing step {index + 1} produced NaN or infinite values"
                    )
            metadata.append({
                "type": "operation", "operation": step_type,
                "input_sample_shape": before_shape,
                "output_sample_shape": list(splits["train"].shape[1:]),
            })
    return splits, metadata


def _load_numpy_arrays(content, file_format):
    try:
        loaded = np.load(pd.io.common.BytesIO(content), allow_pickle=False)
        if file_format == "npy":
            return {"data": loaded}
        try:
            return {key: loaded[key] for key in loaded.files}
        finally:
            loaded.close()
    except Exception as exc:
        raise ValueError(f"Invalid NumPy file: {exc}")


def prepare_dataset(filename, content, selection, network):
    from app.services.dataset_detector import detect_format

    file_format = detect_format(filename)
    task = network.get("task")
    layers = network.get("layers", [])

    architecture = str(network.get("architecture", "MLP")).strip().lower()
    graph = network.get("graph")
    graph_mode = architecture in ("graph", "graphstudio") or isinstance(graph, dict)

    if task not in ("classification", "regression", "unsupervised"):
        raise ValueError("Unsupported network task")

    input_neurons = None
    output_neurons = None
    graph_shape_info = None

    if graph_mode:
        if not isinstance(graph, dict):
            raise ValueError("Graph architecture requires a graph object")
        if not isinstance(graph.get("nodes"), list) or not graph["nodes"]:
            raise ValueError("Graph must contain a non-empty nodes list")
        if not isinstance(graph.get("edges"), list):
            raise ValueError("Graph edges must be a list")
    else:
        if architecture != "mlp":
            raise ValueError("Unsupported architecture for dataset preparation")
        if not isinstance(layers, list) or len(layers) < 2:
            raise ValueError("Network must contain input and output layers")

        input_layers = [
            item for item in layers if isinstance(item, dict)
            and item.get("kind") == "layer" and item.get("type") == "input"
        ]
        output_layers = [
            item for item in layers if isinstance(item, dict)
            and item.get("kind") == "layer" and item.get("type") == "output"
        ]
        if len(input_layers) != 1 or len(output_layers) != 1:
            raise ValueError("Network must contain exactly one Input and Output layer")
        try:
            input_neurons = int(input_layers[0].get("neurons", 0))
            output_neurons = int(output_layers[0].get("neurons", 0))
        except (TypeError, ValueError):
            raise ValueError("Input and Output neuron counts must be integers")
        if input_neurons < 1 or output_neurons < 1:
            raise ValueError("Input and Output layers must have at least one neuron")

    class_labels = []

    if file_format == "csv":
        try:
            frame = pd.read_csv(pd.io.common.BytesIO(content))
        except Exception as exc:
            raise ValueError(f"Invalid CSV file: {exc}")

        x_values = _numeric_features(frame, selection.get("features", []))

        if task == "unsupervised":
            y_values, target_classes = None, None
        else:
            target_column = selection.get("target")
            if not target_column or target_column not in frame.columns:
                raise ValueError("A valid target column must be selected")

            raw_target = frame[target_column].to_numpy()

            if task == "classification":
                y_values, target_classes = _classification_target(raw_target)
                _, class_index = pd.factorize(raw_target, sort=True)
                class_labels = class_index.tolist()
            else:
                y_values, target_classes = _regression_target(raw_target), None

    elif file_format in ("npy", "npz"):
        arrays = _load_numpy_arrays(content, file_format)
        input_name = selection.get("input_array")

        if not input_name or input_name not in arrays:
            raise ValueError("A valid input array must be selected")

        x_values = np.asarray(arrays[input_name])

        if x_values.ndim == 1:
            x_values = x_values.reshape(-1, 1)

        if task == "unsupervised":
            y_values, target_classes = None, None
        else:
            target_name = selection.get("target_array")

            if not target_name or target_name not in arrays:
                raise ValueError("A valid target array must be selected")

            raw_target = np.asarray(arrays[target_name])

            if task == "classification":
                y_values, target_classes = _classification_target(raw_target)
                _, class_index = pd.factorize(raw_target, sort=True)
                class_labels = class_index.tolist()
            else:
                y_values, target_classes = _regression_target(raw_target), None

    else:
        raise ValueError("Preparation currently supports CSV, NPY and NPZ")

    try:
        x_values = np.asarray(x_values, dtype=np.float32)
    except Exception as exc:
        raise ValueError(f"Input data must be numeric: {exc}")
    if x_values.ndim < 2:
        raise ValueError("Input data must include a batch dimension and sample dimensions")
    _validate_values("Input data", x_values)
    sample_count = int(x_values.shape[0])
    if y_values is not None:
        if y_values.shape[0] != sample_count:
            raise ValueError("Input and target sample counts do not match")
        _validate_values("Target data", y_values)

    training_config = network.get("training") or {}
    if not isinstance(training_config, dict):
        raise ValueError("Training configuration must be an object")
    split_config = training_config.get("split") or network.get("split") or {}
    if not isinstance(split_config, dict):
        raise ValueError("Split configuration must be an object")
    ratios = split_config.get(
        "ratios",
        {"train": 0.8, "validation": 0.2, "test": 0.0},
    )
    seed = split_config.get("seed", 42)
    try:
        seed = int(seed)
    except (TypeError, ValueError):
        raise ValueError("Split seed must be an integer")

    preprocessing_steps = _get_preprocessing_steps(
        network.get("preprocessing", {})
    )
    has_shape_operations = any(
        isinstance(step, dict)
        and str(step.get("type", step.get("operation", ""))).lower()
        not in ("normalization", "normalize")
        for step in preprocessing_steps
    )

    if not graph_mode and (
        not has_shape_operations
        and x_values.ndim == 2
        and x_values.shape[1] != input_neurons
    ):
        raise ValueError(
            f"Input dimension mismatch: data has {x_values.shape[1]} features, "
            f"but Input Layer has {input_neurons} neurons"
        )

    indices = split_indices(
        sample_count,
        ratios,
        targets=y_values if task == "classification" else None,
        stratify=(task == "classification"),
        seed=seed,
    )

    x_tensor = torch.from_numpy(np.array(x_values, dtype=np.float32, copy=True, order="C")).float()
    split_x = {
        name: x_tensor[index]
        for name, index in indices.items()
    }
    split_x, preprocessing_metadata = _apply_split_preprocessing(
        split_x, network.get("preprocessing", {})
    )

    sample_shape = list(split_x["train"].shape[1:])
    if not sample_shape or any(int(dimension) < 1 for dimension in sample_shape):
        raise ValueError(f"Invalid input sample shape: {sample_shape}")

    actual_input_neurons = int(prod(sample_shape))

    if graph_mode:
        from app.engine.graph.shapes import infer_shapes

        from app.engine.graph.schema import GraphSchema
        graph_schema = GraphSchema.from_dict(graph)
        graph_shape_info = infer_shapes(graph_schema, input_shape=sample_shape)
        graph_outputs = graph_shape_info.get("output_shapes", {})

        node_ids = {node.id for node in graph_schema.nodes}
        incoming_ids = {edge.target for edge in graph_schema.edges}
        outgoing_ids = {edge.source for edge in graph_schema.edges}

        graph_roots = node_ids - incoming_ids
        graph_sinks = node_ids - outgoing_ids

        if len(graph_roots) != 1:
            raise ValueError(
                "Graph training currently requires exactly one input root"
            )
        if len(graph_sinks) != 1:
            raise ValueError(
                "Graph training currently requires exactly one output sink"
            )

        output_node_id = next(iter(graph_sinks))
        inferred_output_shape = graph_outputs[output_node_id]
        output_shape = list(inferred_output_shape)
        if not output_shape or any(int(dimension) < 1 for dimension in output_shape):
            raise ValueError(f"Invalid graph output shape: {output_shape}")

        output_neurons = int(prod(output_shape))

        if task == "classification":
            if len(output_shape) != 1 or output_shape[0] != target_classes:
                raise ValueError(
                    "Classification graph output must be a logits vector with "
                    f"{target_classes} values; inferred output shape: {output_shape}"
                )
        elif task == "regression":
            target_sample_shape = list(y_values.shape[1:])
            if output_shape != target_sample_shape:
                raise ValueError(
                    "Regression graph output shape must match target sample shape. "
                    f"Expected {target_sample_shape}, received {output_shape}"
                )
        else:
            if output_shape != sample_shape:
                raise ValueError(
                    "Unsupervised graph output shape must match input sample shape. "
                    f"Input: {sample_shape}, output: {output_shape}"
                )

        input_neurons = actual_input_neurons

    else:
        if len(sample_shape) != 1:
            raise ValueError(
                "MLP requires one-dimensional samples. Add a preprocessing "
                f"Flatten operation. Current sample shape: {sample_shape}"
            )
        actual_input_neurons = sample_shape[0]
        if actual_input_neurons != input_neurons:
            raise ValueError(
                f"Input dimension mismatch after preprocessing: data has "
                f"{actual_input_neurons} features, but Input Layer has "
                f"{input_neurons} neurons. Final sample shape: {sample_shape}"
            )

    if y_values is not None:
        if task == "classification":
            if not graph_mode and output_neurons != target_classes:
                raise ValueError(
                    f"Output dimension mismatch: target has {target_classes} classes, "
                    f"but Output Layer has {output_neurons} neurons"
                )
            y_tensor = torch.tensor(y_values, dtype=torch.long)
        else:
            if not graph_mode and y_values.shape[1] != output_neurons:
                raise ValueError(
                    f"Output dimension mismatch: target has {y_values.shape[1]} values, "
                    f"but Output Layer has {output_neurons} neurons"
                )
            y_tensor = torch.tensor(y_values, dtype=torch.float32)
    else:
        if not graph_mode and output_neurons != actual_input_neurons:
            raise ValueError(
                "For the current unsupervised MLP setup, Output Layer must match "
                "the preprocessed Input Layer dimension"
            )
        y_tensor = None

    split_tensors = {}
    for name, split_indices_list in indices.items():
        index_tensor = torch.tensor(split_indices_list, dtype=torch.long)
        split_tensors[name] = {
            "X": split_x[name].cpu().contiguous(),
            "y": y_tensor[index_tensor].cpu().contiguous() if y_tensor is not None else None,
            "indices": split_indices_list,
            "samples": len(split_indices_list),
        }

    # Restore preprocessed samples to their original dataset order.
    full_x = torch.empty(
        (sample_count, *sample_shape),
        dtype=torch.float32,
        device="cpu",
    )
    for name, sample_indices in indices.items():
        if sample_indices:
            full_x[torch.tensor(sample_indices, dtype=torch.long)] = split_x[name].cpu()

    compute_device = "cuda" if torch.cuda.is_available() else "cpu"
    prepared_id = str(uuid4())
    PREPARED_DATASETS[prepared_id] = {
        "X": full_x.contiguous(),
        "y": y_tensor.cpu().contiguous() if y_tensor is not None else None,
        "task": task,
        "classes": class_labels,
        "filename": filename,
        "device": compute_device,
        "storage_device": "cpu",
        "sample_shape": sample_shape,
        "preprocessing": preprocessing_metadata,
        "splits": split_tensors,
        "split_indices": indices,
        "split_config": {"ratios": ratios, "seed": seed},
    }

    return {
        "prepared_id": prepared_id,
        "name": filename,
        "task": task,
        "device": compute_device,
        "storage_device": "cpu",
        "samples": sample_count,
        "input_shape": list(full_x.shape),
        "sample_shape": sample_shape,
        "target_shape": list(y_tensor.shape) if y_tensor is not None else None,
        "input_dtype": "torch.float32",
        "target_dtype": str(y_tensor.dtype) if y_tensor is not None else None,
        "input_neurons": int(actual_input_neurons),
        "output_neurons": int(output_neurons) if output_neurons is not None else None,
        "architecture": "GRAPH" if graph_mode else "MLP",
        "classes": int(target_classes) if target_classes is not None else None,
        "has_target": y_tensor is not None,
        "preprocessing": preprocessing_metadata,
        "splits": {
            name: {
                "samples": data["samples"],
                "input_shape": list(data["X"].shape),
                "target_shape": list(data["y"].shape) if data["y"] is not None else None,
            }
            for name, data in split_tensors.items()
        },
        "split_config": {"ratios": ratios, "seed": seed},
    }



