from groq import Groq, BadRequestError
import os
from utils.parser_utils import extract_json


class ResumeExtractorAgent:
    def __init__(self, memory):
        self.memory = memory
        self.client = Groq(api_key=self._get_api_key())
        self.model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

    def _get_api_key(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable not set")
        return api_key

    def parse_resume(self, resume_text):
        if not resume_text:
            return {"error": "Empty resume text provided."}

        prompt = f"""
        Extract structured information from the resume below.
        Return ONLY valid JSON.

        Resume:
        {resume_text}

        Required JSON format:
        {{
          "skills": [],
          "experience_summary": "",
          "projects": [],
          "education": [],
          "strengths": []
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
                self.memory.save("resume_parsed", parsed)
                return parsed

            # fallback
            self.memory.save("resume_parsed", {"raw_text": content})
            return {"warning": "Could not parse JSON", "raw_text": content}

        except Exception as e:
            return {"error": str(e)}
