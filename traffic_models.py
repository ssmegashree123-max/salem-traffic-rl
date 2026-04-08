from pydantic import BaseModel
from typing import List

class TrafficAction(BaseModel):
    signal_phase: int

class TrafficObservation(BaseModel):
    queue_counts: List[int]

class TrafficState(BaseModel):
    observation: TrafficObservation
    reward: float
    done: bool
    info: dict