import os
import json
import aiohttp
from typing import List, Dict
from dotenv import load_dotenv
import logging

load_dotenv()
logger = logging.getLogger(__name__)


class FreeAIQuestionGenerator:
    """Generate questions using FREE LOCAL Ollama (single provider)"""

    def __init__(self):
        # Hard‑set provider to ollama
        self.provider = "ollama"

        # Ollama configuration (local, free, offline)
        self.ollama_url = os.getenv("OLLAMA_API_URL", "http://localhost:11434")
        self.ollama_model = os.getenv("OLLAMA_MODEL", "mistral")
        logger.info(f"Using Ollama at {self.ollama_url} with model {self.ollama_model}")

    async def generate_question_ollama(
        self,
        category: str,
        difficulty_level: int,
        num_questions: int = 1,
    ) -> List[Dict]:
        """Generate using LOCAL Ollama (FREE, UNLIMITED, OFFLINE)"""

        try:
            difficulty_map = {
                1: "Easy - Basic facts and simple concepts",
                2: "Medium - Requires understanding",
                3: "Hard - Requires application of concepts",
                4: "Expert - Complex reasoning required",
                5: "Master - Advanced and multiple concepts",
            }

            difficulty_text = difficulty_map.get(difficulty_level, "Medium")

            prompt = f"""Generate {num_questions} unique multiple-choice exam question(s) for {category} at {difficulty_text} level.

Category: {category}
Difficulty Level: {difficulty_level}/5
Number of Questions: {num_questions}

IMPORTANT: Return ONLY valid JSON array. No markdown. No explanation before or after.

Format for EACH question:
{{
  "question_text": "The actual question text here",
  "option_a": "First option",
  "option_b": "Second option",
  "option_c": "Third option",
  "option_d": "Fourth option",
  "correct_answer": "A",
  "explanation": "Brief explanation why A is correct"
}}

Return ONLY the JSON array starting with [ and ending with ]."""

            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.ollama_url}/api/generate",
                    json={
                        "model": self.ollama_model,
                        "prompt": prompt,
                        "stream": False,
                        "temperature": 0.7,
                        "top_p": 0.9,
                    },
                    timeout=aiohttp.ClientTimeout(total=300),
                ) as resp:
                    if resp.status == 200:
                        result = await resp.json()
                        content = result.get("response", "")

                        # Extract JSON from response
                        start = content.find("[")
                        end = content.rfind("]") + 1

                        if start == -1 or end <= start:
                            raise ValueError("No JSON found in response")

                        json_str = content[start:end]
                        questions = json.loads(json_str)

                        # Validate and add metadata
                        for q in questions:
                            q["category"] = category
                            q["difficulty_level"] = difficulty_level
                            q["generated_by"] = "ollama"
                            q["model"] = self.ollama_model

                        logger.info(f"Generated {len(questions)} questions via Ollama")
                        return questions
                    else:
                        error = await resp.text()
                        raise Exception(f"Ollama error {resp.status}: {error}")

        except Exception as e:
            logger.error(f"Ollama generation failed: {str(e)}")
            raise Exception(f"Ollama generation failed: {str(e)}")

    async def generate_questions_batch(
        self,
        category: str,
        difficulty_level: int,
        num_questions: int = 5,
    ) -> List[Dict]:
        """Generate questions using LOCAL FREE Ollama only"""

        if not 1 <= difficulty_level <= 5:
            raise ValueError("Difficulty level must be 1-5")

        if not 1 <= num_questions <= 10:
            raise ValueError("num_questions must be 1-10")

        return await self.generate_question_ollama(
            category, difficulty_level, num_questions
        )


# Single global generator using Ollama
ai_generator = FreeAIQuestionGenerator()
