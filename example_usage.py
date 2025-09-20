#!/usr/bin/env python3
"""
Example usage of the PDF to PowerPoint Converter
This script demonstrates how to use the converter programmatically
"""

import os
from pathlib import Path
from pdf_to_pptx_converter import PDFToPPTXConverter

def example_usage():
    """Example of how to use the converter programmatically."""
    
    # Example 1: Basic usage with default settings
    print("Example 1: Basic conversion")
    print("-" * 40)
    
    # Replace with your actual PDF folder path
    input_folder = "path/to/your/pdf/folder"
    
    if not os.path.exists(input_folder):
        print(f"Please update the input_folder variable to point to your PDF folder")
        print(f"Current path: {input_folder}")
        return
    
    try:
        # Create converter instance
        converter = PDFToPPTXConverter(input_folder=input_folder)
        
        # Convert all PDFs
        results = converter.convert_all_pdfs()
        
        # Print results
        print(f"Converted {len([r for r in results if r[1] is not None])} files successfully")
        
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "="*50)
    
    # Example 2: Custom settings
    print("Example 2: Custom output folder and DPI")
    print("-" * 40)
    
    try:
        # Create converter with custom settings
        converter = PDFToPPTXConverter(
            input_folder=input_folder,
            output_folder="custom_output_folder",
            dpi=600  # High quality
        )
        
        # Convert all PDFs
        results = converter.convert_all_pdfs()
        
        print(f"High-quality conversion complete!")
        print(f"Output folder: {converter.output_folder}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    example_usage()
