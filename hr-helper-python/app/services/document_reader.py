"""
Document text extraction service
"""
import logging
from typing import Optional
from io import BytesIO
import PyPDF2
import docx

logger = logging.getLogger(__name__)


class DocumentReader:
    """Service for extracting text from various document formats"""
    
    @staticmethod
    def extract_text_from_pdf(file_content: bytes) -> Optional[str]:
        """
        Extract text from PDF file
        
        Args:
            file_content: PDF file content as bytes
        
        Returns:
            Extracted text, or None if error
        """
        try:
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            # Use list comprehension and join for efficient string concatenation
            text_parts = [page.extract_text() or "" for page in pdf_reader.pages]
            return "\n".join(text_parts)
        except Exception as e:
            logger.error(f"Error extracting text from PDF: {str(e)}")
            return None
    
    @staticmethod
    def extract_text_from_docx(file_content: bytes) -> Optional[str]:
        """
        Extract text from DOCX file
        
        Args:
            file_content: DOCX file content as bytes
        
        Returns:
            Extracted text, or None if error
        """
        try:
            docx_file = BytesIO(file_content)
            doc = docx.Document(docx_file)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text
        except Exception as e:
            logger.error(f"Error extracting text from DOCX: {str(e)}")
            return None
    
    @staticmethod
    def extract_text(file_content: bytes, file_extension: str) -> Optional[str]:
        """
        Extract text from a document based on file extension
        
        Args:
            file_content: File content as bytes
            file_extension: File extension (e.g., '.pdf', '.docx')
        
        Returns:
            Extracted text, or None if error or unsupported format
        """
        file_extension = file_extension.lower()
        
        if file_extension == '.pdf':
            return DocumentReader.extract_text_from_pdf(file_content)
        elif file_extension in ['.docx', '.doc']:
            return DocumentReader.extract_text_from_docx(file_content)
        elif file_extension == '.txt':
            try:
                return file_content.decode('utf-8')
            except Exception as e:
                logger.error(f"Error reading text file: {str(e)}")
                return None
        else:
            logger.warning(f"Unsupported file format: {file_extension}")
            return None
