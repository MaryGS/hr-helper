"""
AWS S3 service for file storage
"""
import boto3
from botocore.exceptions import ClientError
from typing import Optional, BinaryIO
import logging
from app.config import settings

logger = logging.getLogger(__name__)


class S3Service:
    """Service for interacting with AWS S3"""
    
    def __init__(self):
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_REGION
        )
        self.bucket_name = settings.S3_BUCKET_NAME
        self.prefix = settings.S3_BUCKET_PREFIX
    
    def upload_file(self, file_content: BinaryIO, s3_key: str) -> bool:
        """
        Upload a file to S3
        
        Args:
            file_content: File-like object to upload
            s3_key: S3 object key (path)
        
        Returns:
            True if successful, False otherwise
        """
        try:
            full_key = f"{self.prefix}/{s3_key}" if self.prefix else s3_key
            self.s3_client.upload_fileobj(
                file_content,
                self.bucket_name,
                full_key
            )
            logger.info(f"Successfully uploaded file to S3: {full_key}")
            return True
        except ClientError as e:
            logger.error(f"Error uploading file to S3: {str(e)}")
            return False
    
    def download_file(self, s3_key: str) -> Optional[bytes]:
        """
        Download a file from S3
        
        Args:
            s3_key: S3 object key (path)
        
        Returns:
            File content as bytes, or None if error
        """
        try:
            full_key = f"{self.prefix}/{s3_key}" if self.prefix else s3_key
            response = self.s3_client.get_object(
                Bucket=self.bucket_name,
                Key=full_key
            )
            return response['Body'].read()
        except ClientError as e:
            logger.error(f"Error downloading file from S3: {str(e)}")
            return None
    
    def generate_presigned_url(self, s3_key: str, expiration: int = 3600) -> Optional[str]:
        """
        Generate a presigned URL for temporary access to a file
        
        Args:
            s3_key: S3 object key (path)
            expiration: URL expiration time in seconds (default 1 hour)
        
        Returns:
            Presigned URL string, or None if error
        """
        try:
            full_key = f"{self.prefix}/{s3_key}" if self.prefix else s3_key
            url = self.s3_client.generate_presigned_url(
                'get_object',
                Params={'Bucket': self.bucket_name, 'Key': full_key},
                ExpiresIn=expiration
            )
            return url
        except ClientError as e:
            logger.error(f"Error generating presigned URL: {str(e)}")
            return None
    
    def list_files(self, prefix: Optional[str] = None) -> list:
        """
        List files in S3 bucket
        
        Args:
            prefix: Optional prefix to filter files
        
        Returns:
            List of file keys
        """
        try:
            search_prefix = f"{self.prefix}/{prefix}" if prefix else self.prefix
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=search_prefix
            )
            
            if 'Contents' not in response:
                return []
            
            return [obj['Key'] for obj in response['Contents']]
        except ClientError as e:
            logger.error(f"Error listing files from S3: {str(e)}")
            return []
