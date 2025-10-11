from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import subprocess, shlex, datetime, json

app = FastAPI()

# Allow cross-origin GET requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

LOG_FILE = "agent_runs.log"
AGENT_CMD = "copilot-cli"  # You can use "llm", "claude", etc.
EMAIL = "24f3004473@ds.study.iitm.ac.in"

def log_run(task: str, output: str):
    entry = {
        "datetime": datetime.datetime.utcnow().isoformat(),
        "task": task,
        "output": output
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

@app.get("/task")
async def run_task(q: str):
    if not q:
        raise HTTPException(status_code=400, detail="Query parameter 'q' is required")
    
    # Run the CLI agent safely
    cmd = f'{AGENT_CMD} "{q}"'
    try:
        result = subprocess.run(shlex.split(cmd), capture_output=True, text=True, timeout=30)
        output = result.stdout.strip()
        log_run(q, output)
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=500, detail="Agent timed out")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent execution failed: {e}")
    
    return {
        "task": q,
        "agent": AGENT_CMD,
        "output": output,
        "email": EMAIL
    }
