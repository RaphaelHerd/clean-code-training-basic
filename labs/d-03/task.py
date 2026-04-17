# Scenario:
#   The Mentcare system should admit a new patient.
#   This requires calling multiple subsystems (validation, storage,
#   log writing and notification).
#
# Problem:
#   The current code calls all subsystems directly, making the
#   main logic unnecessarily complex and highly coupled.
#
# Goal:
#   Combine the calls in a central facade (e.g., `MentcareFacade`)
#   so that the main program only needs to call a single method.
#
# ============================================================

class PatientValidator:
    def validate(self, name: str, age: int, email: str) -> bool:
        if not name or age <= 0 or "@" not in email:
            raise ValueError("Invalid patient data")
        return True

class PatientRepository:
    def save(self, name: str, age: int, email: str) -> None:
        print(f"[DB] Patient saved: {name}, {age}, {email}")

class Logger:
    def write_log(self, message: str) -> None:
        print(f"[LOG] {message}")

class Mailer:
    def send_mail(self, to: str, subject: str, body: str) -> None:
        print(f"[MAIL to {to}] {subject} – {body}")

# --- Anti-Pattern: Main logic calls everything manually ---
if __name__ == "__main__":
    validator = PatientValidator()
    repo = PatientRepository()
    logger = Logger()
    mailer = Mailer()

    name, age, email = "Max Mustermann", 35, "max@example.com"

    # Too many direct calls:
    if validator.validate(name, age, email):
        repo.save(name, age, email)
        logger.write_log(f"New patient registered: {name}")
        mailer.send_mail(email, "Welcome to Mentcare", "Your registration was successful!")
