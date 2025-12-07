"""
Language detection service
"""
import logging
from typing import Optional
from langdetect import detect, DetectorFactory

# Set seed for consistent results
DetectorFactory.seed = 0

logger = logging.getLogger(__name__)


class LanguageDetector:
    """Service for detecting document language"""
    
    # Map to ISO 639-1 codes used in the application (class-level constant)
    SUPPORTED_LANGUAGES = frozenset({"en", "es", "fr", "de"})
    DEFAULT_LANGUAGE = "en"
    MIN_TEXT_LENGTH = 10
    
    @staticmethod
    def detect_language(text: str) -> str:
        """
        Detect the language of text
        
        Args:
            text: Text to analyze
        
        Returns:
            Language code (e.g., 'en', 'es'), defaults to 'en' if unknown/error
        """
        try:
            if not text or len(text.strip()) < LanguageDetector.MIN_TEXT_LENGTH:
                return LanguageDetector.DEFAULT_LANGUAGE
            
            detected = detect(text)
            return detected if detected in LanguageDetector.SUPPORTED_LANGUAGES else LanguageDetector.DEFAULT_LANGUAGE
        except Exception as e:
            logger.error(f"Error detecting language: {str(e)}")
            return LanguageDetector.DEFAULT_LANGUAGE

