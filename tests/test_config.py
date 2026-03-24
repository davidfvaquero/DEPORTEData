from deportedata.config import load_config


def test_load_config() -> None:
    config = load_config()
    assert config.project_name == "DEPORTEData"
    assert config.challenge in {"reto_a", "reto_b", "reto_c"}

