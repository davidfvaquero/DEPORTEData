from pathlib import Path

import yaml
from pydantic import BaseModel


class PathsConfig(BaseModel):
    raw_data: str
    processed_data: str
    reports: str


class PublicationConfig(BaseModel):
    dashboard_tool: str
    site_type: str


class RagConfig(BaseModel):
    enabled: bool
    corpus_path: str
    output_path: str


class ProjectConfig(BaseModel):
    project_name: str
    language: str
    challenge: str
    owner: str
    paths: PathsConfig
    publication: PublicationConfig
    rag: RagConfig


def load_config(path: str | Path = "configs/project.yaml") -> ProjectConfig:
    with Path(path).open("r", encoding="utf-8") as handle:
        return ProjectConfig(**yaml.safe_load(handle))

