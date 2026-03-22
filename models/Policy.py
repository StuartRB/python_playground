from typing import TypedDict, List


class Asset(TypedDict):
    make: str
    model: str
    year: int
    colour: str


class Policy(TypedDict):
    policy_number: str
    start_date: str
    end_date: str
    status: str
    assets: List[Asset]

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
