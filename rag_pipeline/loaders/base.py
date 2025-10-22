"""Base abstract class for all document loaders."""

from abc import ABC, abstractmethod
from typing import Dict, Any
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class DocumentLoader(ABC):
    """Abstract base class for document loaders."""
    
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
    
    @abstractmethod
    def load(self, source: str) -> Dict[str, Any]:
        """
        Load document from source and return structured data.
        
        Returns:
            Dict with keys: content, title, source, metadata
        """
        pass
    
    def _create_document(
        self,
        content: str,
        title: str,
        source: str,
        **metadata
    ) -> Dict[str, Any]:
        """Create standardized document structure."""
        return {
            "content": content.strip(),
            "title": title.strip(),
            "source": source,
            "timestamp": datetime.utcnow().isoformat(),
            "metadata": {
                "loader": self.__class__.__name__,
                "timestamp": datetime.utcnow().isoformat(),
                **metadata
            }
        }
    
    def _validate_content(self, content: str, min_length: int = 10) -> bool:
        """Validate extracted content meets minimum requirements."""
        if not content or not content.strip():
            self.logger.warning("Content is empty")
            return False
        
        if len(content.strip()) < min_length:
            self.logger.warning(f"Content too short: {len(content)} chars")
            return False
        
        return True