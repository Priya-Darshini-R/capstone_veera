from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from agents.resume_agent import ResumeExtractorAgent
from agents.jd_agent import JDMatcherAgent
from agents.qgen_agent import QuestionGenAgent
from agents.supervisor_agent import SupervisorAgent
from memory.memory_store import MemoryStore
from utils.file_utils import extract_text_from_file

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memory = MemoryStore()

resume_agent = ResumeExtractorAgent(memory)
jd_agent = JDMatcherAgent(memory)
qgen_agent = QuestionGenAgent(memory)
supervisor = SupervisorAgent(resume_agent, jd_agent, qgen_agent, memory)


@app.post("/upload_resume/")
async def upload_resume(file: UploadFile = File(...)):
    text = extract_text_from_file(file)
    return {"parsed_resume": resume_agent.parse_resume(text)}


@app.post("/upload_jd/")
async def upload_jd(file: UploadFile = File(...)):
    text = extract_text_from_file(file)
    return {"jd_match": jd_agent.match_jd(text)}


@app.get("/generate_questions/")
async def generate_questions():
    return {"questions": qgen_agent.generate_questions()}


@app.get("/run_pipeline/")
async def run_pipeline():
    return supervisor.run()