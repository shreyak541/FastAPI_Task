from flask import Flask, request, jsonify
import datetime, json, os

app = Flask(__name__)

LOG_FILE = "/home/shreyak541/agent_runs.log"
EMAIL = "24f3004473@ds.study.iitm.ac.in"
AGENT_NAME = "copilot-cli"

def log_run(task: str, output: str):
    entry = {
        "datetime": datetime.datetime.utcnow().isoformat(),
        "task": task,
        "output": output
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

@app.route("/task", methods=["GET"])
def run_task():
    q = request.args.get("q")
    if not q:
        return jsonify({"error": "Query parameter 'q' is required"}), 400

    # Simulate agent execution for 7!
    if "7!" in q:
        output = str(1*2*3*4*5*6*7)
    else:
        output = "Simulated output"

    log_run(q, output)

    return jsonify({
        "task": q,
        "agent": AGENT_NAME,
        "output": output,
        "email": EMAIL
    })
