"""
Document Processor Module
Handles extraction of text from various document formats (PDF, Markdown, DOCX, TXT).
"""

from pathlib import Path
from typing import Optional, Dict


class DocumentProcessor:
    """Processes documents and extracts text content."""
    
    SUPPORTED_FORMATS = {
        'text': ['md', 'markdown', 'txt'],
        'pdf': ['pdf'],
        'docx': ['docx', 'doc']
    }
    
    def __init__(self):
        self._check_dependencies()
    
    def _check_dependencies(self) -> Dict[str, bool]:
        """Check which optional dependencies are available."""
        self.available_formats = {'text': True}
        
        try:
            import PyPDF2
            self.available_formats['pdf'] = True
        except ImportError:
            self.available_formats['pdf'] = False
        
        try:
            import docx
            self.available_formats['docx'] = True
        except ImportError:
            self.available_formats['docx'] = False
        
        return self.available_formats
    
    def extract_text(self, document_path: str) -> Dict[str, any]:
        """
        Extract text from a document.
        
        Args:
            document_path: Path to the document file
            
        Returns:
            dict: Contains success status, content, and metadata
        """
        doc_path = Path(document_path)
        
        if not doc_path.exists():
            return {
                "success": False,
                "error": f"Document not found: {document_path}"
            }
        
        # Detect document type
        extension = doc_path.suffix.lower().lstrip('.')
        
        try:
            if extension in self.SUPPORTED_FORMATS['text']:
                content = self._extract_text_file(doc_path)
            elif extension in self.SUPPORTED_FORMATS['pdf']:
                content = self._extract_pdf(doc_path)
            elif extension in self.SUPPORTED_FORMATS['docx']:
                content = self._extract_docx(doc_path)
            else:
                return {
                    "success": False,
                    "error": f"Unsupported file format: {extension}"
                }
            
            return {
                "success": True,
                "content": content,
                "document_path": str(doc_path),
                "document_type": extension,
                "content_length": len(content)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"Error processing document: {str(e)}"
            }
    
    def _extract_text_file(self, path: Path) -> str:
        """Extract text from plain text/markdown files."""
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def _extract_pdf(self, path: Path) -> str:
        """Extract text from PDF files."""
        if not self.available_formats.get('pdf'):
            raise ImportError(
                "PDF support not available. Install with: pip install pypdf2"
            )
        
        import PyPDF2
        
        text_content = []
        with open(path, 'rb') as f:
            pdf_reader = PyPDF2.PdfReader(f)
            for page in pdf_reader.pages:
                text_content.append(page.extract_text())
        
        return "\n\n".join(text_content)
    
    def _extract_docx(self, path: Path) -> str:
        """Extract text from DOCX files."""
        if not self.available_formats.get('docx'):
            raise ImportError(
                "DOCX support not available. Install with: pip install python-docx"
            )
        
        import docx
        
        doc = docx.Document(path)
        paragraphs = [para.text for para in doc.paragraphs]
        return "\n\n".join(paragraphs)
    
    def get_supported_formats(self) -> Dict[str, bool]:
        """Return dictionary of supported formats and their availability."""
        return self.available_formats
