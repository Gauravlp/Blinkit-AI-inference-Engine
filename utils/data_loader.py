import json
from pathlib import Path
from typing import Any

from utils.paths import get_data_path


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def load_contexts() -> list[dict[str, Any]]:
    return load_json(get_data_path("contexts.json"))
