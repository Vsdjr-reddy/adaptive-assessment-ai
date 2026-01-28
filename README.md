Adaptive Assessment AI
AI-Driven Personalized Learning & Evaluation Platform
Overview
Adaptive Assessment AI is an intelligent learning platform that analyzes a student’s answered question paper, detects weak concepts using AI, and dynamically generates a personalized adaptive quiz to improve learning outcomes.
The system mimics how a human tutor evaluates mistakes, identifies conceptual gaps, and creates targeted practice — all automatically.

This project can work as:
	•	A standalone student learning tool
	•	A plug-and-play service (API) for schools, ed-tech platforms, and coaching institutes
Key Features
	•	 PDF Question Paper Upload
	•	AI-based Concept Extraction
	•	Weak Concept Diagnosis
	•	 Adaptive MCQ Generation using AI
	•	Timed Assessments
	•	Performance Dashboard with Progress Indicators
	•	Improvement & Accuracy Analysis
	•	Modular API-driven architecture
Innovation Highlights
	•	Converts static question papers into dynamic adaptive tests
	•	Uses concept-level analysis instead of just marks
	•	Automatically creates personalized quizzes
	•	Designed for scalability as a service (SaaS / API)
	•	UI simulates pre-existing learning data for realistic demos
Architecture

Frontend (Streamlit)
│
├── Upload PDF
├── Dashboard & Results
├── Adaptive Quiz UI
│
Backend (FastAPI)
│
├── /ai-generate       → AI MCQ generation
├── /submit-test       → Evaluation & scoring
│
AI Layer (OpenRouter + OpenAI model)
│
├── Concept-based MCQ generation
├── Strict JSON responses

Tech Stack

Frontend
	•	Streamlit
	•	HTML / CSS (custom UI styling)
Backend
	•	FastAPI
	•	Pydantic
AI & ML
	•	OpenAI models via OpenRouter
	•	Prompt-engineered MCQ generation
Utilities
	•	pdfplumber – PDF parsing
	•	python-dotenv – Environment variables

Project Structure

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

Step-by-Step: How to Run Locally

1.Clone the Repository
git clone https://github.com/YOUR_USERNAME/adaptive-assessment-ai.git
cd adaptive-assessment-ai
2. Create & Activate Virtual Environment
python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux
(Windows)
.venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt
4. Setup Environment Variables
Create a .env file in the root directory:
OPENROUTER_API_KEY=your_openrouter_api_key_here
5. Start Backend (FastAPI)
uvicorn app.main:app --reload --port 8001
Backend will run at:
http://127.0.0.1:8001
6. Start Frontend (Streamlit)
Open a new terminal (keep backend running):
streamlit run streamlit_app.py
Frontend will open at:
http://localhost:8501
 Demo Flow (For Judges)
	1.	Login as Student
	2.	View Dashboard (pre-filled metrics)
	3.	Upload answered question paper (PDF)
	4.	AI detects weak concepts
	5.	AI generates adaptive quiz
	6.	Student attempts quiz
	7.	Results + improvement summary displayed
Future Enhancements
	•	Student history & long-term tracking
	•	Teacher analytics dashboard
	•	LMS integration (Google Classroom, Moodle)
	•	Multi-subject & exam-specific tuning
	•	Cloud deployment (GCP / AWS)
Author

V. Sai Datta Jalda Reddy
AI & Full-Stack Developer
