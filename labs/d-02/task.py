# Scenario:
#   The Mentcare system should retrieve a patient's blood pressure.
#   However, there are two different external vendors (Vendor A and B),
#   who deliver the values in different formats.
#
# Problem:
#   The current implementation knows the details of both vendors
#   and branches vendor-specifically. This makes the code poorly maintainable,
#   not extensible and barely testable.
#
# Task:
#   Refactor the code using the Adapter Pattern.
#   The goal is a uniform interface `VitalProvider` with the method
#   `fetch_bp(patient_id) -> BloodPressure`.
#
#   Implement:
#     - A class `VendorAAdapter` for Vendor A
#     - A class `VendorBAdapter` for Vendor B
#     - A service `VitalService` that only programs against the interface.
#
# Expected behavior:
#   Both adapters deliver the same data type `BloodPressure`.
# ============================================================

from dataclasses import dataclass

@dataclass
class BloodPressure:
    systolic: int
    diastolic: int
    unit: str = "mmHg"

# --- Vendor APIs (unchangeable) ---
def vendor_a_get_bp(patient_id: str):
    return {"sys": 120, "dia": 78}  # Format Dict

def vendor_b_query(patient_id: str):
    return (16.0, 10.5)  # Format Tuple (kPa), 1 kPa ≈ 7.5 mmHg

# --- Bad implementation (to be refactored) ---
class VitalService:
    def fetch_bp_for_patient(self, patient_id: str, vendor: str) -> BloodPressure:
        if vendor == "A":
            raw = vendor_a_get_bp(patient_id)
            return BloodPressure(raw["sys"], raw["dia"])
        elif vendor == "B":
            s_kpa, d_kpa = vendor_b_query(patient_id)
            return BloodPressure(int(s_kpa * 7.5), int(d_kpa * 7.5))
        else:
            raise ValueError("Unknown vendor")

if __name__ == "__main__":
    svc = VitalService()
    print(svc.fetch_bp_for_patient("p001", "A"))
    print(svc.fetch_bp_for_patient("p001", "B"))
