import json
from pathlib import Path


def build_rag_manifest(docs_dir: Path, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    documents = []
    for path in sorted(docs_dir.rglob("*.md")):
        documents.append(
            {
                "path": path.as_posix(),
                "title": path.stem,
            }
        )

    output_path.write_text(json.dumps(documents, indent=2), encoding="utf-8")
    return output_path

