import argparse
import sys
from pathlib import Path

from .document_processor import DocumentProcessor
from .llm_extractor import LLMPatternExtractor
from .pattern_generator import PatternCardGenerator
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def print_header(title: str):
    """Print a formatted header."""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def print_success(message: str):
    """Print a success message."""
    print(f"✓ {message}")


def print_error(message: str):
    """Print an error message."""
    print(f"✗ ERROR: {message}", file=sys.stderr)


def print_info(message: str):
    """Print an info message."""
    print(f"ℹ {message}")


def run_pipeline(
    document_path: str,
    llm_provider: str = "manual",
    api_key: str = None,
    model_name: str = None,
    output_dir: str = None,
    output_filename: str = None,
    overwrite: bool = False
) -> bool:
    """
    Run the complete pipeline.
    
    Args:
        document_path: Path to the input document
        llm_provider: LLM provider to use ('manual', 'openai', 'anthropic')
        api_key: API key for LLM provider
        model_name: Specific model name to use
        output_dir: Custom output directory
        output_filename: Custom output filename
        overwrite: Whether to overwrite existing files
        
    Returns:
        bool: True if successful, False otherwise
    """
    print_header("Design Pattern Knowledge Base Pipeline")
    
    # Step 1: Document Processing
    print_info(f"Processing document: {document_path}")
    processor = DocumentProcessor()
    
    # Show available formats
    formats = processor.get_supported_formats()
    print_info(f"Available formats: {', '.join([k for k, v in formats.items() if v])}")
    
    result = processor.extract_text(document_path)
    
    if not result['success']:
        print_error(result['error'])
        return False
    
    print_success(f"Extracted {result['content_length']} characters from {result['document_type']} file")
    
    # Step 2: LLM Extraction
    print_header("Pattern Information Extraction")
    print_info(f"Using LLM provider: {llm_provider}")
    if model_name:
        print_info(f"Using model: {model_name}")
    
    extractor = LLMPatternExtractor(llm_provider=llm_provider, api_key=api_key, model_name=model_name)
    
    # Save raw text
    intermediate_dir = Path("intermediate_results")
    intermediate_dir.mkdir(exist_ok=True)
    
    raw_text_path = intermediate_dir / f"{Path(document_path).stem}_raw.txt"
    with open(raw_text_path, "w", encoding="utf-8") as f:
        f.write(result['content'])
    print_info(f"Saved raw text to: {raw_text_path}")

    extraction_result = extractor.extract_pattern(result['content'])
    
    if not extraction_result['success']:
        print_error(extraction_result['error'])
        return False
    
    # Save filtered text if available
    if 'filtered_text' in extraction_result:
        filtered_text_path = intermediate_dir / f"{Path(document_path).stem}_filtered.txt"
        with open(filtered_text_path, "w", encoding="utf-8") as f:
            f.write(extraction_result['filtered_text'])
        print_info(f"Saved filtered text to: {filtered_text_path}")
        
    pattern_data = extraction_result['data']
    
    # Save raw LLM response (JSON)
    llm_response_path = intermediate_dir / f"{Path(document_path).stem}_llm_response.json"
    with open(llm_response_path, "w", encoding="utf-8") as f:
        import json
        json.dump(pattern_data, f, indent=2)
    print_info(f"Saved LLM response to: {llm_response_path}")
    
    print_success(f"Extracted pattern: {pattern_data.get('name', 'Unknown')}")
    
    # Show extracted information summary
    print("\nExtracted Information:")
    print(f"  - Name: {pattern_data.get('name', 'N/A')}")
    print(f"  - Synonyms: {', '.join(pattern_data.get('synonyms', [])) or 'N/A'}")
    print(f"  - Use Cases: {len(pattern_data.get('use_cases', []))} found")
    print(f"  - Examples: {', '.join(pattern_data.get('examples', {}).keys()) or 'N/A'}")
    
    # Step 3: Generate Pattern Card
    print_header("Pattern Card Generation")
    
    generator = PatternCardGenerator(output_dir=output_dir)
    
    if not output_filename:
        # Auto-generate filename from pattern name
        output_filename = pattern_data['name'].lower().replace(' ', '-') + '.md'
    
    print_info(f"Generating card: {output_filename}")
    print_info(f"Output directory: {generator.output_dir}")
    
    gen_result = generator.generate_card(
        pattern_data=pattern_data,
        output_filename=output_filename,
        overwrite=overwrite
    )
    
    if not gen_result['success']:
        print_error(gen_result['error'])
        if 'hint' in gen_result:
            print_info(gen_result['hint'])
        return False
    
    print_success(f"Pattern card generated: {gen_result['file_path']}")
    
    # Step 4: Summary
    print_header("Pipeline Complete")
    print_success("Pattern successfully added to knowledge base!")
    print_info("The new pattern will be available after restarting the MCP server.")
    
    # List all patterns
    existing_patterns = generator.list_existing_patterns()
    print(f"\nTotal patterns in knowledge base: {len(existing_patterns)}")
    
    return True


def main():
    """Main entry point for the pipeline."""
    parser = argparse.ArgumentParser(
        description="Process documents and generate design pattern cards",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    parser.add_argument(
        'document_path',
        help='Path to the document to process (PDF, Markdown, DOCX, TXT)'
    )
    
    parser.add_argument(
        '--llm',
        choices=['manual', 'openai', 'anthropic', 'groq'],
        default='manual',
        help='LLM provider to use for extraction (default: manual)'
    )
    
    parser.add_argument(
        '--api-key',
        help='API key for the LLM provider (if needed)'
    )
    
    parser.add_argument(
        '--output-dir',
        help='Custom output directory for pattern cards'
    )
    
    parser.add_argument(
        '--output-filename',
        help='Custom output filename (auto-generated if not provided)'
    )
    
    parser.add_argument(
        '--overwrite',
        action='store_true',
        help='Overwrite existing pattern files'
    )
    
    parser.add_argument(
        '--list-patterns',
        action='store_true',
        help='List all existing patterns and exit'
    )
    
    args = parser.parse_args()
    
    # Handle --list-patterns
    if args.list_patterns:
        generator = PatternCardGenerator(output_dir=args.output_dir)
        patterns = generator.list_existing_patterns()
        print_header("Existing Patterns")
        for pattern in sorted(patterns):
            print(f"  - {pattern}")
        print(f"\nTotal: {len(patterns)} patterns")
        return
    
    # Validate document path
    if not Path(args.document_path).exists():
        print_error(f"Document not found: {args.document_path}")
        sys.exit(1)
    
    # Determine model name from env vars
    model_name = None
    if args.llm == 'groq':
        model_name = os.getenv('GROQ_MODEL')
    elif args.llm == 'openai':
        model_name = os.getenv('OPENAI_MODEL')
    elif args.llm == 'anthropic':
        model_name = os.getenv('ANTHROPIC_MODEL')

    # Run pipeline
    success = run_pipeline(
        document_path=args.document_path,
        llm_provider=args.llm,
        api_key=args.api_key,
        model_name=model_name,
        output_dir=args.output_dir,
        output_filename=args.output_filename,
        overwrite=args.overwrite
    )
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
