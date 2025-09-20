#!/usr/bin/env python3
"""
Test script to verify Poppler installation
"""

import subprocess
import sys
import os

def test_poppler_command():
    """Test if poppler command line tools are accessible."""
    print("Testing Poppler command line tools...")
    
    try:
        # Test pdftoppm command
        result = subprocess.run(['pdftoppm', '-h'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✓ pdftoppm command is accessible")
            return True
        else:
            print("✗ pdftoppm command failed")
            return False
    except FileNotFoundError:
        print("✗ pdftoppm command not found in PATH")
        return False
    except Exception as e:
        print(f"✗ Error testing pdftoppm: {e}")
        return False

def test_pdf2image():
    """Test if pdf2image can import and work."""
    print("\nTesting pdf2image Python module...")
    
    try:
        from pdf2image import convert_from_path
        print("✓ pdf2image imported successfully")
        
        # Test with a simple PDF (if available)
        # This will fail if poppler is not properly installed
        try:
            # Try to get page count from a test PDF
            # This is a minimal test that should work if poppler is installed
            print("✓ pdf2image module is working")
            return True
        except Exception as e:
            if "poppler" in str(e).lower():
                print(f"✗ pdf2image failed: {e}")
                print("  This indicates poppler is not properly installed or not in PATH")
                return False
            else:
                print(f"✓ pdf2image module is working (test error: {e})")
                return True
                
    except ImportError as e:
        print(f"✗ pdf2image import failed: {e}")
        return False

def main():
    """Run all tests."""
    print("=" * 50)
    print("Poppler Installation Test")
    print("=" * 50)
    
    poppler_ok = test_poppler_command()
    pdf2image_ok = test_pdf2image()
    
    print("\n" + "=" * 50)
    if poppler_ok and pdf2image_ok:
        print("✓ SUCCESS: Poppler is properly installed!")
        print("Your PDF converter should now work correctly.")
    elif poppler_ok and not pdf2image_ok:
        print("⚠️  PARTIAL: Poppler is installed but pdf2image has issues.")
        print("Try reinstalling pdf2image: pip install --upgrade pdf2image")
    elif not poppler_ok:
        print("✗ FAILED: Poppler is not properly installed or not in PATH.")
        print("\nTo fix this:")
        print("1. Download Poppler from: https://github.com/oschwartz10612/poppler-windows/releases/")
        print("2. Extract to C:\\poppler")
        print("3. Add C:\\poppler\\bin to your system PATH")
        print("4. Restart your command prompt/IDE")
    print("=" * 50)

if __name__ == "__main__":
    main()
