"""
Translation service using LLM
"""
import logging
from typing import Dict, Optional
from openai import OpenAI
from app.config import settings

logger = logging.getLogger(__name__)


class Translator:
    """Service for translating CV data using LLM"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
    
    def translate_cv_data(self, cv_data: Dict, target_language: str = "es") -> Optional[Dict]:
        """
        Translate CV data to target language
        
        Args:
            cv_data: Dictionary with CV fields
            target_language: Target language code (e.g., 'es' for Spanish)
        
        Returns:
            Translated CV data dictionary, or None if error
        """
        try:
            # Prepare text for translation
            text_to_translate = self._format_cv_for_translation(cv_data)
            
            system_message = {
                "role": "system",
                "content": f"You are a language translation assistant. Translate the following CV data to {target_language} while maintaining the JSON structure."
            }
            
            user_message = {
                "role": "user",
                "content": f"Translate this CV data to {target_language}:\n\n{text_to_translate}"
            }
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[system_message, user_message],
                response_format={"type": "json_object"},
                temperature=0.2
            )
            
            content = response.choices[0].message.content
            import json
            translated_data = json.loads(content)  # Parse JSON string
            
            # Preserve non-translatable fields
            translated_data["id"] = f"{cv_data.get('id', '')}_{target_language}"
            translated_data["Language"] = target_language
            translated_data["DocumentLink"] = cv_data.get("DocumentLink", "")
            
            return translated_data
        except Exception as e:
            logger.error(f"Error translating CV data: {str(e)}")
            return None
    
    def _format_cv_for_translation(self, cv_data: Dict) -> str:
        """Format CV data as string for translation"""
        # Exclude fields that shouldn't be translated
        exclude_fields = ["id", "Language", "DocumentLink"]
        
        formatted = []
        for key, value in cv_data.items():
            if key not in exclude_fields and value:
                formatted.append(f"{key}: {value}")
        
        return "\n".join(formatted)

