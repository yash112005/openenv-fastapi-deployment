from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Action(BaseModel):
    value: int

env_state = {"state": 0}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/reset")
def reset():
    env_state["state"] = 0
    return {"state": env_state["state"]}

@app.post("/step")
def step(action: Action):
    env_state["state"] += action.value
    return {
        "state": env_state["state"],
        "reward": action.value * 2
    }