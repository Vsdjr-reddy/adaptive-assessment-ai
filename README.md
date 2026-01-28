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
```
---
How to Run the Project Locally

Follow the steps below to run the Adaptive Assessment AI system on your local machine.

Step 1: Clone the Repository

-git clone https://github.com/YOUR_USERNAME/adaptive-assessment-ai.git
 cd adaptive-assessment-ai




Step 2: Create a Virtual Environment

-python3 -m venv .venv

-Activate it:

-macOS / Linux

 source .venv/bin/activate

-Windows

 .venv\Scripts\activate




Step 3: Install Required Packages

-pip install -r requirements.txt




Step 4: Configure Environment Variables

-Create a file named .env in the project root directory and add:

  OPENROUTER_API_KEY=your_openrouter_api_key





Step 5: Run the Backend Server

-Start the FastAPI backend:

  uvicorn app.main:app --reload --port 8001

-The backend API will be available at:

  http://127.0.0.1:8001




Step 6: Run the Frontend Application

-Open a new terminal (keep the backend running), then execute:

  streamlit run streamlit_app.py

-The frontend interface will open automatically in your browser at:

  http://localhost:8501

Step 7: Test the Full Flow
	1.	Log in as a student
	2.	Open the dashboard
	3.	Upload an answered question paper (PDF)
	4.	View detected weak concepts
	5.	Attempt the AI-generated adaptive quiz
	6.	View results and performance summary
---
