from pathlib import Path

from deportedata.pipelines.curate import curate_dataset


def test_curate_creates_output(tmp_path: Path) -> None:
    raw_dir = tmp_path / "raw"
    processed_dir = tmp_path / "processed"
    raw_dir.mkdir()

    output = curate_dataset(raw_dir, processed_dir)

    assert output.exists()
    assert output.suffix == ".parquet"

