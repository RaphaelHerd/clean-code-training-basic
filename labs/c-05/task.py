# bad_cqrs.py
# ============================================================
# EXERCISE: CQRS (Command Query Responsibility Segregation)
#
# GOALS:
# - Understand why commands (write) and queries (read) should be separated.
# - Apply CQRS to decouple responsibilities.
# - Make the logic more testable and clearly structured.
#
# TASKS:
# 1) Analyze: Which functions mix Commands and Queries?
# 2) Separate:
#    - CommandHandler: "Add patient" (write)
#    - QueryHandler: "Retrieve statistics" (read)
# 3) Use separate interfaces or classes for command and query paths.
# 4) Optional: Implement tests for each path separately.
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
    """Does everything at once: Commands AND Queries -> no CQRS"""
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file

    def add_patient_and_report(self, pid, name, birthdate_str, risk):
        y, m, d = map(int, birthdate_str.split("-"))
        patient = Patient(pid, name, date(y, m, d), risk)

        # writes immediately to file
        with open(self.data_file, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([patient.pid, patient.name, patient.birthdate.isoformat(), patient.risk])

        # AND immediately generates statistics (mixes read/write)
        with open(self.data_file, "r", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        total = len(rows)
        high = sum(1 for r in rows if r[3] == "high")

        # returns mixed result
        return {"added": patient.name, "total": total, "high": high}

if __name__ == "__main__":
    svc = PatientService()
    result = svc.add_patient_and_report("p004", "Sabine Schulz", "1985-02-14", "high")
    print(result)
