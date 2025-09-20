# 🌸 Bella's PDF to PowerPoint Converter

A beautiful Python tool that converts PDF files to PowerPoint presentations, where each PDF page becomes a slide with the page image as the background. Designed with love and a pink theme! 💕

## Features

- **Batch Processing**: Convert multiple PDF files at once
- **High Quality**: Configurable DPI for image conversion (default: 300 DPI)
- **Automatic Layout**: Each PDF page becomes a slide with proper aspect ratio
- **Error Handling**: Comprehensive logging and error reporting
- **Flexible Output**: Choose custom output directory or use default

## Requirements

- Python 3.7+
- Windows, macOS, or Linux
- **Two PDF processing options available:**
  - **Option 1**: `pdf2image` (requires poppler on Windows)
  - **Option 2**: `PyMuPDF` (no additional dependencies required - **Recommended**)

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **For Windows users (if pdf2image fails):**
   - **Recommended**: Use PyMuPDF version (no poppler required) - already included
   - **Alternative**: Install poppler for pdf2image:
     - Download from: https://github.com/oschwartz10612/poppler-windows/releases/
     - Extract and add the `bin` folder to your system PATH
     - Or run: `install_poppler.bat` (included in this package)

## Usage

### 🖥️ **GUI Version (Recommended)**

**Windows Users:**

- Double-click `launch_gui.bat` to start the GUI application
- Or run: `python run_gui.py`

**Linux/macOS Users:**

- Run: `python3 run_gui.py`

**GUI Features:**

- 📁 **Drag & Drop**: Simply drag PDF files into the application
- ⚙️ **Easy Settings**: Adjust quality (DPI) with a slider
- 📊 **Progress Tracking**: Real-time progress bar and logging
- 🎯 **Batch Processing**: Add multiple files or entire folders
- 🛑 **Stop/Start**: Control the conversion process
- 🔧 **Dual Engine Support**: Choose between pdf2image or PyMuPDF

### 💻 **Command Line Interface**

**Option 1: PyMuPDF Version (Recommended - No poppler required)**

```bash
# Basic usage - convert all PDFs in a folder
python pdf_to_pptx_converter_fitz.py "path/to/pdf/folder"

# Specify output folder
python pdf_to_pptx_converter_fitz.py "path/to/pdf/folder" -o "path/to/output/folder"

# High quality conversion (600 DPI)
python pdf_to_pptx_converter_fitz.py "path/to/pdf/folder" --dpi 600
```

**Option 2: pdf2image Version (Requires poppler)**

```bash
# Basic usage - convert all PDFs in a folder
python pdf_to_pptx_converter.py "path/to/pdf/folder"

# Specify output folder
python pdf_to_pptx_converter.py "path/to/pdf/folder" -o "path/to/output/folder"

# High quality conversion (600 DPI)
python pdf_to_pptx_converter.py "path/to/pdf/folder" --dpi 600

# Verbose logging
python pdf_to_pptx_converter.py "path/to/pdf/folder" -v
```

### Command Line Options

- `input_folder`: Path to folder containing PDF files (required)
- `-o, --output`: Output folder for PPTX files (default: input_folder/output)
- `--dpi`: DPI for image conversion (default: 300)
- `-v, --verbose`: Enable verbose logging

### Example

```bash
# Convert all PDFs in Documents/PDFs folder
python pdf_to_pptx_converter.py "C:\Users\Username\Documents\PDFs"

# Convert with high quality and custom output
python pdf_to_pptx_converter.py "C:\Users\Username\Documents\PDFs" -o "C:\Users\Username\Documents\Presentations" --dpi 600
```

## How It Works

1. **PDF Processing**: Uses `pdf2image` to convert each PDF page to a high-quality image
2. **Image Processing**: Uses PIL (Pillow) to handle image operations
3. **PowerPoint Creation**: Uses `python-pptx` to create slides with images as backgrounds
4. **Batch Processing**: Processes multiple PDFs sequentially and creates separate PPTX files

## Output

- Each PDF file generates a corresponding PPTX file with the same name
- Each PDF page becomes a slide in the PowerPoint presentation
- Images are set as slide backgrounds with proper aspect ratio
- Output files are saved in the specified output folder (or `input_folder/output` by default)

## Logging

The tool creates detailed logs in:

- Console output (with timestamps)
- `converter.log` file in the current directory

## Troubleshooting

### Common Issues

1. **"pdf2image" errors on Windows:**

   - Install poppler-utils as described in the installation section
   - Ensure poppler is in your system PATH

2. **Memory issues with large PDFs:**

   - Reduce the DPI setting (e.g., `--dpi 150`)
   - Process PDFs one at a time

3. **Permission errors:**
   - Ensure you have write permissions to the output folder
   - Close any open PowerPoint files that might be in the output directory

### Performance Tips

- **DPI Settings:**

  - 150 DPI: Fast conversion, lower quality
  - 300 DPI: Balanced quality and speed (default)
  - 600 DPI: High quality, slower conversion

- **Large Files:**
  - Process large PDFs individually
  - Consider splitting very large PDFs before conversion

## File Structure

```
PDF-Slideshow Converter/
├── pdf_to_pptx_converter.py      # Command-line converter (pdf2image)
├── pdf_to_pptx_converter_fitz.py # Command-line converter (PyMuPDF)
├── pdf_to_pptx_gui.py           # GUI application (both engines)
├── run_gui.py                   # GUI launcher
├── launch_gui.bat               # Windows GUI launcher
├── convert_pdfs.bat             # Windows command-line launcher
├── convert_pdfs.sh              # Linux/macOS command-line launcher
├── install_poppler.bat          # Poppler installation helper
├── test_converter.py            # Test script
├── test_fitz_converter.py       # PyMuPDF test script
├── example_usage.py             # Usage examples
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── converter.log                # Generated log file
```

## Dependencies

- `PyPDF2`: PDF file handling
- `python-pptx`: PowerPoint file creation
- `Pillow`: Image processing
- `pdf2image`: PDF to image conversion (requires poppler)
- `PyMuPDF`: Alternative PDF to image conversion (no poppler required)
- `pathlib`: Modern path handling

## License

This project is open source and available under the MIT License.
