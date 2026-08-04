from utils.paths import get_prompt_path


def load_prompt(filename: str) -> str:
    path = get_prompt_path(filename)
    return path.read_text(encoding="utf-8")
