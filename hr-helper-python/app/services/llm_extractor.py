"""
LLM-based CV data extraction service
"""
import json
import logging
from typing import Dict, Optional
from openai import AsyncOpenAI
from app.config import settings

logger = logging.getLogger(__name__)

# Required fields for CV extraction (class-level constant)
CV_REQUIRED_FIELDS = (
    "id", "Email", "Name", "Phone", "ProfessionalSummary", "TechnicalSkills",
    "JobRole", "Company", "WorkPeriod", "JobResponsibilities", "Education",
    "CurrentRole", "LinkedIn", "EducationSkills", "AcademicProjects",
    "Languages", "Certifications", "JobResponsibilities2", "GitHub",
    "Address", "Language"
)

EXTRACTION_PROMPT_TEMPLATE = """Extract the following information from this CV/resume and return it as a JSON object:

CV Text:
{cv_text}

Extract and return a JSON object with these fields:
- id: Generate a unique UUID
- Email: Email address
- Name: Full name
- Phone: Phone number
- ProfessionalSummary: Professional summary or objective
- TechnicalSkills: Technical skills (comma-separated or as array)
- JobRole: Current or most recent job role
- Company: Current or most recent company
- WorkPeriod: Work period or dates
- JobResponsibilities: Job responsibilities
- Education: Education details
- CurrentRole: Current role
- LinkedIn: LinkedIn profile URL
- EducationSkills: Skills from education
- AcademicProjects: Academic projects
- Languages: Languages spoken
- Certifications: Certifications
- JobResponsibilities2: Additional job responsibilities
- GitHub: GitHub profile URL
- Address: Address
- Language: Detected language code (e.g., 'en', 'es')

If a field is not found in the CV, set it to an empty string.
Return only valid JSON, no additional text."""


class LLMExtractor:
    """Service for extracting structured CV data using LLM"""
    
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
    
    async def extract_cv_data(self, cv_text: str) -> Optional[Dict]:
        """
        Extract structured data from CV text using LLM
        
        Args:
            cv_text: Raw text extracted from CV document
        
        Returns:
            Dictionary with extracted CV fields, or None if error
        """
        if not cv_text or not cv_text.strip():
            logger.warning("Empty CV text provided")
            return None
            
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert at extracting structured data from CVs and resumes."},
                    {"role": "user", "content": EXTRACTION_PROMPT_TEMPLATE.format(cv_text=cv_text)}
                ],
                response_format={"type": "json_object"},
                temperature=0.1
            )
            
            content = response.choices[0].message.content
            if not content:
                logger.error("Empty response from LLM")
                return None
                
            extracted_data = json.loads(content)
            return self._normalize_extracted_data(extracted_data)
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON from LLM response: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error extracting CV data with LLM: {str(e)}")
            return None

    @staticmethod
    def _normalize_extracted_data(data: Dict) -> Dict:
        """Normalize extracted data to ensure all required fields exist"""
        return {field: data.get(field, "") for field in CV_REQUIRED_FIELDS}
