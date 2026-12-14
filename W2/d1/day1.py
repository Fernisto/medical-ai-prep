from dataclasses import dataclass


@dataclass
class SeriesDC:
    series_id: str
    patient_id: str
    modality: str
    positions: list[float]

    def __post_init__(self):
        if len(self.positions) < 2:
            raise ValueError(
                f"Series cannot have less than 2 positions, got {len(self.positions)}"
            )
        self.positions = sorted(self.positions)


class Series:
    """Positions of slices of a designated series for a patient and methods to check spacing"""

    def __init__(
        self, series_id: str, patient_id: str, modality: str, positions: list[float]
    ):
        if len(positions) < 2:
            raise ValueError(
                f"Series cannot have less than 2 positions, got {len(positions)}"
            )
        self.series_id = series_id
        self.patient_id = patient_id
        self.modality = modality
        self.positions = sorted(positions)

    def gaps(self) -> list[float]:
        """Return a list of slice gaps."""
        return [pos2 - pos1 for pos1, pos2 in zip(self.positions, self.positions[1:])]

    def is_uniform(self) -> bool:
        """Return True if gaps are uniform."""
        gaps = self.gaps()
        return min(gaps) == max(gaps)

    def spacing(self) -> float | None:
        """Return size of a spacing if uniform, else : None."""
        return self.gaps()[0] if self.is_uniform() else None

    def depth(self) -> float:
        """Return depth in mm."""
        return self.positions[-1] - self.positions[0]

    def n_slices(self) -> int:
        """Return a number of slices."""
        return len(self.positions)

    def summary(self) -> dict:
        """Return a summary of series as a dictionary."""
        return {
            "series_id": self.series_id,
            "patient_id": self.patient_id,
            "modality": self.modality,
            "n_slices": self.n_slices(),
            "uniform": self.is_uniform(),
            "spacing_mm": self.spacing(),
            "depth_mm": self.depth(),
        }

    def __repr__(self):
        return f"Series({self.series_id!r}, {self.patient_id!r}, {self.modality!r})"


def make_uniform_series() -> Series:
    return Series("S01", "P001", "CT", [0.0, 2.5, 5.0, 7.5])


def make_non_uniform_series() -> Series:
    return Series("S01", "P001", "CT", [0.0, 1.0, 2.0, 4.0])


def make_dataclass_series() -> SeriesDC:
    return SeriesDC("S01", "P001", "CT", [0.0, 1.0, 2.0, 4.0])


def test_series_uniform():
    unit1 = make_uniform_series()
    unit2 = make_non_uniform_series()
    assert unit1.is_uniform()
    assert not unit2.is_uniform()


def test_series_data():
    raised = False
    try:
        Series("S06", "P002", "CT", [5.0])
    except ValueError:
        raised = True
    assert raised, "incorrect data input"


def test_series_gaps():
    unit1 = make_uniform_series()
    unit2 = make_non_uniform_series()
    assert unit1.gaps() == [2.5, 2.5, 2.5]
    assert unit2.gaps() == [1.0, 1.0, 2.0]


def test_series_spacing():
    unit1 = make_uniform_series()
    unit2 = make_non_uniform_series()
    assert unit1.spacing() == 2.5
    assert unit2.spacing() is None


def test_series_nslices():
    unit1 = make_uniform_series()
    unit2 = make_non_uniform_series()
    assert unit1.n_slices() == 4
    assert unit2.n_slices() == 4


def test_series_depth():
    unit1 = make_uniform_series()
    unit2 = make_non_uniform_series()
    assert unit1.depth() == 7.5
    assert unit2.depth() == 4.0


def test_series_positions():
    unit = Series("S01", "P001", "CT", [5.0, 0.0, 2.5])
    assert unit.positions == [0.0, 2.5, 5.0]


def test_equality():
    assert make_uniform_series() != make_uniform_series()
    assert make_dataclass_series() == make_dataclass_series()


def run_tests():
    test_series_uniform()
    test_series_data()
    test_series_gaps()
    test_series_spacing()
    test_series_nslices()
    test_series_depth()
    test_series_positions()
    test_equality()
    print("All tests are passed")


def main():
    testdata = Series("S01", "P001", "CT", [0.0, 2.5, 5.0, 7.5])
    print(testdata.summary())


if __name__ == "__main__":
    # main()
    run_tests()
