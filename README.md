# Explainable Resume Matcher

An AI-powered system that matches resumes with job descriptions and explains *why* a resume fits (or doesn’t).

This project focuses not just on matching accuracy, but also on **explainability** — helping users understand which skills align, which are missing, and how the resume can be improved.

---

## Why this project?

Most resume screening tools behave like black boxes.  
This project was built to explore how **semantic AI models** can be combined with **explainable scoring** to make resume screening more transparent and useful for both candidates and recruiters.

---

## Key Features

- Semantic resume–job description matching using transformer-based embeddings  
- Explainable scoring that highlights:
  - Matching skills  
  - Missing skills  
  - Contribution to the final score  
- Resume improvement suggestions based on missing skills  
- Clean, professional UI designed like an internal hiring tool  
- FastAPI backend for scalable API-based inference  
- Dockerized backend for reproducible deployment (CPU-optimized)

---

## Tech Stack

- Python  
- Sentence Transformers  
- PyTorch (CPU)  
- FastAPI  
- Streamlit  
- Docker  

---

## System Overview

### Backend
FastAPI service that:
- Extracts text from resume PDFs  
- Generates sentence embeddings  
- Computes similarity scores  
- Produces explainable outputs  

### Frontend
Streamlit-based UI that:
- Accepts resume and job description input  
- Displays match score and skill analysis  
- Presents explanations and improvement suggestions  

---

## How to Run the Project

### Backend (FastAPI)

Run the backend locally:


uvicorn app:app --reload

## Backend will be available at:
http://localhost:8000

## Interactive API documentation:
http://localhost:8000/docs

## Frontend (Streamlit UI)
### Run the UI:
streamlit run ui.py
### The UI will be available at:
http://localhost:8501

### Running with Docker (Backend Only)

### Build the Docker image:

docker build -t resume-matcher-backend .

### Run the container:

docker run -p 8000:8000 resume-matcher-backend


### API will be accessible at:

http://localhost:8000

## What I Learned
- Working with transformer-based semantic similarity models

- Designing explainable AI outputs instead of black-box scores

- Handling real-world dependency conflicts in ML projects

- Dockerizing ML applications for reproducible deployment

- Building clean, recruiter-facing user interfaces

## Closing Note

This project was built as a learning-focused system to understand how modern NLP models can be used responsibly in hiring-related workflows.
The emphasis was on clarity, explainability, and real-world engineering practices, not just model accuracy.
