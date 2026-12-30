import torch
import math


def random_projection(features, output_dim=128, seed=42):
    input_dim = features.shape[-1]

    generator = torch.Generator(device="cpu")
    generator.manual_seed(seed)

    projection = torch.randn(
        input_dim,
        output_dim,
        generator=generator
    ) / math.sqrt(output_dim)

    projection = projection.to(
        device=features.device,
        dtype=features.dtype
    )

    return features @ projection
