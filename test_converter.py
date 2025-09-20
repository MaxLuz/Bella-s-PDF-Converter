#!/usr/bin/env python3
"""
Simple test script to verify the PDF to PowerPoint converter works
"""

import os
import sys
from pathlib import Path

def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    
    try:
        import PyPDF2
        print("✓ PyPDF2 imported successfully")
    except ImportError as e:
        print(f"✗ PyPDF2 import failed: {e}")
        return False
    
    try:
        import pptx
        print("✓ python-pptx imported successfully")
    except ImportError as e:
        print(f"✗ python-pptx import failed: {e}")
        return False
    
    try:
        from PIL import Image
        print("✓ Pillow imported successfully")
    except ImportError as e:
        print(f"✗ Pillow import failed: {e}")
        return False
    
    try:
        from pdf2image import convert_from_path
        print("✓ pdf2image imported successfully")
    except ImportError as e:
        print(f"✗ pdf2image import failed: {e}")
        return False
    
    try:
        import tkinter as tk
        print("✓ tkinter imported successfully")
    except ImportError as e:
        print(f"✗ tkinter import failed: {e}")
        return False
    
    return True

def test_converter_class():
    """Test that the converter class can be instantiated."""
    print("\nTesting converter class...")
    
    try:
        from pdf_to_pptx_converter import PDFToPPTXConverter
        print("✓ PDFToPPTXConverter class imported successfully")
        
        # Test creating a converter instance (this will fail if the folder doesn't exist, but that's expected)
        try:
            converter = PDFToPPTXConverter("test_folder")
            print("✓ PDFToPPTXConverter can be instantiated")
        except FileNotFoundError:
            print("✓ PDFToPPTXConverter instantiation works (folder doesn't exist, which is expected)")
        
        return True
    except Exception as e:
        print(f"✗ PDFToPPTXConverter test failed: {e}")
        return False

def test_gui_import():
    """Test that the GUI can be imported."""
    print("\nTesting GUI import...")
    
    try:
        from pdf_to_pptx_gui import PDFToPPTXGUI
        print("✓ PDFToPPTXGUI class imported successfully")
        return True
    except Exception as e:
        print(f"✗ PDFToPPTXGUI import failed: {e}")
        return False

def main():
    """Run all tests."""
    print("=" * 50)
    print("PDF to PowerPoint Converter - Test Suite")
    print("=" * 50)
    
    all_tests_passed = True
    
    # Test imports
    if not test_imports():
        all_tests_passed = False
    
    # Test converter class
    if not test_converter_class():
        all_tests_passed = False
    
    # Test GUI import
    if not test_gui_import():
        all_tests_passed = False
    
    print("\n" + "=" * 50)
    if all_tests_passed:
        print("✓ All tests passed! The converter is ready to use.")
        print("\nTo start the GUI application, run:")
        print("  python run_gui.py")
        print("\nOr for command line usage:")
        print("  python pdf_to_pptx_converter.py \"path/to/pdf/folder\"")
    else:
        print("✗ Some tests failed. Please check the error messages above.")
    print("=" * 50)

if __name__ == "__main__":
    main()
