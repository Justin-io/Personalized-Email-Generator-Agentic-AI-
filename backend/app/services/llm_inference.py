from openai import OpenAI
from app.core.config import settings
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        self.api_key = settings.OPENROUTER_API_KEY or os.getenv("OPENROUTER_API_KEY")
        self.base_url = settings.OPENROUTER_BASE_URL
        self.model = settings.OPENROUTER_MODEL
        
        if not self.api_key:
            logger.warning("OPENROUTER_API_KEY not found. LLM capabilities will fail.")
        else:
            logger.info(f"LLM Service initialized with OpenRouter (Model: {self.model})")
            self.client = OpenAI(
                base_url=self.base_url,
                api_key=self.api_key,
            )

    def _get_completion(self, system_prompt: str, user_prompt: str) -> str:
        if not self.api_key:
            return "Error: Missing OPENROUTER_API_KEY."
            
        import time
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    extra_headers={
                        "HTTP-Referer": "https://localhost:3000",
                        "X-Title": "Personalized Email Generator"
                    }
                )
                return response.choices[0].message.content.strip()
            except Exception as e:
                error_str = str(e)
                if attempt < max_retries - 1 and ("429" in error_str or "rate-limited" in error_str):
                    wait_time = (attempt + 1) * 3 # 3s, 6s...
                    logger.warning(f"Rate limit hit (attempt {attempt+1}). Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                    continue
                
                logger.error(f"OpenRouter Inference failed: {error_str}")
                if attempt == max_retries - 1:
                     return f"Error generating content: {error_str}"
        return "Error: Unknown failure"

    def research_prospect(self, query: str) -> str:
        # Deprecated / Unused in this architecture (ResearchService handles search)
        return ""

    def generate_hook(self, activity_text: str) -> str:
        """
        Summarizes a recent post into a 1-sentence icebreaker.
        """
        system_prompt = (
            "You are an expert SDR. Your goal is to extract a casual, 1-sentence 'icebreaker' "
            "from a prospect's recent activity. Do not be salesy. start with 'Saw your post about...' or 'Noticed you shared...' "
            "Keep it under 20 words."
        )
        user_prompt = f"Recent Activity/Post: \"{activity_text}\"\n\nIcebreaker:"
        return self._get_completion(system_prompt, user_prompt)

    def generate_email(self, prompt: str, adapter_id: str = None) -> str:
        """
        Generates the cold email or performs general text tasks.
        """
        system_prompt = (
            "You are a top-performing Sales Rep. Write a cold email using the user provided context. "
            "The email must be short (under 150 words), punchy, and follow 'Challenger Sale' methodology. "
            "CRITICAL: Return ONLY the email body. Do not include 'Subject:', do not include 'Here is the email', and do not include any analysis or sign-off explaining your work. "
            "Start directly with 'Hi [Name],'."
            "If the prompt asks for JSON extraction, ignore the sales persona and perform the data extraction task accurately."
        )
        return self._get_completion(system_prompt, prompt)

llm_service = LLMService()
