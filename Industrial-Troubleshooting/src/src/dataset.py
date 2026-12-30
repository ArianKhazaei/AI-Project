from pathlib import Path
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def load_category(category, batch_size=8):
    path = PROJECT_ROOT / "Data" / "MVTec-AD" / category / "train"

    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    dataset = datasets.ImageFolder(
        root=str(path),
        transform=transform
    )

    return DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=0
    )
