# Federated Multi-Agent AI System

A B.Tech final-year project that demonstrates a federated multi-agent AI architecture for traffic condition prediction, weather risk assessment, emergency prioritization, and coordinated decision-making.

## 1. Project Overview

The system contains three prediction agents and one coordinator agent:

- **Traffic Agent:** Predicts traffic congestion using traffic density, average speed, accident information, and road condition.
- **Weather Agent:** Predicts weather risk using temperature, humidity, rainfall, and wind speed.
- **Emergency Agent:** Estimates emergency priority using accident severity, people involved, traffic level, and weather risk.
- **Coordinator Agent:** Combines the three agent predictions to generate an overall priority and recommendation.

A React dashboard communicates with a FastAPI backend. Federated training is implemented using Flower and PyTorch.

## 2. System Architecture

```text
                 React Dashboard
                       |
                       | HTTP API
                       v
                 FastAPI Backend
                       |
          +------------+------------+
          |            |            |
          v            v            v
     Traffic Agent Weather Agent Emergency Agent
          |            |            |
          +------------+------------+
                       |
                       v
                Coordinator Agent
                       |
                       v
              Priority and Recommendation


              Federated Learning
                       |
                Flower Server
                       |
             +---------+---------+
             |         |         |
             v         v         v
          Client 1  Client 2  Client 3
             |         |         |
             +---------+---------+
                       |
                  FedAvg Strategy
                       |
                Global Model


## 3. Federated Learning

The project uses Flower for federated model training.

| Parameter | Value |
|---|---:|
| Number of clients | 3 |
| Number of rounds | 3 |
| Local epochs | 3 |
| Batch size | 32 |
| Aggregation | FedAvg |

All three clients currently use the same traffic dataset (data/traffic.csv).

## 4. Technologies Used

- Python 3.11
- PyTorch
- Flower
- FastAPI and Uvicorn
- React and JavaScript
- Vite and CSS
- NumPy and Pandas

## 5. Project Structure

- agents/: AI prediction agents and coordinator
- backend/: FastAPI application
- data/: Synthetic datasets
- federated/: Flower server, clients and strategy
- frontend/: React dashboard
- models/: PyTorch model
- results/: Federated training results
- tests/: Project tests

## 6. Installation and Setup

Prerequisites: Python 3.11, Node.js, npm and Git.

Clone the repository:

    git clone https://github.com/priyamsingh846-crypto/federated-multi-agent-ai-system.git
    cd federated-multi-agent-ai-system

Backend setup:

    python -m venv venv

Linux:

    source venv/bin/activate

Windows PowerShell:

    venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

Start backend from the project root:

    python -m uvicorn backend.main:app --host 0.0.0.0 --port 8001

API documentation: http://127.0.0.1:8001/docs

Frontend setup in another terminal:

    cd frontend
    npm ci
    npm run dev

Frontend URL: http://localhost:5173

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Backend health |
| GET | /api/agents | Agent status |
| POST | /api/agents/traffic | Traffic prediction |
| POST | /api/agents/weather | Weather prediction |
| POST | /api/agents/emergency | Emergency prediction |
| POST | /api/decision | Coordinator decision |
| POST | /api/train | Start federated training |
| GET | /api/training/status | Training status |
| GET | /api/results | Training results |

## 8. Recorded Federated Training Results

| Round | Training Loss | Training Accuracy | Evaluation Accuracy |
|---|---:|---:|---:|
| 1 | 0.718 | 76.25% | 72.00% |
| 2 | 0.615 | 76.37% | 72.50% |
| 3 | 0.599 | 75.50% | 71.50% |

Results may vary between runs.

## 9. Limitations

- Datasets are synthetically generated, not live data.
- All three federated clients currently use the same traffic dataset.
- Predictions are experimental and must not be used for real emergency response.
- This is an academic prototype, not a production-ready system.

## 10. Future Scope

- Use separate datasets for federated clients.
- Integrate real-time traffic and weather data.
- Improve model performance using larger datasets.
- Add authentication and secure API communication.
- Deploy frontend and backend on suitable hosting.
- Add automated testing and monitoring.

## 11. Academic Project

A B.Tech final-year project demonstrating multi-agent AI, machine learning, federated learning, API development and frontend integration.
