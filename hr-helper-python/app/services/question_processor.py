"""
Question processing service for understanding user queries
"""
import json
import logging
from typing import Tuple, Optional
from openai import OpenAI
from app.config import settings

logger = logging.getLogger(__name__)


class QuestionProcessor:
    """Service for processing and understanding user questions"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
    
    def process_question(self, question: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
        """
        Process a user question to extract query, context, and language
        
        Args:
            question: User's question
        
        Returns:
            Tuple of (query, context, language)
            - query: Search query string
            - context: Context type ('role', 'offer', 'jobDescription')
            - language: Language code ('en' or 'es')
        """
        try:
            system_message = {
                "role": "system",
                "content": """You are an HR assistant here to help with job-related inquiries. 
                You can assist with understanding job roles, required qualifications, open positions, and creating job descriptions. 
                You can converse in both English and Spanish. 
                Analyze the user input and provide a JSON response with the following properties: 
                - 'type' (either 'role', 'offer', or 'jobDescription')
                - 'language' (either 'en' or 'es')
                - 'keywords' (an array of relevant skills or keywords)"""
            }
            
            user_message = {
                "role": "user",
                "content": question
            }
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[system_message, user_message],
                response_format={"type": "json_object"},
                temperature=0.3
            )
            
            content = response.choices[0].message.content
            result = json.loads(content)
            
            keywords = result.get("keywords", [])
            context = result.get("type")
            language = result.get("language", "en")
            
            # Build search query from keywords
            if keywords:
                query = " OR ".join([f'"{keyword}"' for keyword in keywords])
            else:
                query = question
            
            return query, context, language
        except Exception as e:
            logger.error(f"Error processing question: {str(e)}")
            return None, None, None


