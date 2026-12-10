from pathlib import Path
import csv
import json

BASE = Path(__file__).parent


def load_patients(path: Path) -> list[dict]:
    patients = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["age"] = int(row["age"])
            row["slices"] = int(row["slices"])
            row["thickness"] = float(row["thickness"])
            patients.append(row)
    return patients


def patient_older_fifty(records: list[dict]) -> dict[str, int]:
    """Return a dictionary of patients who are older than 50 where id is a key and age is a value."""
    return {record["id"]: record["age"] for record in records if record["age"] > 50}


def count_by_modality(records: list[dict]) -> dict[str, int]:
    count = {}
    for r in records:
        count[r["modality"]] = count.get(r["modality"], 0) + 1
    return count


def build_summary(records: list[dict]) -> dict:
    total_patients = len(records)
    by_modality = count_by_modality(records)
    average_age = sum(record["age"] for record in records) / total_patients
    older_than_50 = patient_older_fifty(records)
    summary = {
        "total_patients": total_patients,
        "by_modality": by_modality,
        "average_age": average_age,
        "older_than_50": older_than_50,
    }
    return summary


def save_summary(summary: dict, path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)


def open_summary(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    return loaded


def make_folder(path: Path) -> None:
    folder = Path(path)
    folder.mkdir(exist_ok=True)


def make_slice_files(folder: Path) -> None:
    for i in range(1, 13):
        name = f"slice_{i}.dcm"
        file = folder / name
        file.touch()


def slice_number(path: Path) -> int:
    return int(path.stem.split("_")[1])


def sort_slices_by_number(path: Path) -> list[Path]:
    return sorted(path.glob("*.dcm"), key=slice_number)


def main():
    records = load_patients(BASE / "patients.csv")
    print(f"пацієнти старших за 50: {patient_older_fifty(records)}")
    print(f"count by modality: {count_by_modality(records)}")
    summary_pre = build_summary(records)
    save_summary(summary_pre, BASE / "summary.json")
    summary_aft = open_summary(BASE / "summary.json")
    print(
        f"перевірка чи завантажене є ідентичним до відвантаженого: {summary_pre == summary_aft}"
    )
    make_folder(BASE / "scans")
    make_slice_files(BASE / "scans")
    print([p.name for p in sort_slices_by_number(BASE / "scans")])


if __name__ == "__main__":
    main()
