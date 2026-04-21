import json
from typing import Dict, List, Optional


City = Dict[str, str]


_CITIES: List[City] = [
    {
        "name": "Chicago",
        "slug": "chicago",
        "country": "USA",
        "timezone": "America/Chicago",
    },
    {
        "name": "Tokyo",
        "slug": "tokyo",
        "country": "Japan",
        "timezone": "Asia/Tokyo",
    },
    {
        "name": "Berlin",
        "slug": "berlin",
        "country": "Germany",
        "timezone": "Europe/Berlin",
    },
]


def list_cities() -> List[City]:
    return list(_CITIES)


def get_city(slug: str) -> Optional[City]:
    for city in _CITIES:
        if city["slug"] == slug:
            return city
    return None


def add_city(payload: Dict[str, str]) -> City:
    required = {"name", "slug", "country", "timezone"}
    missing = sorted(required.difference(payload.keys()))
    if missing:
        raise ValueError(f"Missing fields: {', '.join(missing)}")

    existing = get_city(payload["slug"])
    if existing:
        raise ValueError(f"City with slug '{payload['slug']}' already exists")

    city = {
        "name": payload["name"],
        "slug": payload["slug"],
        "country": payload["country"],
        "timezone": payload["timezone"],
    }
    _CITIES.append(city)
    return city


def serialize(data: object) -> bytes:
    return json.dumps(data).encode("utf-8")

