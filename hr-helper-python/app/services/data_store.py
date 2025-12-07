"""
Data storage service for CV metadata
"""
import logging
from typing import List, Dict, Optional
from contextlib import contextmanager
import sqlite3
import json
from app.config import settings

logger = logging.getLogger(__name__)


class DataStore:
    """Service for storing and retrieving CV metadata"""
    
    def __init__(self):
        self.db_path = settings.DATABASE_URL.replace("sqlite:///", "")
        self._init_database()
    
    @contextmanager
    def _get_connection(self):
        """Context manager for database connections with proper cleanup"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable dict-like row access
        try:
            yield conn
        finally:
            conn.close()
    
    def _init_database(self):
        """Initialize the database schema"""
        try:
            with self._get_connection() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS cv_documents (
                        id TEXT PRIMARY KEY,
                        data TEXT,
                        language TEXT,
                        document_link TEXT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                # Add index for faster language-based queries
                conn.execute("""
                    CREATE INDEX IF NOT EXISTS idx_cv_language 
                    ON cv_documents(language)
                """)
                conn.commit()
        except Exception as e:
            logger.error(f"Error initializing database: {str(e)}")
    
    def store_cv(self, cv_data: Dict) -> bool:
        """
        Store CV data in the database
        
        Args:
            cv_data: Dictionary with CV fields
        
        Returns:
            True if successful, False otherwise
        """
        try:
            with self._get_connection() as conn:
                conn.execute(
                    """
                    INSERT OR REPLACE INTO cv_documents (id, data, language, document_link)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        cv_data.get("id"),
                        json.dumps(cv_data),
                        cv_data.get("Language", "en"),
                        cv_data.get("DocumentLink", "")
                    )
                )
                conn.commit()
            return True
        except Exception as e:
            logger.error(f"Error storing CV data: {str(e)}")
            return False
    
    def get_cv(self, cv_id: str) -> Optional[Dict]:
        """
        Retrieve CV data by ID
        
        Args:
            cv_id: CV document ID
        
        Returns:
            CV data dictionary, or None if not found
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.execute(
                    "SELECT data FROM cv_documents WHERE id = ?", 
                    (cv_id,)
                )
                row = cursor.fetchone()
                return json.loads(row[0]) if row else None
        except Exception as e:
            logger.error(f"Error retrieving CV data: {str(e)}")
            return None
    
    def search_cvs(self, language: Optional[str] = None) -> List[Dict]:
        """
        Retrieve all CVs, optionally filtered by language
        
        Args:
            language: Optional language code filter
        
        Returns:
            List of CV data dictionaries
        """
        try:
            with self._get_connection() as conn:
                if language:
                    cursor = conn.execute(
                        "SELECT data FROM cv_documents WHERE language = ?", 
                        (language,)
                    )
                else:
                    cursor = conn.execute("SELECT data FROM cv_documents")
                
                return [json.loads(row[0]) for row in cursor.fetchall()]
        except Exception as e:
            logger.error(f"Error searching CVs: {str(e)}")
            return []

