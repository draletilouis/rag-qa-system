import fitz
from pathlib import Path
from .base import DocumentLoader
from pathlib import Path
from typing import Dict, Any, Optional
import logging

from .base import DocumentLoader

logger = logging.getLogger(__name__)


class PDFLoader(DocumentLoader):
    """Loader for PDF documents using PyMuPDF."""
    
    def __init__(self, extract_images: bool = False):
        super().__init__()
        self.extract_images = extract_images
    
    def load(self, source: str) -> Dict[str, Any]:
        """Load and extract text from PDF file."""
        source_path = Path(source)
        
        if not source_path.exists():
            raise FileNotFoundError(f"PDF file not found: {source}")
        
        if source_path.suffix.lower() != '.pdf':
            raise ValueError(f"File is not a PDF: {source}")
        
        try:
            doc = fitz.open(source)
            content = self._extract_text(doc)
            metadata = self._extract_metadata(doc, source_path)
            title = metadata.get('title') or source_path.stem
            doc.close()
            
            if not self._validate_content(content):
                self.logger.warning(f"PDF has minimal content: {source}")
            
            return self._create_document(
                content=content,
                title=title,
                source=str(source_path.absolute()),
                **metadata
            )
            
        except fitz.FileDataError as e:
            raise ValueError(f"Corrupted or invalid PDF: {source}") from e
        except Exception as e:
            self.logger.error(f"Error loading PDF {source}: {e}")
            raise
    
    def _extract_text(self, doc: fitz.Document) -> str:
        """Extract text from all pages of PDF."""
        pages_text = []
        
        for page_num in range(len(doc)):
            try:
                page = doc[page_num]
                text = page.get_text()
                
                if text.strip():
                    pages_text.append(f"--- Page {page_num + 1} ---\n{text}")
                    
            except Exception as e:
                self.logger.warning(f"Error extracting page {page_num}: {e}")
                continue
        
        return "\n\n".join(pages_text)
    
    def _extract_metadata(
        self,
        doc: fitz.Document,
        source_path: Path
    ) -> Dict[str, Any]:
        """Extract metadata from PDF."""
        metadata = {}
        
        try:
            pdf_metadata = doc.metadata
            
            if pdf_metadata:
                metadata['title'] = pdf_metadata.get('title', '').strip()
                metadata['author'] = pdf_metadata.get('author', '').strip()
                metadata['subject'] = pdf_metadata.get('subject', '').strip()
                metadata['creator'] = pdf_metadata.get('creator', '').strip()
                metadata['producer'] = pdf_metadata.get('producer', '').strip()
                metadata['creation_date'] = pdf_metadata.get('creationDate', '').strip()
                metadata['mod_date'] = pdf_metadata.get('modDate', '').strip()
            
            metadata['page_count'] = len(doc)
            metadata['file_size'] = source_path.stat().st_size
            metadata['file_name'] = source_path.name
            
            # Remove empty values
            metadata = {k: v for k, v in metadata.items() if v}
            
        except Exception as e:
            self.logger.warning(f"Error extracting metadata: {e}")
        
        return metadata
    
    def load_page(self, source: str, page_num: int) -> Optional[str]:
        """Load text from a specific page."""
        try:
            doc = fitz.open(source)
            
            if page_num >= len(doc):
                self.logger.warning(f"Page {page_num} out of range")
                return None
            
            page = doc[page_num]
            text = str(page.get_text())
            doc.close()
            
            return text
            
        except Exception as e:
            self.logger.error(f"Error loading page {page_num}: {e}")
            return None