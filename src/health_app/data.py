"""
Handles saving and loading health records using JSON.
"""

import json
from collections import Counter
from .health import Health


def save_records(records, filename="data/health_records.json"):
    """Save Health objects to JSON."""
    data = []

    for r in records:
        data.append({
            "name": r.name,
            "weight_kg": r.weight_kg,
            "height_m": r.height_m,
            "calculated_bmi": r.bmi
        })

    with open(filename, "w") as f:
        json.dump(data, f, indent=2)


def load_records(filename="data/health_records.json"):
    """Load Health objects from JSON."""
    try:
        with open(filename) as f:
            data = json.load(f)

        records = []
        for item in data:
            records.append(
                Health(
                    item["name"],
                    item["weight_kg"],
                    item["height_m"]
                )
            )

        return records

    except FileNotFoundError:
        return []


def get_statistics(filename="data/health_records.json"):
    """Return statistics from health records."""
    records = load_records(filename)

    if not records:
        return {
            "total_records": 0,
            "avg_bmi": 0,
            "most_common_category": None,
            "category_distribution": {}
        }

    total = len(records)

    avg_bmi = round(sum(r.bmi for r in records) / total, 2)

    categories = [r.get_category() for r in records]
    counter = Counter(categories)

    most_common = counter.most_common(1)[0][0]

    return {
        "total_records": total,
        "avg_bmi": avg_bmi,
        "most_common_category": most_common,
        "category_distribution": dict(counter)
    }
