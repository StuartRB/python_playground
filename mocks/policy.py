from models.Policy import Policy


def get_policy(policyNumber: str) -> Policy:
    return {
        "policy_number": policyNumber,
        "start_date": "2026-01-01",
        "end_date": "2026-01-01",
        "status": "active",
        "assets": [
            {"make": "Mercedes", "model": "GLB", "year": 2023, "colour": "gray"},
            {"make": "Audi", "model": "A3", "year": 2016, "colour": "silver"},
            {"make": "VW", "model": "T6", "year": 2016, "colour": "silver"}
        ]

    }

result = get_policy("pol-111999")
print(result)