import os
import uuid
from typing import Dict, List, Optional

from .models import Flight, FlightCreate, Passenger, PassengerCreate
from .weaviate_client import weav_client, ensure_schema, upsert_document, delete_document


# Simple in-memory stores for demo purposes
_flights: Dict[str, Flight] = {}
_passengers: Dict[str, Passenger] = {}


def _flight_to_doc(f: Flight) -> dict:
    return {
        "type": "flight",
        "id": f.id,
        "flight_number": f.flight_number,
        "origin": f.origin,
        "destination": f.destination,
        "departure_time": f.departure_time,
        "arrival_time": f.arrival_time,
        "status": f.status or "",
        "text": f"Flight {f.flight_number} from {f.origin} to {f.destination} departs {f.departure_time} and arrives {f.arrival_time}. Status: {f.status}",
    }


def _passenger_to_doc(p: Passenger) -> dict:
    return {
        "type": "passenger",
        "id": p.id,
        "first_name": p.first_name,
        "last_name": p.last_name,
        "email": p.email or "",
        "flight_id": p.flight_id or "",
        "text": f"Passenger {p.first_name} {p.last_name} email {p.email} flight {p.flight_id}",
    }


def list_flights() -> List[Flight]:
    return list(_flights.values())


def create_flight(data: FlightCreate) -> Flight:
    ensure_schema()
    flight_id = str(uuid.uuid4())
    flight = Flight(id=flight_id, **data.model_dump())
    _flights[flight_id] = flight
    upsert_document("AirportDoc", flight_id, _flight_to_doc(flight))
    return flight


def get_flight(flight_id: str) -> Optional[Flight]:
    return _flights.get(flight_id)


def update_flight(flight_id: str, data: FlightCreate) -> Optional[Flight]:
    if flight_id not in _flights:
        return None
    flight = Flight(id=flight_id, **data.model_dump())
    _flights[flight_id] = flight
    upsert_document("AirportDoc", flight_id, _flight_to_doc(flight))
    return flight


def delete_flight(flight_id: str) -> bool:
    if flight_id in _flights:
        del _flights[flight_id]
        delete_document("AirportDoc", flight_id)
        return True
    return False


def list_passengers() -> List[Passenger]:
    return list(_passengers.values())


def create_passenger(data: PassengerCreate) -> Passenger:
    ensure_schema()
    passenger_id = str(uuid.uuid4())
    passenger = Passenger(id=passenger_id, **data.model_dump())
    _passengers[passenger_id] = passenger
    upsert_document("AirportDoc", passenger_id, _passenger_to_doc(passenger))
    return passenger


def get_passenger(passenger_id: str) -> Optional[Passenger]:
    return _passengers.get(passenger_id)


def update_passenger(passenger_id: str, data: PassengerCreate) -> Optional[Passenger]:
    if passenger_id not in _passengers:
        return None
    passenger = Passenger(id=passenger_id, **data.model_dump())
    _passengers[passenger_id] = passenger
    upsert_document("AirportDoc", passenger_id, _passenger_to_doc(passenger))
    return passenger


def delete_passenger(passenger_id: str) -> bool:
    if passenger_id in _passengers:
        del _passengers[passenger_id]
        delete_document("AirportDoc", passenger_id)
        return True
    return False


