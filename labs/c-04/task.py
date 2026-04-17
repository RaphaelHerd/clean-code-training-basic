# not_testable.py
# =================================================
# GOAL:
# - Recognize why this code is hard to unit test.
# - Refactor so that repository and mailer are injectable (Dependency Injection).
#
# TASKS:
# 1) Identify hard dependencies (file I/O, SMTP).
# 2) Extract interfaces/protocols and inject implementations.
# 3) Write tests that use fake implementations.
# =================================================

import csv
from dataclasses import dataclass
from datetime import date
import smtplib

DATA_FILE = "data/patients.csv"
ALERT_EMAIL = "alerts@hospital.local"

@dataclass
class Patient:
    pid: str
    name: str
    birthdate: date
    risk: str  # "low"|"medium"|"high"

class ReportGenerator:
    """This class is hard to test because it uses file paths and SMTP directly."""
    def __init__(self):
        self.data_file = DATA_FILE
        self.alert_email = ALERT_EMAIL

    def _load_patients(self):
        rows = []
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                rows = list(csv.reader(f))
        except FileNotFoundError:
            return []
        pts = [Patient(r[0], r[1], date.fromisoformat(r[2]), r[3]) for r in rows]
        return pts

    def _send_alert(self, subject, body):
        # direct binding to smtplib (hard to mock)
        with smtplib.SMTP("localhost") as smtp:
            msg = f"Subject: {subject}\n\n{body}"
            smtp.sendmail("noreply@local", self.alert_email, msg)

    def create_report_and_alert(self):
        patients = self._load_patients()
        high = sum(1 for p in patients if p.risk == "high")
        if high > 0:
            self._send_alert("High-risk patients", f"There are {high} high-risk patients.")
        return {"total": len(patients), "high": high}

# Example usage (hard code path on import)
if __name__ == "__main__":
    rg = ReportGenerator()
    print(rg.create_report_and_alert())
