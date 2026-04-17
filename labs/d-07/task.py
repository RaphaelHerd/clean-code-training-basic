# Scenario:
#   The Mentcare system manages different types of patients:
#     - StandardPatient
#     - EmergencyPatient
#     - Outpatient
#
#   Depending on the type, treatment priority and billing model differ.
#
# Problem:
#   The current code creates objects with if/else logic directly in the main program.
#   New patient types require changes to all places that create objects.
#
# Goal:
#   Refactor to the Factory Pattern:
#     1️⃣ Define a common base class `Patient`.
#     2️⃣ Implement concrete subclasses (`StandardPatient`, `EmergencyPatient`, `Outpatient`).
#     3️⃣ Create a `PatientFactory` that returns the appropriate object based on a type.
#     4️⃣ The client code should no longer contain if/else logic.
# ============================================================

class Patient:
    def __init__(self, pid, name, priority, billing):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.billing = billing

    def __str__(self):
        return f"{self.name} ({self.priority}, {self.billing})"

def create_patient(ptype, pid, name):
    # bad solution: direct if/else logic
    if ptype == "standard":
        return Patient(pid, name, "normal", "basic")
    elif ptype == "emergency":
        return Patient(pid, name, "high", "insurance-covered")
    elif ptype == "outpatient":
        return Patient(pid, name, "low", "per-visit")
    else:
        raise ValueError("Unknown patient type")

if __name__ == "__main__":
    patients = [
        create_patient("standard", "p001", "Max Mustermann"),
        create_patient("emergency", "p002", "Erika Musterfrau"),
        create_patient("outpatient", "p003", "Anna Schmidt"),
    ]

    for p in patients:
        print(p)
