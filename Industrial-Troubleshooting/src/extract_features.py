import json
from pathlib import Path

import torch
from src.model import WideResNetFeatureExtractor
from src.dataset import load_category


def extract_category(category, batch_size=8):
    root = Path("categories")
    global_dir = root / "global_features"
    local_dir = root / "local_features"
    metadata_dir = root / "metadata"

    for folder in (global_dir, local_dir, metadata_dir):
        folder.mkdir(parents=True, exist_ok=True)

    global_path = global_dir / f"{category}.pt"
    local_path = local_dir / f"{category}.pt"
    metadata_path = metadata_dir / f"{category}.json"

    if global_path.exists() and local_path.exists():
        print("Features already exist. Skipping extraction.")
        return

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = WideResNetFeatureExtractor().to(device)
    model.eval()

    local_outputs = {}

    def save_layer(name):
        def hook(module, inputs, output):
            local_outputs[name] = output.detach()
        return hook

    model.backbone.layer2.register_forward_hook(save_layer("layer2"))
    model.backbone.layer3.register_forward_hook(save_layer("layer3"))

    loader = load_category(category, batch_size=batch_size)

    global_features = []
    layer2_features = []
    layer3_features = []
    image_paths = []

    with torch.inference_mode():
        for images, _ in loader:
            images = images.to(device)
            output = model(images)

            global_features.append(output["global_features"].cpu())
            layer2_features.append(local_outputs["layer2"].cpu())
            layer3_features.append(local_outputs["layer3"].cpu())

    global_tensor = torch.cat(global_features)
    layer2_tensor = torch.cat(layer2_features)
    layer3_tensor = torch.cat(layer3_features)

    image_paths = [str(path) for path, _ in loader.dataset.samples]

    torch.save(global_tensor, global_path)
    torch.save({
        "layer2": layer2_tensor,
        "layer3": layer3_tensor
    }, local_path)

    metadata = {
        "category": category,
        "image_count": len(image_paths),
        "global_shape": list(global_tensor.shape),
        "layer2_shape": list(layer2_tensor.shape),
        "layer3_shape": list(layer3_tensor.shape),
        "image_paths": image_paths
    }

    metadata_path.write_text(
        json.dumps(metadata, indent=2),
        encoding="utf-8"
    )

    print("Device:", device)
    print("Images:", len(image_paths))
    print("Global:", tuple(global_tensor.shape))
    print("Layer 2:", tuple(layer2_tensor.shape))
    print("Layer 3:", tuple(layer3_tensor.shape))
    print("Saved successfully.")


if __name__ == "__main__":
    extract_category("bottle")
