from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Any
import numpy as np

from agent.agent import BehavioralAgent


class TransactionEvent(BaseModel):
    amount: float
    merchant_mcc: int
    timestamp: str
    geo_country: str
    channel: str
    device_id: str
    hour_of_day: int


class UserContext(BaseModel):
    user_id: str
    embedding: List[float]
    max_amount_36m: float
    known_devices: List[str]
    countries_seen: List[str]
    night_activity: bool = False


class ScoreRequest(BaseModel):
    event: TransactionEvent
    user: UserContext


app = FastAPI(title="Behavioral Fraud Agent")


@app.on_event("startup")
def startup():
    app.state.agent = BehavioralAgent()


@app.post("/behavioral/score")
def score(req: ScoreRequest) -> Dict[str, Any]:
    user_emb = np.array(req.user.embedding, dtype=float).reshape(1, -1)
    user_profile = {
        "max_amount_36m": req.user.max_amount_36m,
        "known_devices": req.user.known_devices,
        "countries_seen": req.user.countries_seen,
        "night_activity": req.user.night_activity,
    }
    result = app.state.agent.score(
        event=req.event.model_dump(),
        user_embedding=user_emb,
        user_profile=user_profile,
    )
    return result
