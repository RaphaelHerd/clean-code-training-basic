# bad_mentcare.py  (INTENTIONALLY BAD)
# Violations:
# - SRP: PatientService does everything (persist, calculate risk, write reports, send "mail", CLI).
# - OCP: if/elif for output formats and notifier types -> must modify code for new formats/types.
# - LSP: FilePatientRepository.save() expects specific fields; CachedPatientRepository breaks behavior (throws on empty name),
#        and get_all() returns None instead of list depending on cache.
# - ISP: Mega-"Notifier" with email AND SMS, although implementations can only really do one.
# - DIP: PatientService depends on concrete classes (FilePatientRepository, SmtpClient) instead of abstractions.

import csv
import json
from dataclasses import dataclass, asdict
from datetime import date

# --- Domain -----------------------------------------------------

@dataclass
class Patient:
    pid: str
    name: str
    birthdate: date
    risk: str  # "low" | "medium" | "high"

# --- Infrastructure (konkret & vermischt) ----------------------

class FilePatientRepository:
    def __init__(self, path="patients.csv"):
        self.path = path

    def save(self, p: Patient):
        # Expects all fields set, otherwise Exception (rigid precondition)
        if not p.pid or not p.name:
            raise ValueError("Missing pid or name")
        with open(self.path, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow([p.pid, p.name, p.birthdate.isoformat(), p.risk])

    def get_all(self):
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                rows = list(csv.reader(f))
            result = []
            for r in rows:
                result.append(
                    Patient(pid=r[0], name=r[1], birthdate=date.fromisoformat(r[2]), risk=r[3])
                )
            return result
        except FileNotFoundError:
            return []


class CachedPatientRepository(FilePatientRepository):
    """Pseudo-cache, violates LSP: get_all can return None, save rejects certain data."""
    def __init__(self, path="patients.csv"):
        super().__init__(path)
        self._cache = None

    def save(self, p: Patient):
        if not p.name.strip():  # stricter condition than base class -> LSP violation
            raise RuntimeError("Empty name not allowed here")
        super().save(p)
        self._cache = None

    def get_all(self):
        if self._cache is None:
            # intentional error: sometimes None
            if self.path.endswith(".tmp"):
                return None
            self._cache = super().get_all()
        return self._cache


class SmtpClient:
    def send(self, to, subject, body):
        print(f"[SMTP] to={to} subj={subject} body={body}")


# "Fat" interface (ISP violation)
class Notifier:
    def send_email(self, to, subject, body): ...
    def send_sms(self, number, text): ...


class EmailNotifier(Notifier):
    def __init__(self):
        self.smtp = SmtpClient()

    def send_email(self, to, subject, body):
        self.smtp.send(to, subject, body)

    def send_sms(self, number, text):  # can't really do it
        print("[WARN] SMS not supported via EmailNotifier")


# --- Application Service (God object) --------------------------

class PatientService:
    def __init__(self):
        self.repo = CachedPatientRepository()  # DIP violation: concrete class
        self.notifier = EmailNotifier()        # DIP/ISP violation

    def register_patient(self, pid, name, birthdate, risk):
        p = Patient(pid, name, birthdate, risk)
        # Business rule inline:
        if risk == "high":
            self.notifier.send_email(
                to="alerts@hospital.local",
                subject=f"High Risk: {p.pid}",
                body=f"Patient {p.name} is HIGH risk"
            )
        self.repo.save(p)

    def monthly_report(self, fmt="csv"):
        all_patients = self.repo.get_all()
        if all_patients is None:  # necessary because of LSP violation above
            all_patients = []
        stats = {
            "count": len(all_patients),
            "high": sum(1 for p in all_patients if p.risk == "high"),
            "medium": sum(1 for p in all_patients if p.risk == "medium"),
            "low": sum(1 for p in all_patients if p.risk == "low"),
        }
        # OCP violation: format switch
        if fmt == "csv":
            with open("report.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["count", "high", "medium", "low"])
                w.writerow([stats["count"], stats["high"], stats["medium"], stats["low"]])
        elif fmt == "json":
            with open("report.json", "w", encoding="utf-8") as f:
                json.dump(stats, f)
        else:
            print("Unsupported format; printing:", stats)


# --- "CLI" together with service logic --------------------------

if __name__ == "__main__":
    svc = PatientService()
    svc.register_patient("p001", "Max Mustermann", date(1980, 1, 12), "high")
    svc.register_patient("p002", "Erika Musterfrau", date(1972, 5, 3), "low")
    svc.monthly_report(fmt="csv")
