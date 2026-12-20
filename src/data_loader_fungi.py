from pathlib import Path
import kagglehub

data_dir = Path("data/fungitastic")
data_dir.mkdir(parents=True, exist_ok=True)

if not any(data_dir.iterdir()):
    path = kagglehub.dataset_download(
        "picekl/fungitastic",
        output_dir=str(data_dir),
    )
else:
    path = str(data_dir)

print("Path to dataset files:", path)