from fastapi import FastAPI
import subprocess

app = FastAPI()

@app.get("/optimize")
def run_optimizer():
    output = subprocess.check_output(["python", "ai/mesh_optimizer.py"])
    return {"result": output.decode()}

@app.get("/protect")
def run_guardian():
    output = subprocess.check_output(["python", "ai/guardianNode.py"])
    return {"result": output.decode()}

@app.get("/verdict")
def run_governance():
    output = subprocess.check_output(["python", "ai/governance_ai.py"])
    return {"result": output.decode()}

@app.get("/create-orb")
def generate_orb():
    output = subprocess.check_output(["python", "apm_kernel/generate_orb.py"])
    return {"result": output.decode()}

