import json
import os
from pathlib import Path
import pytest

BASE_URL = os.getenv("CONDUIT_BASE_URL", "https://realworld.app.is")
DATA_DIR = Path(__file__).parent / "data"


@pytest.fixture(scope="session")
def base_url() -> str:
    """Base URL for the Conduit application under test."""
    return BASE_URL.rstrip("/")


@pytest.fixture(scope="session")
def test_data() -> dict:
    """Load shared DDT dataset from data/test_data.json."""
    with open(DATA_DIR / "test_data.json", encoding="utf-8") as f:
        return json.load(f)
