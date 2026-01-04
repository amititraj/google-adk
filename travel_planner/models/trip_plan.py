from datetime import date
from typing import List
from pydantic import BaseModel, Field

class TripPlan(BaseModel):
    start_place: str = Field(..., description="Starting location of the trip")
    destination: str = Field(..., description="Destination of the trip")
    start_date: date = Field(..., description="Trip start date")
    end_date: date = Field(..., description="Trip end date")
    num_days: int = Field(..., ge=1, description="Number of days for the trip")
    adults: int = Field(..., ge=1, description="Number of adults travelling")
    children: int = Field(..., ge=0, description="Number of children travelling")
    budget_type: str = Field(..., description="Budget type (Economic, Standard, Luxury, Custom)")
    activities: List[str] = Field(default_factory=list, description="List of activities planned")

    def to_dict(self): 
        return { 
            "start_place": self.start_place, 
            "destination": self.destination, 
            "start_date": str(self.start_date), 
            "end_date": str(self.end_date), 
            "num_days": self.num_days,
            "adults": self.adults, 
            "children": self.children, 
            "budget_type": self.budget_type, 
            "activities": self.activities, 
            }

    