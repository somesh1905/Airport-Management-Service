import os
import random
from datetime import datetime, timedelta

from .db import create_flight
from .models import FlightCreate


def seed_demo_flights(num: int = 5):
    cities = [
        ("Pune", "Delhi"),
        ("Mumbai", "Bengaluru"),
        ("Chennai", "Kolkata"),
        ("Hyderabad", "Jaipur"),
        ("Goa", "Pune"),
    ]

    now = datetime.utcnow()
    for i in range(num):
        origin, destination = random.choice(cities)
        dep = now + timedelta(hours=random.randint(2, 72))
        arr = dep + timedelta(hours=random.randint(1, 3))
        create_flight(
            FlightCreate(
                flight_number=f"AI-{100 + i}",
                origin=origin,
                destination=destination,
                departure_time=dep.isoformat() + "Z",
                arrival_time=arr.isoformat() + "Z",
                status="scheduled",
            )
        )


if __name__ == "__main__":
    seed_demo_flights(8)
    print("Seeded demo flights.")



