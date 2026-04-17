# Scenario:
#   The Mentcare system must generate complete patient records.
#   A record contains:
#     - Patient master data
#     - Diagnoses
#     - Medications
#     - Scheduled appointments
#
# Problem:
#   The current code creates the record via a constructor with many
#   parameters. This is error-prone, poorly readable and barely extensible.
#
# Goal:
#   Refactor using the Builder Pattern:
#     1️⃣ Define a class `PatientRecord` that contains all relevant
#         fields.
#     2️⃣ Implement a builder class (`PatientRecordBuilder`),
#         that builds the object step by step.
#     3️⃣ The builder should offer methods for individual steps, e.g.:
#         - `with_diagnosis(d)`
#         - `add_medication(m)`
#         - `add_appointment(a)`
#     4️⃣ `build()` returns the finished object.
# ============================================================

class PatientRecord:
    def __init__(self, pid, name, diagnosis, medications, appointments):
        self.pid = pid
        self.name = name
        self.diagnosis = diagnosis
        self.medications = medications
        self.appointments = appointments

    def __str__(self):
        return f"{self.name} ({self.pid}): {self.diagnosis}, {len(self.medications)} medications"

# Bad code: many parameters and hard to read
p = PatientRecord(
    "p001",
    "Max Mustermann",
    "Depression, F32.1",
    ["Sertraline 50mg", "Vitamin D"],
    ["2025-11-01: Intake", "2025-11-15: Follow-up"]
)

print(p)
