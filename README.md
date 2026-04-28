# End-to-End ML Deployment System

A production-style machine learning pipeline integrating:

- FastAPI for model serving  
- MLflow for experiment tracking  
- Docker for containerization  
- Docker Compose for multi-service orchestration  

---

## Features

- REST API for inference  
- Experiment tracking with MLflow  
- Containerized deployment  
- Scalable architecture  

---

## Architecture

Client → FastAPI → MLflow → Model

## Demo

- API Docs: http://localhost:8000/docs  
- MLflow UI: http://localhost:5000

##  Run Locally

```bash
docker-compose up --build


- Swagger UI (`/docs`)
<img width="1470" height="836" alt="image" src="https://github.com/user-attachments/assets/ba16a92f-6df1-4c39-853d-21fa271e64af" />
<img width="1467" height="832" alt="image" src="https://github.com/user-attachments/assets/185e32a2-4c4d-4c4c-9eff-313c1a5029cc" />

- Schemas
<img width="1467" height="830" alt="image" src="https://github.com/user-attachments/assets/b19ef2c1-2bc6-4cd6-8f5d-17f4e47a6131" />

- Docker Demo
<img width="1280" height="832" alt="image" src="https://github.com/user-attachments/assets/4bdd2d96-39bc-4984-9904-063661e18221" />

