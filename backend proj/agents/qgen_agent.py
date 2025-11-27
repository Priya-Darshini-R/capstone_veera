from groq import Groq, BadRequestError
import os
from utils.parser_utils import extract_json


class QuestionGenAgent:
    def __init__(self, memory):
        self.memory = memory
        self.client = Groq(api_key=self._get_api_key())
        self.model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

    def _get_api_key(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable not set")
        return api_key

    def generate_questions(self):
        resume = self.memory.get("resume_parsed")
        jd_match = self.memory.get("jd_match")

        if not resume or not jd_match:
            return {"error": "Missing resume or JD match info."}

        prompt = f"""
        Based on this resume and JD match, generate:
        - 5 technical questions
        - 5 behavioral questions
        - 3 scenario questions
        
        Return ONLY valid JSON with structure:
        {{
          "technical_questions": [],
          "behavioral_questions": [],
          "scenario_questions": []
        }}

        Resume:
        {resume}

        JD Match:
        {jd_match}
        """

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )

            content = response.choices[0].message.content
            parsed = extract_json(content)

            if parsed:
                self.memory.save("questions", parsed)
                return parsed

            self.memory.save("questions", {"raw_text": content})
            return {"warning": "Invalid JSON", "raw_text": content}

        except Exception as e:
            return {"error": str(e)}