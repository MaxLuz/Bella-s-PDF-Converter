#!/bin/bash
# PDF to PowerPoint Converter - Linux/macOS Shell Script
# This script provides an easy way to run the converter on Linux/macOS

echo "========================================"
echo "PDF to PowerPoint Converter"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.7+ and try again"
    exit 1
fi

# Check if input folder is provided
if [ -z "$1" ]; then
    echo "Usage: ./convert_pdfs.sh path/to/pdf/folder [output_folder] [dpi]"
    echo
    echo "Examples:"
    echo "  ./convert_pdfs.sh ~/Documents/PDFs"
    echo "  ./convert_pdfs.sh ~/Documents/PDFs ~/Output 600"
    echo
    read -p "Enter path to PDF folder: " input_folder
    if [ -z "$input_folder" ]; then
        echo "No folder specified. Exiting."
        exit 1
    fi
else
    input_folder="$1"
fi

# Set output folder (second parameter or default)
if [ -z "$2" ]; then
    output_folder=""
else
    output_folder="-o \"$2\""
fi

# Set DPI (third parameter or default)
if [ -z "$3" ]; then
    dpi=300
else
    dpi="$3"
fi

echo "Input folder: $input_folder"
if [ -n "$2" ]; then
    echo "Output folder: $2"
fi
echo "DPI: $dpi"
echo

# Check if input folder exists
if [ ! -d "$input_folder" ]; then
    echo "ERROR: Input folder does not exist: $input_folder"
    exit 1
fi

# Install dependencies if needed
echo "Checking dependencies..."
pip3 install -r requirements.txt > /dev/null 2>&1

# Run the converter
echo "Starting conversion..."
echo
python3 pdf_to_pptx_converter.py "$input_folder" $output_folder --dpi $dpi

echo
echo "Conversion complete! Check the output folder for your PowerPoint files."
echo
