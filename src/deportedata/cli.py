from pathlib import Path

import typer

from deportedata.config import load_config
from deportedata.pipelines.curate import curate_dataset
from deportedata.pipelines.ingest import list_raw_files
from deportedata.rag.build_corpus import build_rag_manifest

app = typer.Typer(help="CLI base para el proyecto DEPORTEData.")


@app.command("validate-config")
def validate_config() -> None:
    config = load_config()
    typer.echo(
        f"Configuracion valida: proyecto={config.project_name}, reto={config.challenge}, rag={config.rag.enabled}"
    )


@app.command("list-raw")
def list_raw() -> None:
    files = list_raw_files(Path("data/raw"))
    if not files:
        typer.echo("No hay datasets en data/raw.")
        raise typer.Exit(code=0)

    for file in files:
        typer.echo(file.as_posix())


@app.command("curate-sample")
def curate_sample() -> None:
    output = curate_dataset(Path("data/raw"), Path("data/processed"))
    typer.echo(f"Curacion base completada: {output.as_posix()}")


@app.command("build-rag")
def build_rag() -> None:
    output = build_rag_manifest(Path("docs"), Path("reports/rag_manifest.json"))
    typer.echo(f"Manifest RAG generado en {output.as_posix()}")


if __name__ == "__main__":
    app()

