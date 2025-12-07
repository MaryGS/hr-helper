"""
Answer generation service for formatting responses
"""
import logging
from typing import List, Dict
from openai import AsyncOpenAI
from app.config import settings

logger = logging.getLogger(__name__)

# Language-specific system prompts
SYSTEM_PROMPTS = {
    "en": "You are an HR assistant specialized in creating job descriptions.",
    "es": "Eres un asistente de RRHH especializado en crear descripciones de puestos de trabajo.",
    "fr": "Vous êtes un assistant RH spécialisé dans la création de descriptions de poste.",
    "de": "Sie sind ein HR-Assistent, der auf die Erstellung von Stellenbeschreibungen spezialisiert ist.",
}

# Candidate field mapping for cleaner code
CANDIDATE_FIELD_MAP = {
    "name": "Name",
    "jobRole": "JobRole", 
    "professionalSummary": "ProfessionalSummary",
    "technicalSkills": "TechnicalSkills",
    "company": "Company",
    "searchScore": "search_score",
    "documentLink": "DocumentLink",
}


class AnswerGenerator:
    """Service for generating formatted answers"""
    
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
    
    async def generate_job_description(self, keywords: str, language: str = "en") -> str:
        """
        Generate a job description from keywords
        
        Args:
            keywords: Keywords or requirements
            language: Language code ('en', 'es', 'fr', 'de')
        
        Returns:
            Generated job description
        """
        try:
            system_content = SYSTEM_PROMPTS.get(language, SYSTEM_PROMPTS["en"])
            
            lang_instruction = f" Respond in {'Spanish' if language == 'es' else 'French' if language == 'fr' else 'German' if language == 'de' else 'English'}." if language != "en" else ""
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_content},
                    {"role": "user", "content": f"Create a job description using these keywords: {keywords}{lang_instruction}"}
                ],
                temperature=0.7
            )
            
            return response.choices[0].message.content or "Error generating job description."
        except Exception as e:
            logger.error(f"Error generating job description: {str(e)}")
            return "Error generating job description."
    
    @staticmethod
    def format_candidate_results(candidates: List[Dict], context: str) -> List[Dict]:
        """
        Format candidate search results
        
        Args:
            candidates: List of candidate documents
            context: Context type ('role' or 'offer')
        
        Returns:
            Formatted list of answers
        """
        return [
            {
                output_key: candidate.get(source_key, "" if source_key != "search_score" else 0.0)
                for output_key, source_key in CANDIDATE_FIELD_MAP.items()
            }
            for candidate in candidates
        ]

