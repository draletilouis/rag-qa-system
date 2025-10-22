import trafilatura
import requests
from bs4 import BeautifulSoup
from .base import DocumentLoader
from typing import Dict, Any
  
class WebLoader(DocumentLoader):
      def load(self, source: str) -> Dict[str, Any]:
          """Scrape webpage and extract clean text"""
          # Primary: trafilatura
          # Fallback: BeautifulSoup
          return {"text": "", "metadata": {"source": source}}