class SupervisorAgent:
    def __init__(self, resume_agent, jd_agent, qgen_agent, memory):
        self.resume_agent = resume_agent
        self.jd_agent = jd_agent
        self.qgen_agent = qgen_agent
        self.memory = memory

    def run(self):
        resume = self.memory.get("resume_parsed")
        jd = self.memory.get("jd_match")

        if not resume:
            return {"error": "Resume not parsed yet."}
        if not jd:
            return {"error": "JD not matched yet."}

        questions = self.qgen_agent.generate_questions()

        return {
            "resume": resume,
            "jd_match": jd,
            "questions": questions
        }
