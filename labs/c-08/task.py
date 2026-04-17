# bad_service_contract.py
# ============================================================
# EXERCISE: SERVICE CONTRACTS / METHOD DEFINITIONS
#
# GOALS:
# 1) Recognize why missing or unclear method signatures
#    lead to errors, misunderstandings and untestable code.
# 2) Refactor: define explicit methods with clear
#    parameters, return values and type annotations.
# 3) Goal: Every method should act like a "Service Contract":
#    clear, testable, understandable.
#
# TASKS:
# - Analyze what is unclear about this code.
# - Formulate clean signatures and contracts.
# - Add meaningful return values (e.g., result objects or status).
# ============================================================

# --- Example context: Mentcare mini-service for risk assessment ---

patients = []

def process(patient):
    # What does this do? Unclear!
    if "risk" not in patient:
        patient["risk"] = "low"
    if patient.get("age", 0) > 65:
        patient["risk"] = "high"
    if patient["risk"] == "high":
        print(f"ALERT! {patient['name']} is high risk")
    patients.append(patient)

# Main logic – but without clear contract between functions
def main():
    while True:
        print("\n== Mentcare Risk Service ==")
        name = input("Name: ")
        age = input("Age: ")
        if not name:
            break
        try:
            age = int(age)
        except:
            print("Invalid input.")
            continue
        p = {"name": name, "age": age}
        process(p)

if __name__ == "__main__":
    main()
