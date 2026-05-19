import os
from src.health_app.health import Health
from src.health_app.data import save_records, load_records, get_statistics


def test_save_and_load(tmp_path):
    file = tmp_path / "test.json"

    records = [Health("Ali", 70, 1.75)]

    save_records(records, file)

    loaded = load_records(file)

    assert len(loaded) == 1
    assert loaded[0].name == "Ali"


def test_load_nonexistent():
    records = load_records("nonexistent_file.json")
    assert records == []


def test_statistics(tmp_path):
    file = tmp_path / "test.json"

    records = [
        Health("A", 50, 1.8),
        Health("B", 70, 1.75),
        Health("C", 85, 1.75),
    ]

    save_records(records, file)

    stats = get_statistics(file)

    assert stats["total_records"] == 3
    assert "avg_bmi" in stats
    assert "most_common_category" in stats
    assert "category_distribution" in stats
