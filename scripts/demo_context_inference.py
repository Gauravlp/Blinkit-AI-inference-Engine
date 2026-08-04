#!/usr/bin/env python3
"""Quick CLI to test context inference against mock user profiles."""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv

from services.context_engine import ContextEngine
from utils.data_loader import load_json
from utils.paths import get_data_path


def main() -> None:
    load_dotenv(PROJECT_ROOT / ".env")

    users = load_json(get_data_path("users.json"))
    engine = ContextEngine()

    if len(sys.argv) > 1:
        user_id = sys.argv[1]
        users = [user for user in users if user["id"] == user_id]
        if not users:
            print(f"No user found with id: {user_id}")
            sys.exit(1)

    for user in users:
        result = engine.infer_context(user["behaviour"])
        print(f"\n{user['name']} ({user['id']})")
        print(json.dumps(result.to_dict(), indent=2))


if __name__ == "__main__":
    main()
