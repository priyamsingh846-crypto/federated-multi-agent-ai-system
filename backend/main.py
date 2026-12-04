
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import threading
from agents.traffic_agent import TrafficAgent
from agents.weather_agent import WeatherAgent
from agents.emergency_agent import EmergencyAgent
from agents.coordinator import CoordinatorAgent
import subprocess
import sys
import json
import os

app = FastAPI(
    title="Federated Multi-Agent AI System",
    description="Backend API for Traffic, Weather, Emergency and Federated AI Agents",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in os.getenv(
            "FRONTEND_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173"
        ).split(",")
        if origin.strip()
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

traffic_agent = TrafficAgent()
weather_agent = WeatherAgent()
emergency_agent = EmergencyAgent()
coordinator = CoordinatorAgent()


# Separate locks prevent simultaneous access to the same agent model.
traffic_lock = threading.Lock()
weather_lock = threading.Lock()
emergency_lock = threading.Lock()


def predict_with_agent(agent, lock, **inputs):
    with lock:
        if not agent.is_trained:
            agent.train()

        return agent.predict(**inputs)


training_status = {
    "status": "not_started",
    "message": "Federated training has not started yet."
}

STATUS_FILE = "results/training_status.json"

def save_training_status():

    with open(
        STATUS_FILE,
        "w"
    ) as file:

        json.dump(
            training_status,
            file,
            indent=4
        )
def run_federated_training():

    global training_status

    processes = []

    try:
        import time

        training_status["status"] = "running"
        training_status["message"] = "Federated training is in progress."
        save_training_status()

        server = subprocess.Popen(
            [sys.executable, "-m", "federated.server"]
        )
        processes.append(server)

        time.sleep(3)

        if server.poll() is not None:
            raise RuntimeError(
                f"Flower server exited early with code {server.returncode}."
            )

        clients = []

        for client_id in range(1, 4):
            client = subprocess.Popen(
                [
                    sys.executable,
                    "-m",
                    "federated.client",
                    str(client_id)
                ]
            )
            clients.append(client)
            processes.append(client)

        server_return_code = server.wait(timeout=1800)

        if server_return_code != 0:
            raise RuntimeError(
                f"Flower server failed with exit code {server_return_code}."
            )

        for client in clients:
            client_return_code = client.wait(timeout=60)

            if client_return_code != 0:
                raise RuntimeError(
                    f"Flower client failed with exit code {client_return_code}."
                )

        training_status["status"] = "completed"
        training_status["message"] = (
            "Federated training completed successfully."
        )

    except Exception as error:

        for process in processes:
            if process.poll() is None:
                process.terminate()

        for process in processes:
            if process.poll() is None:
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()

        training_status["status"] = "failed"
        training_status["message"] = str(error)

    finally:
        save_training_status()


@app.get("/")
def root():
    return {
        "message": "Federated Multi-Agent AI System API is running."
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.post("/api/agents/traffic")
def predict_traffic(
    traffic_density: int,
    average_speed: int,
    accident: int,
    road_condition: int
):

    result = predict_with_agent(
        traffic_agent,
        traffic_lock,
        traffic_density=traffic_density,
        average_speed=average_speed,
        accident=accident,
        road_condition=road_condition
    )

    return {
        "agent": "traffic",
        "prediction": result
    }

@app.post("/api/agents/weather")
def predict_weather(
    temperature: int,
    humidity: int,
    rainfall: int,
    wind_speed: int
):

    result = predict_with_agent(
        weather_agent,
        weather_lock,
        temperature=temperature,
        humidity=humidity,
        rainfall=rainfall,
        wind_speed=wind_speed
    )

    return {
        "agent": "weather",
        "prediction": result
    }

@app.post("/api/agents/emergency")
def predict_emergency(
    accident_severity: int,
    people_involved: int,
    traffic_level: int,
    weather_risk: int
):

    result = predict_with_agent(
        emergency_agent,
        emergency_lock,
        accident_severity=accident_severity,
        people_involved=people_involved,
        traffic_level=traffic_level,
        weather_risk=weather_risk
    )

    return {
        "agent": "emergency",
        "prediction": result
    }

@app.post("/api/decision")
def make_decision(
    traffic_result: str,
    weather_result: str,
    emergency_result: str
):

    result = coordinator.make_decision(
        traffic_result=traffic_result,
        weather_result=weather_result,
        emergency_result=emergency_result
    )

    return result

@app.get("/api/agents")
def get_agents():

    return {
        "agents": [
            {
                "name": "Traffic Agent",
                "type": "traffic",
                "status": "active"
            },
            {
                "name": "Weather Agent",
                "type": "weather",
                "status": "active"
            },
            {
                "name": "Emergency Agent",
                "type": "emergency",
                "status": "active"
            },
            {
                "name": "Coordinator Agent",
                "type": "coordinator",
                "status": "active"
            }
        ]
    }

@app.post("/api/train")
def start_training():

    global training_status

    if training_status["status"] == "running":
        return {
            "status": "already_running",
            "message": "Federated training is already in progress."
        }

    training_thread = threading.Thread(
        target=run_federated_training,
        daemon=True
    )

    training_thread.start()

    return {
        "status": "started",
        "message": "Federated training started successfully."
    }

@app.get("/api/training/status")
def get_training_status():

    return training_status

@app.get("/api/results")
def get_results():

    import pandas as pd

    try:

        results = pd.read_csv(
            "results/federated_results.csv"
        )

        return {
            "results": results.to_dict(
                orient="records"
            )
        }

    except FileNotFoundError:

        return {
            "results": [],
            "message": "Training results are not available yet."
        }
