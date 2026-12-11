import csv
from pathlib import Path

BASE = Path(__file__).parent


def calculate_average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("list must have values in it, must not be empty")
    return sum(numbers) / len(numbers)


def slice_gaps(positions: list[float]) -> list[float]:
    """Return a list of slice gaps."""
    return [pos2 - pos1 for pos1, pos2 in zip(positions, positions[1:])]


def slice_number(path: Path) -> int:
    """Return a number of a slice."""
    return int(path.stem.split("_")[1])


def is_uniform(positions: list[float]) -> bool:
    """Calculate slice gaps and check if they are uniform."""
    if len(positions) < 2:
        raise ValueError(f"list must have 2 or more positions, got {len(positions)}")
    gaps = slice_gaps(positions)
    return min(gaps) == max(gaps)


def apply_window(value: float, center: float = 40, width: float = 400) -> float:
    """Clamp value to the window if needed"""
    if width <= 0:
        raise ValueError(f"Width must be positive, got {width}")
    lower_limit = center - width / 2
    upper_limit = center + width / 2
    return max(lower_limit, min(value, upper_limit))


def load_patients(path: Path) -> list[dict]:
    """Load patients from a CSV file and convert age and slices to int, thickness to float."""
    patients = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                age = int(row["age"])
                slices = int(row["slices"])
                thickness = float(row["thickness"])
            except ValueError as e:
                print(f"Skipping row: {row['id']} : {e}")
            else:
                patients.append(
                    {
                        "id": row["id"],
                        "age": age,
                        "modality": row["modality"],
                        "slices": slices,
                        "thickness": thickness,
                    }
                )

    return patients


def test_load_patients():
    patients = load_patients(BASE / "patients_bad.csv")
    assert len(patients) == 3, f"expected 3, got {len(patients)}"
    for patient in patients:
        assert patient.keys() == {"id", "age", "modality", "slices", "thickness"}
    ids = [p["id"] for p in patients]
    assert ids == ["P001", "P003", "P005"], f"got {ids}"


def test_calculate_average():
    assert calculate_average([2, 4]) == 3
    raised = False
    try:
        calculate_average([])
    except ValueError:
        raised = True
    assert raised, "calculate_average must reject empty list"


def test_slice_number():
    assert slice_number(Path("slice_12.dcm")) == 12
    assert isinstance(slice_number(Path("slice_3.dcm")), int)


def test_is_uniform():
    assert is_uniform([1, 2, 3, 4, 5, 6])
    assert not is_uniform([0.0, 2.5, 7.5])
    raised = False
    try:
        is_uniform([5.0])
    except ValueError:
        raised = True
    assert raised, "is_uniform must reject a list with fewer than 2 positions"


def test_slice_gaps():
    assert slice_gaps([1, 2, 3, 4, 5, 6]) == [1, 1, 1, 1, 1]
    assert slice_gaps([]) == []


def run_tests():
    test_load_patients()
    test_calculate_average()
    test_slice_number()
    test_is_uniform()
    test_slice_gaps()
    print("All tests passed")


def main():
    path = BASE / "patients_bad.csv"
    try:
        print(load_patients(path))
    except FileNotFoundError:
        print(f"File not found {path}")


if __name__ == "__main__":
    main()
    run_tests()
