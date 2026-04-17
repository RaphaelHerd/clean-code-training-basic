# Scenario:
#   The Mentcare system offers a service that delivers patient data
#   from a (simulated) slow source.
#
# Problem:
#   Each client must handle:
#     - Authentication,
#     - Caching, and
#     - Logging itself.
#
#   This creates redundancies, coupling and low maintainability.
#
# Goal:
#   Implement the Proxy Pattern:
#     - Define an interface `PatientService` with `get_patient(pid)`.
#     - Implement the real service (`RealPatientService`),
#       which works slowly.
#     - Implement a proxy (`PatientServiceProxy`) that:
#         1️⃣ Checks authentication,
#         2️⃣ Uses caching, and
#         3️⃣ Logs accesses.
#     - The client should only work with the proxy.
# ============================================================

import time

# --- slow "real" service (simulation) ---
_DB = {
    "p001": {"pid": "p001", "name": "Max Mustermann", "risk": "high"},
    "p002": {"pid": "p002", "name": "Erika Musterfrau", "risk": "low"},
}

def slow_service_call(pid: str):
    time.sleep(0.3)
    return _DB.get(pid)

# --- bad client, everything mixed ---
_CACHE = {}
AUTH_TOKEN = "secret123"

def get_patient(pid: str, token: str):
    if token != AUTH_TOKEN:
        print("[AUTH] Access denied")
        return None
    if pid in _CACHE:
        print("[CACHE] Hit:", pid)
        return _CACHE[pid]
    print("[SERVICE] Fetching patient:", pid)
    data = slow_service_call(pid)
    if data:
        _CACHE[pid] = data
        print("[LOG] Access to", pid)
    return data

if __name__ == "__main__":
    print(get_patient("p001", "secret123"))
    print(get_patient("p001", "secret123"))  # Cache hit
    print(get_patient("p002", "wrong"))      # Auth error
