def parse_positions(positions: str) -> list[float]:
    """Parse semicolon-separated string in list of floats.

    Sorted in ascending order.
    Raise ValueError if any value is empty or not a number.
    """
    pos = positions.split(";")
    return sorted([float(p) for p in pos])


def count_by(records: list[dict], key: str) -> dict[str, int]:
    """Return the number of records for each value of the given key"""
    count = {}
    for r in records:
        count[r[key]] = count.get(r[key], 0) + 1
    return count
