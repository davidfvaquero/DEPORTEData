from pathlib import Path

import pandas as pd


def curate_dataset(raw_dir: Path, processed_dir: Path) -> Path:
    processed_dir.mkdir(parents=True, exist_ok=True)
    raw_files = sorted(path for path in raw_dir.iterdir() if path.is_file())

    if not raw_files:
        sample = pd.DataFrame(
            [
                {"source_file": "placeholder", "status": "pending", "notes": "Add real datasets to data/raw"},
            ]
        )
    else:
        sample = pd.DataFrame(
            [{"source_file": path.name, "status": "discovered", "notes": ""} for path in raw_files]
        )

    output_path = processed_dir / "dataset_inventory.parquet"
    sample.to_parquet(output_path, index=False)
    return output_path

