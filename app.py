import os
import sys
from fastapi import FastAPI, Request # Import Request to fix the handshake
from fastapi.responses import FileResponse, JSONResponse

# 1. ADD THE PATH MAGIC (Ensure this is at the top)
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 2. IMPORT YOUR LOGIC
from traffic_env import TrafficEnv

# 3. CREATE THE APP (This MUST be defined before any @app.post)
app = FastAPI()
env = TrafficEnv()

# 4. NOW DEFINE THE ROUTES
@app.get("/")
async def index():
    return FileResponse("index.html")

@app.post("/reset")
async def reset():
    obs = env.reset()
    return {"observation": {"queue_counts": obs}}

@app.get("/state")
async def get_state():
    return {"observation": {"queue_counts": env.roads}}

@app.post("/step")
async def step(request: Request):
    try:
        data = await request.json()
        
        # Extract action safely
        if "action" in data:
            phase = data["action"].get("signal_phase", 0)
        else:
            phase = data.get("signal_phase", 0)

        # Run logic
        obs, reward, done = env.step(phase)
        
        # Return strict Meta-compliant structure
        return {
            "observation": {
                "queue_counts": obs
            },
            "reward": float(reward),
            "done": bool(done),
            "info": {"total_cars": sum(obs)}
        }
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": str(e)})