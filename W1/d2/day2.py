records = [
    {"id": "P001", "age": 54, "modality": "CT", "slices": 120, "thickness": 2.5},
    {"id": "P002", "age": 37, "modality": "MRI", "slices": 176, "thickness": 1.0},
    {"id": "P003", "age": 68, "modality": "CT", "slices": 240, "thickness": 1.25},
    {"id": "P004", "age": 45, "modality": "MRI", "slices": 160, "thickness": 1.2},
    {"id": "P005", "age": 71, "modality": "CT", "slices": 98, "thickness": 3.0},
]

positions = [0.0, 2.5, 5.0, 7.5, 10.0, 15.0, 17.5]


def enumerate_patients(records):
    patients = []
    for i, record in enumerate(records, start=1):
        patients.append(
            f"{i}. {record['id']} ({record['modality']}, {record['age']} y.o.)"
        )
    return patients


def get_modalities(records):
    return {record["modality"] for record in records}


def get_by_modality(records, modality):
    return [record for record in records if record["modality"] == modality]


def patient_slice_depth(records):
    return {record["id"]: record["slices"] * record["thickness"] for record in records}


def patient_older_fifty(records: list[dict]) -> dict[str, int]:
    """Return a dictionary of patients who are older than 50 where id is a key and age is a value."""
    return {record["id"]: record["age"] for record in records if record["age"] > 50}


def slice_gaps(positions: list[float]) -> list[float]:
    """Return a list of slice gaps."""
    return [pos2 - pos1 for pos1, pos2 in zip(positions, positions[1:])]


def is_uniform(positions: list[float]) -> bool:
    """Calculate slice gaps and check if they are uniform."""
    gaps = slice_gaps(positions)
    return min(gaps) == max(gaps)


def main(records):
    print(f"нумерований список пацієнтів:")
    print("\n".join(enumerate_patients(records)))
    print(f"get modalities: {get_modalities(records)}")
    print(f"get by modality: {get_by_modality(records, 'CT')}")
    print(f"глибина сканування в мм: {patient_slice_depth(records)}")
    print(f"пацієнти старших за 50: {patient_older_fifty(records)}")
    print(f"список відстаней між сусідніми зрізами: {slice_gaps(positions)}")
    print(f"{is_uniform(positions)}")


if __name__ == "__main__":
    main(records)
