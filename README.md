Adaptive Assessment AI  
AI-Driven Personalized Learning & Evaluation Platform

---

Overview

Adaptive Assessment AI is an intelligent learning platform that analyzes a student’s answered question paper, detects weak concepts using AI, and dynamically generates a personalized adaptive quiz to improve learning outcomes.

The system mimics how a human tutor evaluates mistakes, identifies conceptual gaps, and creates targeted practice — all automatically.

This project can work as:
- A standalone student learning tool
- A plug-and-play service (API) for schools, ed-tech platforms, and coaching institutes

---

Key Features

- PDF Question Paper Upload  
- AI-based Concept Extraction  
- Weak Concept Diagnosis  
- Adaptive MCQ Generation using AI  
- Timed Assessments  
- Performance Dashboard with Progress Indicators  
- Improvement & Accuracy Analysis  
- Modular API-driven architecture  

---

Innovation Highlights

- Converts static question papers into dynamic adaptive tests  
- Uses concept-level analysis instead of just marks  
- Automatically creates personalized quizzes  
- Designed for scalability as a service (SaaS / API)  
- UI simulates pre-existing learning data for realistic demos  

---

Architecture

Frontend (Streamlit)
- Upload PDF  
- Dashboard & Results  
- Adaptive Quiz UI  

Backend (FastAPI)
- /ai-generate → AI MCQ generation  
- /submit-test → Evaluation & scoring  

AI Layer (OpenRouter + OpenAI model)
- Concept-based MCQ generation  
- Strict JSON responses  

---

Tech Stack

Frontend
- Streamlit  
- HTML / CSS (custom UI styling)  

Backend
- FastAPI  
- Pydantic  

AI & ML
- OpenAI models via OpenRouter  
- Prompt-engineered MCQ generation  

Utilities
- pdfplumber – PDF parsing  
- python-dotenv – Environment variables  

---

Project Structure

```text
adaptive-ai/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── services/
│   │   ├── ai_service.py
│   │   ├── pdf_parser.py
│   │   └── concept_extractor.py
│   └── main.py
│
├── streamlit_app.py
├── requirements.txt
├── ui.css
├── dashboard.css
├── profile1.png
├── student_data.json
└── README.md
