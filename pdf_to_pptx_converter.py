#!/usr/bin/env python3
"""
PDF to PowerPoint Converter
Converts PDF files to PowerPoint presentations where each PDF page becomes a slide with the page as background image.
"""

import os
import sys
import logging
from pathlib import Path
from typing import List, Tuple
import argparse

from pdf2image import convert_from_path
from pptx import Presentation
from pptx.util import Inches
from PIL import Image
import tempfile
import shutil

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('converter.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class PDFToPPTXConverter:
    """Main converter class for PDF to PowerPoint conversion."""
    
    def __init__(self, input_folder: str, output_folder: str = None, dpi: int = 300):
        """
        Initialize the converter.
        
        Args:
            input_folder: Path to folder containing PDF files
            output_folder: Path to folder where PPTX files will be saved (defaults to input_folder/output)
            dpi: DPI for image conversion (default: 300)
        """
        self.input_folder = Path(input_folder)
        self.output_folder = Path(output_folder) if output_folder else self.input_folder / "output"
        self.dpi = dpi
        
        # Create output folder if it doesn't exist
        self.output_folder.mkdir(parents=True, exist_ok=True)
        
        # Validate input folder
        if not self.input_folder.exists():
            raise FileNotFoundError(f"Input folder not found: {self.input_folder}")
    
    def get_pdf_files(self) -> List[Path]:
        """Get all PDF files from the input folder."""
        pdf_files = list(self.input_folder.glob("*.pdf"))
        logger.info(f"Found {len(pdf_files)} PDF files in {self.input_folder}")
        return pdf_files
    
    def convert_pdf_to_images(self, pdf_path: Path) -> List[Image.Image]:
        """
        Convert PDF pages to images.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            List of PIL Image objects
        """
        try:
            logger.info(f"Converting PDF to images: {pdf_path.name}")
            images = convert_from_path(pdf_path, dpi=self.dpi)
            logger.info(f"Successfully converted {len(images)} pages from {pdf_path.name}")
            return images
        except Exception as e:
            logger.error(f"Error converting PDF {pdf_path.name}: {str(e)}")
            raise
    
    def create_powerpoint(self, images: List[Image.Image], output_path: Path) -> None:
        """
        Create PowerPoint presentation from images.
        
        Args:
            images: List of PIL Image objects
            output_path: Path where to save the PPTX file
        """
        try:
            logger.info(f"Creating PowerPoint presentation: {output_path.name}")
            
            # Create a new presentation
            prs = Presentation()
            
            # Remove the default slide
            slide_layout = prs.slide_layouts[6]  # Blank layout
            
            for i, image in enumerate(images):
                # Create a new slide
                slide = prs.slides.add_slide(slide_layout)
                
                # Save image to temporary file
                with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as temp_file:
                    image.save(temp_file.name, 'PNG')
                    temp_image_path = temp_file.name
                
                try:
                    # Add image as background
                    left = Inches(0)
                    top = Inches(0)
                    width = Inches(10)  # Standard slide width
                    height = Inches(7.5)  # Standard slide height
                    
                    # Add the image to the slide
                    slide.shapes.add_picture(temp_image_path, left, top, width, height)
                    
                    logger.info(f"Added slide {i+1} to presentation")
                    
                finally:
                    # Clean up temporary file
                    os.unlink(temp_image_path)
            
            # Save the presentation
            prs.save(output_path)
            logger.info(f"Successfully saved presentation: {output_path}")
            
        except Exception as e:
            logger.error(f"Error creating PowerPoint {output_path.name}: {str(e)}")
            raise
    
    def convert_single_pdf(self, pdf_path: Path) -> Path:
        """
        Convert a single PDF file to PowerPoint.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Path to the created PPTX file
        """
        try:
            # Convert PDF to images
            images = self.convert_pdf_to_images(pdf_path)
            
            # Create output filename
            output_filename = pdf_path.stem + ".pptx"
            output_path = self.output_folder / output_filename
            
            # Create PowerPoint presentation
            self.create_powerpoint(images, output_path)
            
            return output_path
            
        except Exception as e:
            logger.error(f"Failed to convert {pdf_path.name}: {str(e)}")
            raise
    
    def convert_all_pdfs(self) -> List[Tuple[Path, Path]]:
        """
        Convert all PDF files in the input folder to PowerPoint presentations.
        
        Returns:
            List of tuples (input_pdf_path, output_pptx_path)
        """
        pdf_files = self.get_pdf_files()
        
        if not pdf_files:
            logger.warning("No PDF files found in the input folder")
            return []
        
        results = []
        successful_conversions = 0
        
        for pdf_path in pdf_files:
            try:
                output_path = self.convert_single_pdf(pdf_path)
                results.append((pdf_path, output_path))
                successful_conversions += 1
                logger.info(f"✓ Successfully converted: {pdf_path.name} -> {output_path.name}")
                
            except Exception as e:
                logger.error(f"✗ Failed to convert: {pdf_path.name} - {str(e)}")
                results.append((pdf_path, None))
        
        logger.info(f"Conversion complete: {successful_conversions}/{len(pdf_files)} files converted successfully")
        return results


def main():
    """Main function to run the converter."""
    parser = argparse.ArgumentParser(description="Convert PDF files to PowerPoint presentations")
    parser.add_argument("input_folder", help="Path to folder containing PDF files")
    parser.add_argument("-o", "--output", help="Output folder for PPTX files (default: input_folder/output)")
    parser.add_argument("--dpi", type=int, default=300, help="DPI for image conversion (default: 300)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose logging")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        # Create converter instance
        converter = PDFToPPTXConverter(
            input_folder=args.input_folder,
            output_folder=args.output,
            dpi=args.dpi
        )
        
        # Convert all PDFs
        results = converter.convert_all_pdfs()
        
        # Print summary
        print("\n" + "="*50)
        print("CONVERSION SUMMARY")
        print("="*50)
        
        successful = [r for r in results if r[1] is not None]
        failed = [r for r in results if r[1] is None]
        
        print(f"Total files processed: {len(results)}")
        print(f"Successfully converted: {len(successful)}")
        print(f"Failed conversions: {len(failed)}")
        
        if successful:
            print("\nSuccessfully converted files:")
            for input_path, output_path in successful:
                print(f"  {input_path.name} -> {output_path.name}")
        
        if failed:
            print("\nFailed conversions:")
            for input_path, _ in failed:
                print(f"  {input_path.name}")
        
        print(f"\nOutput folder: {converter.output_folder}")
        
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
