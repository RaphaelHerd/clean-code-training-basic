# mod_bad.py
# ============================================================
# EXERCISE: MODULARITY (30-minute task)
#
# GOALS
# 1) Separate responsibilities (domain, persistence, reporting/alerts, CLI).
# 2) Make dependencies explicit (no globals).
# 3) Make pure domain functions (without I/O) testable.
#
# TASKS
# A) Extract the domain: "Patient" + pure function "stats(patients)".
# B) Replace file/print logic with separate classes/interfaces.
# C) Build a small "UseCase" (register_patient, produce_report),
#    that only speaks via decoupled interfaces.
# D) Move configuration/wiring into a "Composition Root".
#    (Tip: small in-memory adapters are sufficient for this exercise!)
# ============================================================

import csv
from dataclasses import dataclass
from datetime import date

PATIENTS_FILE = "data/patients.csv"   # global config (anti-modular)
ALERTS_TO = "alerts@hospital.local"   # additional global config

@dataclass
class Patient:
    pid: str
    name: str
    birthdate: date
    risk: str  # "low"|"medium"|"high"

def add_patient_cli():
    # CLI + domain + persistence + alerts mixed together
    pid = input("ID: ").strip()
    name = input("Name: ").strip()
    y, m, d = map(int, input("Birthdate (YYYY-MM-DD): ").split("-"))
    risk = input("Risk (low/medium/high): ").strip()
    p = Patient(pid, name, date(y, m, d), risk)

    # "Business rule" + I/O mixed together
    if p.risk.lower() == "high":
        print(f"[EMAIL to={ALERTS_TO}] High Risk: {p.pid} :: Patient {p.name} is HIGH risk")

    # Persistence in UI
    with open(PATIENTS_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([p.pid, p.name, p.birthdate.isoformat(), p.risk])
    print("Saved.")

def report_cli():
    # Persistence + domain + formatting mixed together
    try:
        with open(PATIENTS_FILE, "r", encoding="utf-8") as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        rows = []
    patients = [Patient(r[0], r[1], date.fromisoformat(r[2]), r[3]) for r in rows]

    # Ad-hoc domain logic
    count = len(patients)
    high = sum(1 for p in patients if p.risk == "high")
    medium = sum(1 for p in patients if p.risk == "medium")
    low = sum(1 for p in patients if p.risk == "low")

    fmt = input("Report format (text/csv): ").strip()
    if fmt == "csv":
        with open("out/report.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["count", "high", "medium", "low"])
            w.writerow([count, high, medium, low])
        print("report.csv written")
    else:
        print(f"count={count} high={high} medium={medium} low={low}")

def main():
    while True:
        print("\n1) Add patient\n2) Create report\n3) Exit")
        c = input("> ").strip()
        if c == "1":
            add_patient_cli()
        elif c == "2":
            report_cli()
        elif c == "3":
            break
        else:
            print("Invalid")

if __name__ == "__main__":
    main()
