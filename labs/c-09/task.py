# bad_hex_mentcare.py
# ============================================================
# EXERCISE: Hexagonal Architecture (Ports & Adapters)
#
# GOALS
# 1) Decouple business logic (domain + use-cases) from infrastructure (I/O).
# 2) Invert dependencies via ports (interfaces).
# 3) Achieve testability via interchangeable adapters (Repo, Notifier, Clock).
#
# TASKS
# A) Identify mixing: CLI, time, storage, notification in one class.
# B) Extract ports: AppointmentRepository, Notifier, Clock.
# C) Build use cases:
#    - schedule_appointment(pid, when_iso, reason)
#    - send_imminent_reminders()  (Reminder < 24h)
# D) Implement simple in-memory adapters + print-notifier.
# ============================================================

from dataclasses import dataclass
from datetime import datetime, timedelta
import json
import os

DATA_FILE = "appointments.json"  # hard infrastructure dependency

@dataclass
class Appointment:
    patient_id: str
    when: datetime
    reason: str

class MentcareApp:  # does everything: domain, persistence, time, UI, notifier
    def __init__(self):
        self.storage = DATA_FILE
        if not os.path.exists(self.storage):
            with open(self.storage, "w", encoding="utf-8") as f:
                json.dump([], f)

    def _now(self):
        return datetime.now()  # hard time reference -> hard to test

    def _load(self):
        with open(self.storage, "r", encoding="utf-8") as f:
            raw = json.load(f)
        appts = []
        for a in raw:
            appts.append(Appointment(a["patient_id"], datetime.fromisoformat(a["when"]), a["reason"]))
        return appts

    def _save(self, appts):
        with open(self.storage, "w", encoding="utf-8") as f:
            json.dump([{"patient_id": a.patient_id, "when": a.when.isoformat(), "reason": a.reason} for a in appts], f)

    def schedule_and_maybe_notify(self, patient_id: str, when_iso: str, reason: str):
        # Use-case + time + persistence + notification mixed
        appts = self._load()
        when_dt = datetime.fromisoformat(when_iso)
        appts.append(Appointment(patient_id, when_dt, reason))
        self._save(appts)
        print("OK saved.")  # "Notifier" is implicitly the console

        # Reminder logic immediately (instead of separate use-case)
        if 0 <= (when_dt - self._now()).total_seconds() <= 24 * 3600:
            print(f"[REMINDER] Patient {patient_id}: Appointment in <24h ({when_iso}) - {reason}")

    def list_appointments(self):
        for a in self._load():
            print(f"{a.patient_id} @ {a.when.isoformat()} - {a.reason}")

def main():
    app = MentcareApp()
    while True:
        print("\n1) Create appointment  2) Show appointments  3) Exit")
        c = input("> ").strip()
        if c == "1":
            pid = input("Patient ID: ").strip()
            when_iso = input("Time (YYYY-MM-DDTHH:MM): ").strip()
            reason = input("Reason: ").strip()
            app.schedule_and_maybe_notify(pid, when_iso, reason)
        elif c == "2":
            app.list_appointments()
        elif c == "3":
            break
        else:
            print("Invalid")

if __name__ == "__main__":
    main()
