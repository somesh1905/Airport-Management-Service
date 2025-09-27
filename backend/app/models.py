from pydantic import BaseModel, Field
from typing import Optional, List


class FlightBase(BaseModel):
    flight_number: str = Field(..., description="Unique flight number, e.g., AI-101")
    origin: str = Field(..., description="Origin city or airport code")
    destination: str = Field(..., description="Destination city or airport code")
    departure_time: str = Field(..., description="ISO date time or friendly date")
    arrival_time: str = Field(..., description="ISO date time or friendly date")
    status: Optional[str] = Field("scheduled", description="scheduled|boarding|departed|delayed|landed|cancelled")


class FlightCreate(FlightBase):
    pass


class Flight(FlightBase):
    id: str


class PassengerBase(BaseModel):
    first_name: str
    last_name: str
    email: Optional[str] = None
    flight_id: Optional[str] = Field(None, description="Associated flight id")


class PassengerCreate(PassengerBase):
    pass


class Passenger(PassengerBase):
    id: str


class QueryRequest(BaseModel):
    question: str


class QueryResult(BaseModel):
    type: str
    id: Optional[str] = None
    summary: str
    score: Optional[float] = None


class QueryResponse(BaseModel):
    results: List[QueryResult]



