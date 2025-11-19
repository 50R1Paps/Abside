"""
Pattern Card Generator Module
Generates standardized markdown files for design patterns.
"""

from pathlib import Path
from typing import Dict, Any, List, Union


class PatternCardGenerator:
    """Generates standardized design pattern markdown cards."""
    
    TEMPLATE_SECTIONS = [
        'name',
        'synonyms',
        'short_description',
        'author_notes',
        'related_patterns',
        'use_cases',
        'pros',
        'cons',
        'detailed_description',
        'examples'
    ]
    
    def __init__(self, output_dir: str = None):
        """
        Initialize the generator.
        
        Args:
            output_dir: Directory where pattern cards will be saved.
                       Defaults to design_patterns_mcp/resources/
        """
        if output_dir:
            self.output_dir = Path(output_dir)
        else:
            # Default to the MCP server resources directory
            self.output_dir = Path(__file__).parent.parent / "servers" / "design_patterns_mcp" / "resources"
        
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_card(
        self,
        pattern_data: Dict[str, Any],
        output_filename: str = None,
        overwrite: bool = False
    ) -> Dict[str, Any]:
        """
        Generate a pattern card from structured data.
        
        Args:
            pattern_data: Dictionary containing pattern information
            output_filename: Optional custom filename
            overwrite: Whether to overwrite existing files
            
        Returns:
            dict: Result with success status and file path
        """
        # Validate required fields
        validation_result = self._validate_pattern_data(pattern_data)
        if not validation_result['valid']:
            return {
                "success": False,
                "error": validation_result['error']
            }
        
        # Generate filename
        if not output_filename:
            pattern_name = pattern_data['name'].lower().replace(' ', '-')
            output_filename = f"{pattern_name}.md"
        
        if not output_filename.endswith('.md'):
            output_filename += '.md'
        
        output_path = self.output_dir / output_filename
        
        # Check if file exists
        if output_path.exists() and not overwrite:
            return {
                "success": False,
                "error": f"File already exists: {output_path}",
                "existing_file": str(output_path),
                "hint": "Use overwrite=True to replace the existing file"
            }
        
        # Generate markdown content
        markdown_content = self._build_markdown(pattern_data)
        
        # Write file
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown_content)
            
            return {
                "success": True,
                "file_path": str(output_path),
                "filename": output_filename,
                "message": f"Pattern card generated successfully at {output_path}"
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"Error writing file: {str(e)}"
            }
    
    def _validate_pattern_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate that required fields are present."""
        if 'name' not in data or not data['name']:
            return {'valid': False, 'error': 'Pattern name is required'}
        
        if 'short_description' not in data or not data['short_description']:
            return {'valid': False, 'error': 'Short description is required'}
        
        return {'valid': True}
    
    def _build_markdown(self, data: Dict[str, Any]) -> str:
        """Build the markdown content from pattern data."""
        sections = []
        
        # Name (required)
        sections.append(f"### **Name**\n\n{data['name']}\n")
        
        # Synonyms (optional)
        if 'synonyms' in data and data['synonyms']:
            synonyms = self._format_list_or_string(data['synonyms'])
            sections.append(f"### **Synonyms**\n\n{synonyms}\n")
        
        # Short Description (required)
        sections.append(f"### **Short Description**\n\n{data['short_description']}\n")
        
        # Author and Historical Notes (optional)
        if 'author_notes' in data and data['author_notes']:
            sections.append(f"### **Author and Historical Notes**\n\n{data['author_notes']}\n")
        
        # Related Design Patterns (optional)
        if 'related_patterns' in data and data['related_patterns']:
            related = self._format_bullet_list(data['related_patterns'])
            sections.append(f"### **Related Design Patterns**\n\n{related}\n")
        
        # Use Cases (optional)
        if 'use_cases' in data and data['use_cases']:
            use_cases = self._format_bullet_list(data['use_cases'])
            sections.append(f"### **Use Cases and When to Use It**\n\n{use_cases}\n")
        
        # Pros (optional)
        if 'pros' in data and data['pros']:
            pros = self._format_bullet_list(data['pros'])
            sections.append(f"### **Pros**\n\n{pros}\n")
        
        # Cons (optional)
        if 'cons' in data and data['cons']:
            cons = self._format_bullet_list(data['cons'])
            sections.append(f"### **Cons**\n\n{cons}\n")
        
        # Detailed Description (optional)
        if 'detailed_description' in data and data['detailed_description']:
            sections.append(f"### **Low-Level Detailed Description**\n\n{data['detailed_description']}\n")
        
        # Examples (optional)
        if 'examples' in data and data['examples']:
            sections.append(self._format_examples(data['examples']))
        
        return "\n".join(sections)
    
    def _format_list_or_string(self, value: Union[List[str], str]) -> str:
        """Format a value that can be either a list or string."""
        if isinstance(value, list):
            return ", ".join(value)
        return str(value)
    
    def _format_bullet_list(self, items: Union[List[str], str]) -> str:
        """Format items as a bullet list."""
        if isinstance(items, str):
            return items
        return "\n".join([f"* {item}" for item in items])
    
    def _format_examples(self, examples: Dict[str, str]) -> str:
        """Format code examples section."""
        sections = ["### **Usage Example**\n"]
        
        # Language name mapping
        lang_names = {
            'java': 'Java',
            'python': 'Python',
            'javascript': 'JavaScript',
            'typescript': 'TypeScript',
            'cpp': 'C++',
            'csharp': 'C#',
            'go': 'Go',
            'rust': 'Rust'
        }
        
        for lang, code in examples.items():
            lang_lower = lang.lower()
            lang_title = lang_names.get(lang_lower, lang.capitalize())
            
            sections.append(f"#### **{lang_title} Example**\n\n```{lang_lower}\n{code}\n```\n")
        
        return "\n".join(sections)
    
    def list_existing_patterns(self) -> List[str]:
        """List all existing pattern files in the output directory."""
        if not self.output_dir.exists():
            return []
        
        return [f.stem for f in self.output_dir.glob("*.md")]
