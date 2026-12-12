records = [
    {"id": "P001", "age": 54, "modality": "CT", "slices": 120, "thickness": 2.5},
    {"id": "P002", "age": 37, "modality": "MRI", "slices": 176, "thickness": 1.0},
    {"id": "P003", "age": 68, "modality": "CT", "slices": 240, "thickness": 1.25},
    {"id": "P004", "age": 45, "modality": "MRI", "slices": 160, "thickness": 1.2},
    {"id": "P005", "age": 71, "modality": "CT", "slices": 98, "thickness": 3.0},
]


def get_modalities(records):
    modalities_set = set()
    for record in records:
        modalities_set.add(record["modality"])
    return modalities_set


# def count_by_modality(records):
#    modalities = get_modalities(records)
#    count = dict()
#    for m in modalities:
#        count.update({m:(sum(1 for r in records if r["modality"] == m))})
#    return count


def count_by_modality(records):
    count = {}
    for r in records:
        count[r["modality"]] = count.get(r["modality"], 0) + 1
    return count


def get_by_modality(records, modality):
    patients = []
    for record in records:
        if record["modality"] == modality:
            patients.append(record)
    return patients


def find_most_slices(records):
    patient = records[0]
    for record in records:
        if record["slices"] > patient["slices"]:
            patient = record
    return patient


def scan_depths(records):
    scans = []
    for record in records:
        scans.append((record["id"], record["slices"] * record["thickness"]))
    return scans


def average_age(records, modality):
    total = 0
    patients = get_by_modality(records, modality)
    for patient in patients:
        total = total + patient["age"]
    age = total / len(patients)
    return age


def main(records):
    print(f"get modalities: {get_modalities(records)}")
    print(f"count by modality: {count_by_modality(records)}")
    print(f"get by modality: {get_by_modality(records, 'CT')}")
    print(f"find most  slices: {find_most_slices(records)}")
    print(f"scan_depths: {scan_depths(records)}")
    print(f"average_age: {average_age(records, 'CT')}")


if __name__ == "__main__":
    main(records)
