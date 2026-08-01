from __future__ import annotations

import importlib.util
from pathlib import Path


def test_database_module_creates_sqlite_file(tmp_path):
    module_path = Path(__file__).resolve().parents[1] / "database.py"
    spec = importlib.util.spec_from_file_location("recovery_fund_database", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)

    db = module.Database()
    db.create_tables()
    db.close()

    assert module.DB_FILE.exists()
