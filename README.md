# Behavioral Agent v1

A lightweight behavioral‑pattern anomaly detection microservice built with **FastAPI**, **Python**, and a combination of **similarity scoring** and **rule‑based signals**.  
This service evaluates transaction behavior and produces a risk score along with triggered behavioral signals.

---

## 🚀 Features

- Behavioral similarity scoring using embeddings
- Rule‑based anomaly detection (velocity, device mismatch, location mismatch, etc.)
- FastAPI microservice with a `/score` endpoint
- Fully tested with `pytest`
- Clean, modular project structure
- Docker‑ready
- CI/CD pipeline support (GitHub Actions)

---

## 📁 Project Structure

behavioral-agent_v1/
│
├── agent/
│   ├── agent.py
│   ├── model.py
│   ├── rules.py
│   └── init.py
│
├── api/
│   └── main.py
│
├── config/
│   └── raddrules.yamll
│
├── tests/
│   ├── test_agent_outputs.py
│   ├── test_rules.py
│   └── testsimilarityy.py
│
├── requirements.txt
├── Dockerfile
└── README.md

---

## ▶️ Running the API

Start the FastAPI server:

```bash
uvicorn api.main:app --reload
Open Swagger UI:
http://localhost:8000/docs
Run the full test suite:
pytest -vv
Build the Docker image:
docker build -t behavioral-agent .
Run the container:
docker run -p 8000:8000 behavioral-agent
