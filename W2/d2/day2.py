from abc import ABC, abstractmethod


class Series(ABC):
    def __init__(self, series_id: str, patient_id: str, positions: list[float]):
        if len(positions) < 2:
            raise ValueError(
                f"Series cannot have less than 2 positions, got {len(positions)}"
            )
        self.series_id = series_id
        self.patient_id = patient_id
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

    @abstractmethod
    def describe(self) -> str:
        """Return a short description: series id, slice count"""
        return f"Series id: {self.series_id}, has {self.n_slices()} slices"


class CTSeries(Series):
    modality = "CT"

    def __init__(
        self, series_id: str, patient_id: str, positions: list[float], kernel: str
    ):
        super().__init__(series_id, patient_id, positions)
        self.kernel = kernel

    def describe(self) -> str:
        """Return a short CT description: series id, slice count and kernel"""
        return f"CT {super().describe()}, {self.kernel} kernel"


class MRISeries(Series):
    modality = "MRI"

    def __init__(
        self, series_id: str, patient_id: str, positions: list[float], sequence: str
    ):
        super().__init__(series_id, patient_id, positions)
        self.sequence = sequence

    def describe(self) -> str:
        """Return a short MRI description: series id, slice count and sequence"""
        return f"MRI {super().describe()}, {self.sequence} sequence"


class Patient:
    def __init__(self, patient_id: str):
        self.patient_id = patient_id
        self.series = []

    def add_series(self, series: Series) -> None:
        """Add a series to an existing patient. Raise an error if id's do not match."""
        if series.patient_id != self.patient_id:
            raise ValueError(
                f"Series {series.series_id} does not belong to patient {self.patient_id}, belongs to {series.patient_id}."
            )
        self.series.append(series)

    def n_series(self) -> int:
        """Return patient's amount of series."""
        return len(self.series)

    def non_uniform(self) -> list[str]:
        """Return a list of ids of non uniform series."""
        return [s.series_id for s in self.series if not s.is_uniform()]

    def describe_all(self) -> list[str]:
        """Shortly describe all series of a patient."""
        return [s.describe() for s in self.series]


def make_patient() -> Patient:
    p = Patient("P001")
    p.add_series(CTSeries("S01", "P001", [0.0, 2.5, 5.0, 7.5], "soft"))
    p.add_series(CTSeries("S02", "P001", [0.0, 1.0, 2.0, 4.0], "bone"))
    p.add_series(MRISeries("S03", "P001", [0.0, 1.5, 3.0, 4.5, 6.0], "T2"))
    return p


def test_class_series():
    raised = False
    try:
        Series("S01", "P01", [1, 2, 3, 4])
    except TypeError:
        raised = True
    assert raised, "Abstract classes cannot be made"


def test_base_methods():
    patient = make_patient()
    assert (patient.series[0].spacing()) == 2.5
    assert (patient.series[1].spacing()) is None
    assert (patient.series[2].depth()) == 6.0


def test_isinstance():
    patient = make_patient()
    assert isinstance(patient.series[0], Series)
    assert isinstance(patient.series[2], Series)
    assert not isinstance(patient.series[0], MRISeries)


def test_add_series():
    patient = make_patient()
    raised = False
    try:
        patient.add_series(CTSeries("S01", "P002", [0.0, 2.5, 5.0, 7.5], "soft"))
    except ValueError:
        raised = True
    assert patient.n_series() == 3
    assert raised, "Adding series with wrong patient id is not possible"


def test_patient_nonuniform():
    patient = make_patient()
    assert patient.non_uniform() == ["S02"]


def test_patient_describe():
    patient = make_patient()
    assert patient.describe_all() == [
        "CT Series id: S01, has 4 slices, soft kernel",
        "CT Series id: S02, has 4 slices, bone kernel",
        "MRI Series id: S03, has 5 slices, T2 sequence",
    ]


def run_tests():
    test_class_series()
    test_base_methods()
    test_isinstance()
    test_add_series()
    test_patient_nonuniform()
    test_patient_describe()
    print("All test are passed")


def main():
    patient = make_patient()
    print(patient.describe_all())


if __name__ == "__main__":
    # main()
    run_tests()
