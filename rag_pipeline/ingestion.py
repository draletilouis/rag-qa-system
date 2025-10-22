"""Document ingestion module."""

from typing import Dict, Any, Optional, List
from pathlib import Path
import logging

from .loaders import PDFLoader, WebLoader
from .loaders import TextLoader
from .loaders.base import DocumentLoader

logger = logging.getLogger(__name__)


class DocumentIngestionPipeline:
    """Pipeline for ingesting documents from various sources."""
    
    LOADERS: Dict[str, DocumentLoader] = {
        'pdf': PDFLoader(),
        'txt': TextLoader(),
        'md': TextLoader(),
        'url': WebLoader(),
        'http': WebLoader(),
        'https': WebLoader(),
    }
    
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def ingest(
        self,
        source: str,
        source_type: Optional[str] = None
    ) -> Dict[str, Any]:
        """Ingest document from source."""
        if source_type is None:
            source_type = self._detect_source_type(source)
        
        self.logger.info(f"Ingesting {source_type}: {source}")
        
        loader = self.LOADERS.get(source_type.lower())
        
        if loader is None:
            raise ValueError(
                f"Unsupported source type: {source_type}. "
                f"Supported types: {list(self.LOADERS.keys())}"
            )
        
        try:
            document = loader.load(source)
            self.logger.info(f"Successfully ingested document: {document['title']}")
            return document
            
        except Exception as e:
            self.logger.error(f"Failed to ingest {source}: {e}")
            raise
    
    def _detect_source_type(self, source: str) -> str:
        """Auto-detect source type from source string."""
        source_lower = source.lower()
        
        # Check if URL
        if source_lower.startswith(('http://', 'https://')):
            return 'url'
        
        # Check file extension
        path = Path(source)
        extension = path.suffix.lstrip('.').lower()
        
        if extension in self.LOADERS:
            return extension
        
        # Default to text
        self.logger.warning(f"Unknown source type for {source}, defaulting to txt")
        return 'txt'
    
    def batch_ingest(
        self,
        sources: List[str],
        source_types: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """Ingest multiple documents."""
        if source_types is not None and len(source_types) != len(sources):
            raise ValueError(
                f"source_types length ({len(source_types)}) "
                f"must match sources length ({len(sources)})"
            )
        
        documents = []
        errors = []
        
        for i, source in enumerate(sources):
            source_type = source_types[i] if source_types else None
            
            try:
                document = self.ingest(source, source_type)
                documents.append(document)
                
            except Exception as e:
                error_info = {
                    'source': source,
                    'source_type': source_type,
                    'error': str(e)
                }
                errors.append(error_info)
                self.logger.error(f"Error ingesting {source}: {e}. Continuing with next document.")
        
        self.logger.info(
            f"Batch ingestion complete: "
            f"{len(documents)} succeeded, {len(errors)} failed"
        )
        
        if errors:
            self.logger.warning(f"Failed documents: {errors}")
        
        return documents
    
    def get_supported_types(self) -> List[str]:
        """Get list of supported document types."""
        return list(self.LOADERS.keys())


def ingest_document(source: str, source_type: Optional[str] = None) -> Dict[str, Any]:
    """Convenience function to ingest a single document."""
    pipeline = DocumentIngestionPipeline()
    return pipeline.ingest(source, source_type)