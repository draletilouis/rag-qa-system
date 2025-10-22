from .base import DocumentLoader
from .pdf_loader import PDFLoader
from .web_loader import WebLoader
from .text_loader import TextLoader

# WHY __all__:
# Explicitly defines what gets imported with 'from loaders import *'
# Controls public API and prevents accidental exposure of internal code
__all__ = [
    'DocumentLoader',
    'PDFLoader',
    'WebLoader',
    'TextLoader',
]