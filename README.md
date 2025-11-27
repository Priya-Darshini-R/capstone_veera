# 🧠 AI Resume Screening & Interview Question Generator

A simple multi-agent GenAI project that analyzes a resume, matches it with a job description, and generates interview questions using Groq Llama 3.1 models.

---

## 🚀 Features
- **Resume Parser** → Extracts skills, education, experience, projects  
- **JD Matcher** → Finds relevance score, matched skills, missing skills  
- **Question Generator** → Technical, behavioral & scenario questions  
- **Single-page Streamlit UI** (Upload Resume → Upload JD → Summary → Questions)  
- **FastAPI backend** to handle all agent logic  

---

## 🗂️ Project Structure
```
capstone_project/
│
├── backend/
│ ├── main.py
│ ├── agents/
│ │ ├── resume_agent.py
│ │ ├── jd_agent.py
│ │ ├── qgen_agent.py
│ │ └── supervisor_agent.py
│ ├── memory/
│ │ └── memory_store.py
│ ├── utils/
│ │ ├── parser_utils.py
│ │ └── file_utils.py
│
├── frontend/
│ └── app.py
│
```

## 🔧 Installation & Run

### 1️⃣ Install dependencies
```
pip install -r requirements.txt

```
### 2️⃣ Set your Groq API Key and backend
In terminal:
```
cd "backend proj"
$env:GROQ_API_KEY="your_api_key_here"
python -m uvicorn main:app --reload
```
### 4️⃣ Start Streamlit
```
cd "frontend proj"
streamlit run app.py
```


---

## 📌 API Endpoints
- `POST /upload_resume/`  
- `POST /upload_jd/`  
- `GET /generate_questions/`  
- `GET /run_pipeline/`  

---

## 📝 Tech Stack
- **Python**
- **FastAPI**
- **Streamlit**
- **Groq Llama 3.1**
- **Multi-Agent Architecture**

---

## 👩‍💻 Author
**Veera Lochani**  
AI/ML | GenAI | Data Engineering

---

⭐ *Star this repo if you found it helpful!*

