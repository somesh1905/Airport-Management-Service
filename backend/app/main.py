from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from dotenv import load_dotenv

from .models import Flight, FlightCreate, Passenger, PassengerCreate, QueryRequest, QueryResponse
from . import db
from .langchain_app import natural_language_query


load_dotenv()
app = FastAPI(title="Airport Management Service", version="0.1.0")

# CORS for local frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "http://localhost:5175",
        "http://127.0.0.1:5175",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


# Flights CRUD
@app.get("/flights", response_model=List[Flight])
def list_flights():
    return db.list_flights()


@app.post("/flights", response_model=Flight)
def create_flight(flight: FlightCreate):
    return db.create_flight(flight)


@app.get("/flights/{flight_id}", response_model=Flight)
def get_flight(flight_id: str):
    flight = db.get_flight(flight_id)
    if not flight:
        raise HTTPException(status_code=404, detail="Flight not found")
    return flight


@app.put("/flights/{flight_id}", response_model=Flight)
def update_flight(flight_id: str, flight: FlightCreate):
    updated = db.update_flight(flight_id, flight)
    if not updated:
        raise HTTPException(status_code=404, detail="Flight not found")
    return updated


@app.delete("/flights/{flight_id}")
def delete_flight(flight_id: str):
    success = db.delete_flight(flight_id)
    if not success:
        raise HTTPException(status_code=404, detail="Flight not found")
    return {"deleted": True}


# Passengers CRUD
@app.get("/passengers", response_model=List[Passenger])
def list_passengers():
    print("list_passengers111111111111111")
    return db.list_passengers()


@app.post("/passengers", response_model=Passenger)
def create_passenger(passenger: PassengerCreate):
    return db.create_passenger(passenger)


@app.get("/passengers/{passenger_id}", response_model=Passenger)
def get_passenger(passenger_id: str):
    passenger = db.get_passenger(passenger_id)
    if not passenger:
        raise HTTPException(status_code=404, detail="Passenger not found")
    return passenger


@app.put("/passengers/{passenger_id}", response_model=Passenger)
def update_passenger(passenger_id: str, passenger: PassengerCreate):
    updated = db.update_passenger(passenger_id, passenger)
    if not updated:
        raise HTTPException(status_code=404, detail="Passenger not found")
    return updated


@app.delete("/passengers/{passenger_id}")
def delete_passenger(passenger_id: str):
    success = db.delete_passenger(passenger_id)
    if not success:
        raise HTTPException(status_code=404, detail="Passenger not found")
    return {"deleted": True}


# Natural Language Query
@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    results = natural_language_query(request.question)
    return QueryResponse(results=results)


