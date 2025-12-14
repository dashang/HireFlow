"""
Google Generative AI embedding model initialization.
Handles API quota errors gracefully for robust vector search.
"""

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from utils.config import GOOGLE_API_KEY
from utils.utils import is_quota_error

def get_embeddings():
    """Create Google embedding model with quota error handling"""
    try:
        return GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",  # Google's text embedding model
            google_api_key=GOOGLE_API_KEY,
        )
    except Exception as e:
        if is_quota_error(e):
            print("API quota exceeded. Vector search disabled.")
        else:
            print(f"Embeddings failed: {e}")
        return None  # Allow system to continue without vector search