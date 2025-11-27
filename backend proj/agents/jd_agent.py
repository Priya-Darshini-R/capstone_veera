from groq import Groq, BadRequestError
import os
from utils.parser_utils import extract_json


class JDMatcherAgent:
    def __init__(self, memory):
        self.memory = memory
        self.client = Groq(api_key=self._get_api_key())
        self.model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

    def _get_api_key(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable not set")
        return api_key

    def match_jd(self, jd_text):
        resume = self.memory.get("resume_parsed")
        if not resume:
            return {"error": "Resume not uploaded or parsed yet."}

        prompt = f"""
        Compare this resume and job description and return ONLY valid JSON.

        Resume JSON:
        {resume}

        Job Description:
        {jd_text}

        JSON format:
        {{
          "relevance_score": 0,
          "match_summary": "",
          "matched_skills": [],
          "missing_skills": [],
          "explanation": ""
        }}
        """

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )

            content = response.choices[0].message.content
            parsed = extract_json(content)

            if parsed:
                self.memory.save("jd_match", parsed)
                return parsed

            self.memory.save("jd_match", {"raw_text": content})
            return {"warning": "Invalid JSON returned", "raw_text": content}

        except Exception as e:
            return {"error": str(e)}
