# Scenario:
#   The system manages patient appointments. The current implementation
#   calls the logic directly and branches via if/else.
#
# Goal:
#   Refactor using the Command Pattern:
#     1) Define an interface `Command` with `execute()`.
#     2) Implement commands:
#          - `ScheduleAppointment`
#          - `CancelAppointment`
#     3) Implement a `CommandBus` (Invoker) that executes commands.
#     4) Implement `AppointmentBook` (Receiver) with the actual logic.
#
# ============================================================

from datetime import datetime

APPTS = {}  # pid -> {"when": datetime, "reason": str}

def handle(action: str, pid: str, when: str | None = None, reason: str | None = None):
    print(f"[ACTION] {action} for {pid}")
    if action == "schedule":
        APPTS[pid] = {"when": datetime.fromisoformat(when), "reason": reason or ""}
        print("[LOG] Appointment created")
    elif action == "cancel" and pid in APPTS:
        del APPTS[pid]
        print("[LOG] Appointment deleted")

if __name__ == "__main__":
    handle("schedule", "p001", "2025-11-01T09:00", "Intake")
    handle("cancel", "p001")
    print("Appointments:", APPTS)
