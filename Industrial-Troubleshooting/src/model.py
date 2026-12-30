
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision.models import wide_resnet50_2


class WideResNetFeatureExtractor(nn.Module):

    def __init__(self, weights_path=None, patch_size=3):
        super().__init__()

        if weights_path is None:
            weights_path = (
                Path(__file__).resolve().parents[1]
                / "weights"
                / "resnet"
                / "wide_resnet50_2.pth"
            )

        if patch_size < 1 or patch_size % 2 == 0:
            raise ValueError("patch_size must be a positive odd number")

        self.patch_size = patch_size

        self.backbone = wide_resnet50_2(weights=None)

        state_dict = torch.load(
            weights_path,
            map_location="cpu",
            weights_only=True
        )

        self.backbone.load_state_dict(state_dict)

        for parameter in self.parameters():
            parameter.requires_grad = False

        self.eval()

    def train(self, mode=True):
        super().train(mode)
        self.backbone.eval()
        return self

    def aggregate_patches(self, feature_map):
        p = self.patch_size

        return F.avg_pool2d(
            feature_map,
            kernel_size=p,
            stride=1,
            padding=p // 2,
            count_include_pad=False
        )

    @torch.no_grad()
    def forward(self, x):

        b = self.backbone

        # Backbone stem
        x = b.conv1(x)
        x = b.bn1(x)
        x = b.relu(x)
        x = b.maxpool(x)

        # Hierarchical features
        x = b.layer1(x)
        layer2_features = b.layer2(x)
        layer3_features = b.layer3(layer2_features)
        layer4_features = b.layer4(layer3_features)

        # Global Features
        global_features = F.adaptive_avg_pool2d(
            layer4_features, (1, 1)
        ).flatten(1)

        # Local Features: Patch aggregation
        local2 = self.aggregate_patches(layer2_features)
        local3 = self.aggregate_patches(layer3_features)

        # Resize to the largest feature map
        target_size = local2.shape[-2:]

        local3 = F.interpolate(
            local3,
            size=target_size,
            mode="bilinear",
            align_corners=False
        )

        # Concatenate hierarchical features
        local_features = torch.cat(
            [local2, local3],
            dim=1
        )

        return {
            "global_features": global_features,
            "feature_map": local_features,
        }
