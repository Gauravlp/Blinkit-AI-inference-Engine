from pathlib import Path


def get_project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def get_data_path(filename: str) -> Path:
    return get_project_root() / "data" / filename


def get_prompt_path(filename: str) -> Path:
    return get_project_root() / "prompts" / filename
