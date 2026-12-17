from medai.series import CTSeries, MRISeries, Patient
from medai.utils import count_by


def make_patient() -> Patient:
    p = Patient("P001")
    p.add_series(CTSeries("S01", "P001", [0.0, 2.5, 5.0, 7.5], "soft"))
    p.add_series(CTSeries("S02", "P001", [0.0, 1.0, 2.0, 4.0], "bone"))
    p.add_series(MRISeries("S03", "P001", [0.0, 1.5, 3.0, 4.5, 6.0], "T2"))
    return p


def main():
    patient1 = make_patient()
    print(patient1.describe_all())
    print(count_by(patient1.series, "CT"))


if __name__ == "__main__":
    main()
