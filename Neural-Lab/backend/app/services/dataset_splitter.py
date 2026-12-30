import numpy as np


def split_indices(sample_count, ratios=None, *, targets=None, stratify=False, seed=42):
    if ratios is None:
        ratios = {"train": 0.8, "validation": 0.2, "test": 0.0}
    if not isinstance(ratios, dict):
        raise ValueError("Split ratios must be an object")

    names = ("train", "validation", "test")
    values = {}
    for name in names:
        try:
            value = float(ratios.get(name, 0))
        except (TypeError, ValueError):
            raise ValueError(f"Invalid {name} split ratio")
        if not np.isfinite(value) or value < 0 or value > 1:
            raise ValueError(f"Invalid {name} split ratio")
        values[name] = value

    if not np.isclose(sum(values.values()), 1.0, atol=1e-8):
        raise ValueError("Split ratios must sum to 1")
    if values["train"] <= 0:
        raise ValueError("Training split ratio must be greater than zero")

    try:
        sample_count = int(sample_count)
    except (TypeError, ValueError):
        raise ValueError("Sample count must be a positive integer")
    if sample_count < 1:
        raise ValueError("Dataset must contain at least one sample")

    active = [name for name in names if values[name] > 0]
    rng = np.random.default_rng(seed)

    def allocate(indices):
        count = len(indices)
        if count < len(active):
            raise ValueError("Not enough samples in a class for stratified splitting")

        proportions = np.array([values[name] for name in active], dtype=float)

        if stratify:
            remaining = count - len(active)
            exact = remaining * proportions
            floors = np.floor(exact).astype(int)
            allocation = {name: 0 for name in names}
            for name, amount in zip(active, floors):
                allocation[name] = 1 + int(amount)
            remainder = remaining - int(floors.sum())
        else:
            exact = count * proportions
            floors = np.floor(exact).astype(int)
            allocation = {name: 0 for name in names}
            for name, amount in zip(active, floors):
                allocation[name] = int(amount)
            remainder = count - int(floors.sum())

        fractions = exact - floors
        order = np.argsort(-fractions, kind="stable")
        for index in order[:remainder]:
            allocation[active[index]] += 1

        shuffled = rng.permutation(indices)
        result = {}
        offset = 0
        for name in names:
            amount = allocation[name]
            result[name] = shuffled[offset:offset + amount]
            offset += amount
        return result

    all_indices = np.arange(sample_count)
    if stratify:
        if targets is None:
            raise ValueError("Targets are required for stratified splitting")
        targets = np.asarray(targets).reshape(-1)
        if len(targets) != sample_count:
            raise ValueError("Target count does not match sample count")

        partitions = {name: [] for name in names}
        for class_value in np.unique(targets):
            class_indices = all_indices[targets == class_value]
            allocated = allocate(class_indices)
            for name in names:
                partitions[name].extend(allocated[name].tolist())

        result = {
            name: rng.permutation(partitions[name]).astype(int).tolist()
            for name in names
        }
    else:
        allocated = allocate(all_indices)
        result = {
            name: allocated[name].astype(int).tolist()
            for name in names
        }

    if not result["train"]:
        raise ValueError("Training split cannot be empty")
    return result
