# End-to-End ML Deployment System

A production-style machine learning pipeline integrating:

- FastAPI for model serving  
- MLflow for experiment tracking  
- Docker for containerization  
- Docker Compose for multi-service orchestration  

---

##  Tech Stack

* FastAPI — High-performance API serving
* MLflow — Experiment tracking & model management
* Docker — Containerized environment
* Docker Compose — Multi-service orchestration
* scikit-learn — Model training

---

## Features

- REST API for inference  
- Experiment tracking with MLflow  
- Containerized deployment  
- Scalable architecture  

---

## Architecture

Client → FastAPI → MLflow → Model

##  Demo ( In Images Section )

###  API (Swagger UI)

---

###  API Schemas

---

###  MLflow Tracking UI

---

###  Docker Container Execution

---


##  Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Devil-92/fastapi-ml.git
cd fastapi-ml
```

---

### 2. Start all services

```bash
docker-compose up --build
```

---

### 3. Access services

* API Docs → http://localhost:8000/docs
* MLflow UI → http://localhost:5000

---

##  API Usage

### Endpoint

```text
POST /predict
```

### Request

```json
{
  "features": [5]
}
```

### Response

```json
{
  "prediction": 10.0
}
```

---

##  Challenges & Solutions

###  Dependency Conflicts

* Issue: `numpy` / `scikit-learn` incompatible with Docker Python version
* Fix: Use minimal dependency specification instead of strict version pinning

---

###  Docker Build Failures

* Issue: `pip freeze` captured incompatible versions
* Fix: Clean `requirements.txt` with only required libraries

---

###  MLflow Connectivity in Docker

* Issue: `localhost` not accessible inside container
* Fix: Use service name:

```python
mlflow.set_tracking_uri("http://mlflow:5000")
```

---

##  Key Learnings

* ML deployment requires **environment consistency**
* Docker solves reproducibility issues
* MLflow enables experiment tracking & versioning
* FastAPI enables scalable inference APIs
* Multi-container systems mimic real production setups

---

## 🚀Future Improvements

* Model Registry (Staging → Production workflow)
* CI/CD pipeline (GitHub Actions)
* Cloud deployment (AWS / Render)
* Monitoring & logging (Prometheus, Grafana)
* Support for multimodal models (image + text)

---

##  Conclusion

This project demonstrates a **complete ML system design**, covering:

* Training
* Tracking
* Serving
* Deployment




