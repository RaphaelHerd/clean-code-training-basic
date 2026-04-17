# Scenario:
#   In the Mentcare system, the total costs of a treatment plan should be calculated.
#   A plan can contain both individual measures (e.g., medication, session, measurement)
#   as well as subgroups (e.g., weekly sections), which in turn
#   comprise multiple measures.
#
# Current situation:
#   The existing code calculates total costs with nested if/else branches
#   and type checks on dictionaries. This leads to an unclear and
#   poorly extensible implementation.
#
# Goal:
#   Refactor the logic using the **Composite Pattern**, so that
#   groups and individual measures can be processed via a common interface.

plan = {
    "type": "group",
    "name": "Depression plan",
    "items": [
        {"type": "med", "name": "Sertraline 50mg", "cost": 49.90},
        {"type": "session", "name": "CBT Individual", "rate_per_session": 80.0},
        {
            "type": "group",
            "name": "Monitoring week",
            "items": [
                {"type": "measure", "name": "PHQ-9", "cost": 10.0},
                {"type": "session", "name": "Group therapy", "rate_per_session": 60.0}
            ]
        }
    ]
}

def total_cost(node):
    if node["type"] == "med":
        return node["cost"]
    elif node["type"] == "session":
        return node["rate_per_session"]
    elif node["type"] == "measure":
        return node["cost"]
    elif node["type"] == "group":
        return sum(total_cost(c) for c in node["items"])
    else:
        return 0.0

if __name__ == "__main__":
    print("Total cost:", f"{total_cost(plan):.2f} €")
