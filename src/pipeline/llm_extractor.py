"""
LLM-based Pattern Extractor Module
Uses LLM to extract structured pattern information from unstructured text.
"""

import json
from typing import Dict, Any, Optional


class LLMPatternExtractor:
    """
    Extracts design pattern information using an LLM.
    
    This is a template class that can be integrated with various LLM providers
    (OpenAI, Anthropic, Groq, local models, etc.)
    """
    
    EXTRACTION_PROMPT = """You are an expert technical writer and software architect specializing in design pattern documentation. Your task is to extract and structure design pattern information from the provided text.

Follow this extraction process:

1. **Identify the Pattern**
   - Determine the exact pattern name
   - Find any alternative names or synonyms
   - Verify it's a recognized design pattern (GoF, architectural, AI/ML patterns, etc.)

2. **Extract Core Information**
   - Short description (2-3 sentences, clear and concise)
   - Historical context and original authors (if mentioned)
   - Related patterns and their relationships
   - Specific use cases and scenarios

3. **Analyze Trade-offs**
   - List concrete advantages (pros)
   - List concrete disadvantages (cons)
   - Include context-specific considerations

4. **Technical Details**
   - Low-level implementation details
   - Key components and their interactions
   - Thread-safety, performance, or scalability notes

5. **Code Examples**
   - Extract or synthesize clear, runnable examples
   - Prefer Java and Python when possible
   - Ensure examples are complete and idiomatic

**IMPORTANT**: Return ONLY a valid JSON object with this exact structure (no markdown, no code blocks, just raw JSON):

{{
  "name": "Pattern Name",
  "synonyms": ["Alternative Name 1", "Alternative Name 2"],
  "short_description": "Concise 2-3 sentence description",
  "author_notes": "Historical context and original authors",
  "related_patterns": ["Related Pattern 1", "Related Pattern 2"],
  "use_cases": ["Use case 1", "Use case 2", "Use case 3"],
  "pros": ["Advantage 1", "Advantage 2"],
  "cons": ["Disadvantage 1", "Disadvantage 2"],
  "detailed_description": "Low-level technical explanation with implementation details",
  "examples": {{
    "java": "// Complete Java example code",
    "python": "# Complete Python example code"
  }}
}}

Instructions:
- If information is missing, use your expert knowledge to fill gaps appropriately
- Maintain consistency with existing pattern documentation style
- Be precise and technical, avoid marketing language
- Ensure code examples are syntactically correct and complete
- If the text doesn't describe a design pattern, return: {{"error": "No design pattern found in the provided text"}}
- Always validate that the pattern is legitimate and well-documented in literature

Text to analyze:
---
{text}
---

Return only the JSON object, nothing else."""
    
    def __init__(self, llm_provider: str = "manual", api_key: Optional[str] = None, model_name: Optional[str] = None, max_chars: int = 25000):
        """
        Initialize the extractor.
        
        Args:
            llm_provider: LLM provider to use ('openai', 'anthropic', 'groq', 'manual')
            api_key: API key for the LLM provider (if needed)
            model_name: Specific model name to use (optional, overrides default)
            max_chars: Maximum number of characters to send to the LLM (default: 25000)
        """
        self.llm_provider = llm_provider
        self.api_key = api_key
        self.model_name = model_name
        self.max_chars = max_chars
        
        if llm_provider == "openai":
            self._init_openai()
        elif llm_provider == "anthropic":
            self._init_anthropic()
        elif llm_provider == "groq":
            self._init_groq()
        elif llm_provider == "manual":
            pass  # Manual mode: user provides the extraction
        else:
            raise ValueError(f"Unsupported LLM provider: {llm_provider}")
    
    def _init_openai(self):
        """Initialize OpenAI client."""
        try:
            import openai
            self.client = openai.OpenAI(api_key=self.api_key)
        except ImportError:
            raise ImportError("OpenAI support requires: pip install openai")
    
    def _init_anthropic(self):
        """Initialize Anthropic client."""
        try:
            import anthropic
            self.client = anthropic.Anthropic(api_key=self.api_key)
        except ImportError:
            raise ImportError("Anthropic support requires: pip install anthropic")

    def _init_groq(self):
        """Initialize Groq client."""
        try:
            import groq
            self.client = groq.Groq(api_key=self.api_key)
        except ImportError:
            raise ImportError("Groq support requires: pip install groq")
    
    def _filter_content(self, text: str) -> str:
        """
        Filter text to keep only relevant parts for design pattern extraction.
        
        Strategy:
        1. Split into lines
        2. Keep lines with relevant keywords and surrounding context
        3. Always keep the first 50 lines (intro/abstract)
        """
        keywords = [
            "pattern", "design", "structure", "participants", "collaborations", 
            "consequences", "implementation", "sample", "code", "example", 
            "pros", "cons", "benefits", "drawbacks", "intent", "motivation",
            "applicability", "known uses", "related patterns", "class", "interface"
        ]
        
        lines = text.split('\n')
        if len(lines) < 200:
            return text
            
        kept_indices = set()
        
        # Always keep first 50 lines
        for i in range(min(50, len(lines))):
            kept_indices.add(i)
            
        # Scan rest
        for i in range(50, len(lines)):
            line_lower = lines[i].lower()
            if any(k in line_lower for k in keywords):
                # Keep this line and 2 lines context around it
                for j in range(max(0, i-2), min(len(lines), i+3)):
                    kept_indices.add(j)
                    
        filtered_lines = [lines[i] for i in sorted(kept_indices)]
        return '\n'.join(filtered_lines)

    def extract_pattern(self, text: str) -> Dict[str, Any]:
        """
        Extract pattern information from text.
        
        Args:
            text: Raw text containing pattern information
            
        Returns:
            dict: Extracted pattern data or error
        """
        # Filter content first
        filtered_text = self._filter_content(text)
        
        result = {}
        if self.llm_provider == "manual":
            result = self._manual_extraction(filtered_text)
        elif self.llm_provider == "openai":
            result = self._extract_with_openai(filtered_text)
        elif self.llm_provider == "anthropic":
            result = self._extract_with_anthropic(filtered_text)
        elif self.llm_provider == "groq":
            result = self._extract_with_groq(filtered_text)
            
        # Attach filtered text to result for debugging/saving
        if result.get('success'):
            result['filtered_text'] = filtered_text
            
        return result
    
    def _manual_extraction(self, text: str) -> Dict[str, Any]:
        """
        Manual extraction mode - prints prompt and waits for user input.
        
        This is useful when you want to use your own LLM interface
        (like Claude Desktop, ChatGPT web, etc.)
        """
        print("\n" + "="*80)
        print("MANUAL EXTRACTION MODE")
        print("="*80)
        print("\nCopy the following prompt and paste it into your LLM:")
        print("\n" + "-"*80)
        print(self.EXTRACTION_PROMPT.replace('{text}', text))
        print("-"*80)
        
        print("\n\nPaste the LLM's JSON response below (or type 'skip' to skip):")
        print("(End input with Ctrl+D on Unix/Mac or Ctrl+Z on Windows)\n")
        
        try:
            lines = []
            while True:
                try:
                    line = input()
                    if line.strip() == 'END_JSON':
                        break
                    if line.strip().lower() == 'skip':
                        return {"success": False, "error": "Extraction skipped by user"}
                    lines.append(line)
                except EOFError:
                    break
            
            json_response = "\n".join(lines)
            
            # Try to parse JSON
            pattern_data = json.loads(json_response)
            
            if "error" in pattern_data:
                return {"success": False, "error": pattern_data["error"]}
            
            return {"success": True, "data": pattern_data}
            
        except json.JSONDecodeError as e:
            return {
                "success": False,
                "error": f"Invalid JSON response: {str(e)}"
            }
        except KeyboardInterrupt:
            return {"success": False, "error": "Extraction cancelled by user"}
    
    def _extract_with_openai(self, text: str) -> Dict[str, Any]:
        """Extract using OpenAI API."""
        try:
            model = self.model_name or "gpt-4o"
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an expert at extracting structured information about design patterns. Always return valid JSON."},
                    {"role": "user", "content": self.EXTRACTION_PROMPT.replace('{text}', text)}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            json_response = response.choices[0].message.content
            pattern_data = json.loads(json_response)
            
            if "error" in pattern_data:
                return {"success": False, "error": pattern_data["error"]}
            
            return {"success": True, "data": pattern_data}
            
        except Exception as e:
            return {"success": False, "error": f"OpenAI API error: {str(e)}"}
    
    def _extract_with_anthropic(self, text: str) -> Dict[str, Any]:
        """Extract using Anthropic API."""
        try:
            model = self.model_name or "claude-3-5-sonnet-20241022"
            response = self.client.messages.create(
                model=model,
                max_tokens=4096,
                temperature=0.3,
                messages=[
                    {"role": "user", "content": self.EXTRACTION_PROMPT.replace('{text}', text)}
                ]
            )
            
            json_response = response.content[0].text
            
            # Clean up markdown code blocks if present
            if json_response.startswith("```"):
                json_response = json_response.split("```")[1]
                if json_response.startswith("json"):
                    json_response = json_response[4:]
            
            pattern_data = json.loads(json_response.strip())
            
            if "error" in pattern_data:
                return {"success": False, "error": pattern_data["error"]}
            
            return {"success": True, "data": pattern_data}
            
        except Exception as e:
            return {"success": False, "error": f"Anthropic API error: {str(e)}"}

    def _extract_with_groq(self, text: str) -> Dict[str, Any]:
        """Extract using Groq API."""
        try:
            # Truncate text to avoid context limit (approx 50k chars ~ 12k tokens)
            if len(text) > self.max_chars:
                text = text[:self.max_chars]
                print(f"⚠ Warning: Text truncated to first {self.max_chars} characters to fit context window.")

            model = self.model_name or "llama-3.3-70b-versatile"
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are an expert at extracting structured information about design patterns. Always return valid JSON."},
                    {"role": "user", "content": self.EXTRACTION_PROMPT.replace('{text}', text)}
                ],
                model=model,
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            json_response = chat_completion.choices[0].message.content
            pattern_data = json.loads(json_response)
            
            if "error" in pattern_data:
                return {"success": False, "error": pattern_data["error"]}
            
            return {"success": True, "data": pattern_data}
            
        except Exception as e:
            return {"success": False, "error": f"Groq API error: {str(e)}"}
    
    def get_prompt_template(self) -> str:
        """Return the extraction prompt template for reference."""
        return self.EXTRACTION_PROMPT
