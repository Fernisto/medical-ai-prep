import csv
import json
from pathlib import Path

BASE = Path(__file__).parent


def save_summary(summary: dict, path: Path) -> None:
    """Save built summary in a json file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)


def count_by(records: list[dict], key: str) -> dict[str, int]:
    """Return the number of records for each value of the given key"""
    count = {}
    for r in records:
        count[r[key]] = count.get(r[key], 0) + 1
    return count


def slice_gaps(positions: list[float]) -> list[float]:
    """Return a list of slice gaps."""
    return [pos2 - pos1 for pos1, pos2 in zip(positions, positions[1:])]


def is_uniform(positions: list[float]) -> bool:
    """Calculate slice gaps and check if they are uniform."""
    if len(positions) < 2:
        raise ValueError(f"list must have 2 or more positions, got {len(positions)}")
    gaps = slice_gaps(positions)
    return min(gaps) == max(gaps)


def parse_positions(positions: str) -> list[float]:
    """Parse semicolon-separated string in list of floats.

    Sorted in ascending order.
    Raise ValueError if any value is empty or not a number.
    """
    pos = positions.split(";")
    return sorted([float(p) for p in pos])


def load_series(path: Path) -> tuple[list[dict], list[str]]:
    """Load series from CSV file.

    return a tuple(valid_series, skipped series) valid_series
    have at least 2 parseable positions, and ids for skipped.
    """
    imported_series = []
    skipped_series = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                positions = parse_positions(row["positions"])

            except ValueError as e:
                print(f"Skipping {row['series_id']}, {e}")
                skipped_series.append(row["series_id"])
            else:
                if len(positions) >= 2:
                    imported_series.append(
                        {
                            "series_id": row["series_id"],
                            "patient_id": row["patient_id"],
                            "modality": row["modality"],
                            "positions": positions,
                        }
                    )
                else:
                    print(f"Skipping {row['series_id']}, has <2 positions")
                    skipped_series.append(row["series_id"])

    return imported_series, skipped_series


def analyze_series(series: dict) -> dict:
    """Analyze one of series.

    Includes slice count, uniformity of spacings, spacing in mm
    (None if not uniform) and scan depth in mm.
    """
    uniform = is_uniform(series["positions"])
    return {
        "series_id": series["series_id"],
        "patient_id": series["patient_id"],
        "modality": series["modality"],
        "n_slices": len(series["positions"]),
        "uniform": uniform,
        "spacing_mm": slice_gaps(series["positions"])[0] if uniform else None,
        "depth_mm": series["positions"][-1] - series["positions"][0],
    }


def build_report(analyzed_series: list[dict], skipped_series: list[str]) -> dict:
    """
    Build a summary report of analyzed and skipped series.

    Includes the number of valid series, list of skipped series ids,
    list of non uniform series, amount of series per patient and
    analysis results.
    """
    report = {
        "valid_series": len(analyzed_series),
        "skipped_series": skipped_series,
        "non_uniform": [s["series_id"] for s in analyzed_series if not s["uniform"]],
        "series_per_patient": count_by(analyzed_series, "patient_id"),
        "series": analyzed_series,
    }
    return report


def test_parse_positions():
    assert parse_positions("1;2;3;4") == [1.0, 2.0, 3.0, 4.0]
    assert parse_positions("5;0;2.5") == [0.0, 2.5, 5.0]
    for bad in ["", "1;ab", "1;;2"]:
        raised = False
        try:
            parse_positions(bad)
        except ValueError:
            raised = True
        assert raised, f"parse_position must reject {bad!r}"


def test_load_series():
    valid_series, skipped_series = load_series(BASE / "series.csv")
    valid_ids = [s["series_id"] for s in valid_series]
    assert valid_ids == ["S01", "S02", "S05"]
    assert skipped_series == ["S03", "S04", "S06"]


def test_analyze_series():
    uniform_series = {
        "series_id": "T1",
        "patient_id": "P1",
        "modality": "CT",
        "positions": [0.0, 2.5, 5.0],
    }
    non_uniform_series = {
        "series_id": "T2",
        "patient_id": "P2",
        "modality": "MRI",
        "positions": [0.0, 1.0, 3.0],
    }
    analyzed = [analyze_series(uniform_series), analyze_series(non_uniform_series)]
    assert analyzed[0]["n_slices"] == 3
    assert analyzed[0]["uniform"]
    assert analyzed[0]["spacing_mm"] == 2.5
    assert analyzed[0]["depth_mm"] == 5.0

    assert analyzed[1]["n_slices"] == 3
    assert not analyzed[1]["uniform"]
    assert analyzed[1]["spacing_mm"] is None
    assert analyzed[1]["depth_mm"] == 3.0


def test_build_report():
    valid_series, skipped_series = load_series(BASE / "series.csv")
    analyzed = [analyze_series(series) for series in valid_series]
    report = build_report(analyzed, skipped_series)
    assert report["valid_series"] == 3
    assert report["skipped_series"] == ["S03", "S04", "S06"]
    assert report["non_uniform"] == ["S02"]
    assert report["series_per_patient"] == {"P001": 1, "P002": 1, "P004": 1}


def run_tests():
    test_parse_positions()
    test_load_series()
    test_analyze_series()
    test_build_report()
    print("All tests passed")


def main():
    valid_series, skipped_series = load_series(BASE / "series.csv")
    analyzed_series = [analyze_series(s) for s in valid_series]
    print(f"imported series:\n{valid_series} \n\n skipped series:\n{skipped_series}")
    report = build_report(analyzed_series, skipped_series)
    print(report)
    save_summary(report, BASE / "report.json")


if __name__ == "__main__":
    # main()
    run_tests()
