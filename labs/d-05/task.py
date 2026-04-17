# Scenario:
#   When a patient's risk status changes (low/high), several
#   components should react:
#     - Send alerts (email/push),
#     - Write an audit log,
#     - Update a dashboard.
#
# Problem:
#   The current implementation directly couples the domain logic to
#   all receivers. Each new reaction requires changes to the
#   core logic, tests are expensive.
#
# Task:
#   Refactor to the Observer Pattern:
#     1) Define an event type (e.g., RiskChangedEvent).
#     2) Define an observer interface with update(event).
#     3) Implement a subject (e.g., PatientRiskSubject) with
#        subscribe()/unsubscribe()/notify(event).
#     4) Implement concrete observers (AlertObserver, AuditObserver,
#        DashboardObserver).
#     5) The domain only triggers an event (violation of Open/Close Principle (OCP)) – without knowing the receivers.
# ============================================================

from dataclasses import dataclass

# Domain + all reactions hardwired (ANTI-PATTERN)
@dataclass
class Patient:
    pid: str
    name: str
    risk: str = "low"

class PatientService:
    def __init__(self):
        pass

    def set_risk(self, p: Patient, new_risk: str) -> None:
        old = p.risk
        p.risk = new_risk

        # Direct calls: strong coupling, no OCP
        if old != new_risk:
            self._send_alert(p, old, new_risk)
            self._write_audit(p, old, new_risk)
            self._update_dashboard(p, old, new_risk)

    # "scattered" reaction logic:
    def _send_alert(self, p, old, new):
        print(f"[ALERT] {p.pid} {p.name}: {old} -> {new}")

    def _write_audit(self, p, old, new):
        print(f"[AUDIT] Risk change for {p.pid}: {old} -> {new}")

    def _update_dashboard(self, p, old, new):
        print(f"[DASHBOARD] Update badge for {p.pid}: {new}")

if __name__ == "__main__":
    svc = PatientService()
    pat = Patient("p001", "Max Mustermann", "low")
    svc.set_risk(pat, "high")  # all reactions are hardwired in the domain
