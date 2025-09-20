#!/usr/bin/env python3
"""
Simple launcher for the PDF to PowerPoint Converter GUI
"""

import sys
import os
from pathlib import Path

def main():
    """Launch the GUI application."""
    try:
        # Add current directory to Python path
        current_dir = Path(__file__).parent
        sys.path.insert(0, str(current_dir))
        
        # Import and run the GUI
        from pdf_to_pptx_gui import main as gui_main
        gui_main()
        
    except ImportError as e:
        print(f"Error importing required modules: {e}")
        print("Please install the required dependencies:")
        print("pip install -r requirements.txt")
        input("Press Enter to exit...")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting GUI: {e}")
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()
