# bad_repository.py
# ============================================================
# EXERCISE: Repository Pattern (Duration: approx. 30 minutes)
#
# GOALS:
# - Understand why direct file/DB access in the domain is problematic.
# - Decouple business logic from the persistence layer.
# - Use a repository interface that is easily mockable (e.g., for tests).
#
# TASKS:
# 1) Analyze why the class "PatientService" is poorly maintainable/testable.
# 2) Extract file access into a repository.
# 3) Define a repository interface (e.g., `PatientRepository`).
# 4) Implement a concrete class (e.g., `CsvPatientRepository`).
# 5) Refactor the service so it only uses the interface (Dependency Injection).
# ============================================================

import csv
from dataclasses import dataclass
from datetime import date

DATA_FILE = "data/patients.csv"

@dataclass
class Patient:
    pid: str
    name: str
    birthdate: date
    risk: str

class PatientService:
    """Combines business logic + persistence → no Repository Pattern."""
    def __init__(self, file_path=DATA_FILE):
        self.file_path = file_path

    def add_patient(self, pid, name, birthdate_str, risk):
        y, m, d = map(int, birthdate_str.split("-"))
        patient = Patient(pid, name, date(y, m, d), risk)

        # Persistence directly in the domain
        with open(self.file_path, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([patient.pid, patient.name, patient.birthdate.isoformat(), patient.risk])

        return f"Patient {patient.name} saved."

    def list_patients(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                rows = list(csv.reader(f))
        except FileNotFoundError:
            return []
        return [Patient(r[0], r[1], date.fromisoformat(r[2]), r[3]) for r in rows]

if __name__ == "__main__":
    svc = PatientService()
    print(svc.add_patient("p001", "Max Mustermann", "1980-01-12", "high"))
    for p in svc.list_patients():
        print(p)
