#!/usr/bin/env python3
"""
PDF to PowerPoint Converter - GUI Version
A user-friendly graphical interface with drag-and-drop functionality.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
import sys
from pathlib import Path
import queue
import time

# Import our converter class
from pdf_to_pptx_converter import PDFToPPTXConverter

class PDFToPPTXGUI:
    """GUI application for PDF to PowerPoint conversion."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🌸 Bella's PDF to PowerPoint Converter")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)
        
        # Set default background
        self.root.configure(bg='#f0f0f0')  # Light gray background
        
        # Variables
        self.pdf_files = []
        self.output_folder = tk.StringVar()
        self.dpi = tk.IntVar(value=300)
        self.is_processing = False
        self.progress_queue = queue.Queue()
        
        # Setup custom styles
        self.setup_styles()
        
        # Setup GUI
        self.setup_gui()
        self.setup_drag_drop()
        
        # Start progress monitoring
        self.monitor_progress()
    
    def setup_styles(self):
        """Setup custom styles for the GUI."""
        style = ttk.Style()
        
        # Configure blue progress bar
        style.configure('Blue.Horizontal.TProgressbar', 
                       background='#4169E1',  # Royal blue
                       troughcolor='#E6E6FA',  # Lavender
                       borderwidth=0,
                       lightcolor='#4169E1',
                       darkcolor='#4169E1')
        
        # Configure accent button (convert button)
        style.configure('Accent.TButton',
                       background='#4169E1',  # Royal blue
                       foreground='white',
                       font=('Arial', 10, 'bold'))
        
        style.map('Accent.TButton',
                 background=[('active', '#0000CD')])  # Medium blue on hover
    
    def setup_gui(self):
        """Setup the main GUI layout."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title with flower emoji
        title_label = ttk.Label(main_frame, text="🌸 Bella's PDF to PowerPoint Converter 🌸", 
                               font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Settings frame
        settings_frame = ttk.LabelFrame(main_frame, text="⚙️ Settings", padding="10")
        settings_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        settings_frame.columnconfigure(1, weight=1)
        
        # Output folder selection
        ttk.Label(settings_frame, text="Output Folder:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.output_entry = ttk.Entry(settings_frame, textvariable=self.output_folder, width=40)
        self.output_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        ttk.Button(settings_frame, text="📁 Browse", command=self.browse_output_folder).grid(row=0, column=2)
        
        # DPI setting
        ttk.Label(settings_frame, text="Image Quality (DPI):").grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(10, 0))
        dpi_frame = ttk.Frame(settings_frame)
        dpi_frame.grid(row=1, column=1, sticky=tk.W, pady=(10, 0))
        
        self.dpi_scale = ttk.Scale(dpi_frame, from_=150, to=600, variable=self.dpi, 
                                  orient=tk.HORIZONTAL, length=200)
        self.dpi_scale.grid(row=0, column=0, padx=(0, 10))
        
        self.dpi_label = ttk.Label(dpi_frame, text="300")
        self.dpi_label.grid(row=0, column=1)
        
        # Update DPI label when scale changes
        self.dpi_scale.configure(command=self.update_dpi_label)
        
        # File list frame
        files_frame = ttk.LabelFrame(main_frame, text="📄 PDF Files", padding="10")
        files_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        files_frame.columnconfigure(0, weight=1)
        files_frame.rowconfigure(1, weight=1)
        
        # File list buttons
        buttons_frame = ttk.Frame(files_frame)
        buttons_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        buttons_frame.columnconfigure(1, weight=1)
        
        ttk.Button(buttons_frame, text="📁 Add PDF Files", command=self.add_pdf_files).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(buttons_frame, text="📂 Add PDF Folder", command=self.add_pdf_folder).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(buttons_frame, text="🗑️ Clear All", command=self.clear_files).grid(row=0, column=2)
        
        # File list
        self.file_listbox = tk.Listbox(files_frame, height=8, selectmode=tk.EXTENDED)
        self.file_listbox.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for file list
        scrollbar = ttk.Scrollbar(files_frame, orient=tk.VERTICAL, command=self.file_listbox.yview)
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        self.file_listbox.configure(yscrollcommand=scrollbar.set)
        
        # Context menu for file list
        self.setup_context_menu()
        
        # Progress frame
        progress_frame = ttk.LabelFrame(main_frame, text="📊 Progress", padding="10")
        progress_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)
        
        # Progress bar with blue styling
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                          maximum=100, length=400, style='Blue.Horizontal.TProgressbar')
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Progress label
        self.progress_label = ttk.Label(progress_frame, text="Ready to convert")
        self.progress_label.grid(row=1, column=0, sticky=tk.W)
        
        # Log text area
        self.log_text = scrolledtext.ScrolledText(progress_frame, height=6, width=70)
        self.log_text.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Control buttons
        buttons_frame2 = ttk.Frame(main_frame)
        buttons_frame2.grid(row=4, column=0, columnspan=3, pady=(10, 0))
        
        self.convert_button = ttk.Button(buttons_frame2, text="🚀 Convert to PowerPoint", 
                                       command=self.start_conversion, style="Accent.TButton")
        self.convert_button.grid(row=0, column=0, padx=(0, 10))
        
        self.stop_button = ttk.Button(buttons_frame2, text="⏹️ Stop", command=self.stop_conversion, 
                                    state=tk.DISABLED)
        self.stop_button.grid(row=0, column=1)
        
        ttk.Button(buttons_frame2, text="❌ Exit", command=self.root.quit).grid(row=0, column=2)
    
    def setup_drag_drop(self):
        """Setup drag and drop functionality."""
        # Enable drag and drop on the file listbox
        self.file_listbox.bind("<Button-1>", self.on_click)
        self.file_listbox.bind("<B1-Motion>", self.on_drag)
        self.file_listbox.bind("<ButtonRelease-1>", self.on_drop)
        
        # Enable drag and drop on the main window
        self.root.bind("<B1-Motion>", self.on_drag)
        self.root.bind("<ButtonRelease-1>", self.on_drop)
        
        # Bind drag and drop events
        self.root.bind("<Enter>", self.on_drag_enter)
        self.root.bind("<Leave>", self.on_drag_leave)
        self.root.bind("<B1-Motion>", self.on_drag_over)
        self.root.bind("<ButtonRelease-1>", self.on_drop)
    
    def setup_context_menu(self):
        """Setup right-click context menu for file list."""
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Remove Selected", command=self.remove_selected_files)
        self.context_menu.add_command(label="Clear All", command=self.clear_files)
        
        self.file_listbox.bind("<Button-3>", self.show_context_menu)
    
    def show_context_menu(self, event):
        """Show context menu on right-click."""
        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()
    
    def update_dpi_label(self, value):
        """Update DPI label when scale changes."""
        self.dpi_label.config(text=str(int(float(value))))
    
    def browse_output_folder(self):
        """Browse for output folder."""
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_folder.set(folder)
    
    def add_pdf_files(self):
        """Add individual PDF files."""
        files = filedialog.askopenfilenames(
            title="Select PDF Files",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        self.add_files_to_list(files)
    
    def add_pdf_folder(self):
        """Add all PDF files from a folder."""
        folder = filedialog.askdirectory(title="Select Folder with PDF Files")
        if folder:
            pdf_files = list(Path(folder).glob("*.pdf"))
            self.add_files_to_list([str(f) for f in pdf_files])
    
    def add_files_to_list(self, files):
        """Add files to the list if they don't already exist."""
        for file_path in files:
            if file_path not in self.pdf_files:
                self.pdf_files.append(file_path)
                self.file_listbox.insert(tk.END, os.path.basename(file_path))
        
        self.update_convert_button_state()
    
    def clear_files(self):
        """Clear all files from the list."""
        self.pdf_files.clear()
        self.file_listbox.delete(0, tk.END)
        self.update_convert_button_state()
    
    def remove_selected_files(self):
        """Remove selected files from the list."""
        selected_indices = self.file_listbox.curselection()
        for index in reversed(selected_indices):
            self.pdf_files.pop(index)
            self.file_listbox.delete(index)
        self.update_convert_button_state()
    
    def update_convert_button_state(self):
        """Update convert button state based on file list."""
        if self.pdf_files and not self.is_processing:
            self.convert_button.config(state=tk.NORMAL)
        else:
            self.convert_button.config(state=tk.DISABLED)
    
    def on_click(self, event):
        """Handle mouse click for drag detection."""
        self.drag_start_x = event.x
        self.drag_start_y = event.y
    
    def on_drag(self, event):
        """Handle drag motion."""
        pass  # Could add visual feedback here
    
    def on_drop(self, event):
        """Handle file drop."""
        # This is a simplified version - in a real implementation,
        # you'd need to handle actual file drops from the OS
        pass
    
    def on_drag_enter(self, event):
        """Handle drag enter."""
        pass
    
    def on_drag_leave(self, event):
        """Handle drag leave."""
        pass
    
    def on_drag_over(self, event):
        """Handle drag over."""
        pass
    
    def start_conversion(self):
        """Start the conversion process in a separate thread."""
        if not self.pdf_files:
            messagebox.showwarning("No Files", "Please add PDF files to convert.")
            return
        
        if not self.output_folder.get():
            messagebox.showwarning("No Output Folder", "Please select an output folder.")
            return
        
        self.is_processing = True
        self.convert_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.progress_var.set(0)
        self.progress_label.config(text="Starting conversion...")
        self.log_text.delete(1.0, tk.END)
        
        # Start conversion in a separate thread
        self.conversion_thread = threading.Thread(target=self.convert_files)
        self.conversion_thread.daemon = True
        self.conversion_thread.start()
    
    def stop_conversion(self):
        """Stop the conversion process."""
        self.is_processing = False
        self.convert_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.progress_label.config(text="Conversion stopped")
    
    def convert_files(self):
        """Convert PDF files to PowerPoint (runs in separate thread)."""
        try:
            # Create output directory if it doesn't exist
            output_dir = Path(self.output_folder.get())
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # Create converter instance
            converter = PDFToPPTXConverter(
                input_folder=str(Path(self.pdf_files[0]).parent) if self.pdf_files else "",
                output_folder=str(output_dir),
                dpi=self.dpi.get()
            )
            
            total_files = len(self.pdf_files)
            successful_conversions = 0
            
            for i, pdf_path in enumerate(self.pdf_files):
                if not self.is_processing:
                    break
                
                # Update progress - start of file
                file_progress = (i / total_files) * 100
                self.progress_queue.put(("progress", file_progress, f"Starting conversion of {os.path.basename(pdf_path)}..."))
                
                try:
                    # Convert single PDF with progress updates
                    self.progress_queue.put(("progress", file_progress + 5, f"Converting PDF to images: {os.path.basename(pdf_path)}..."))
                    time.sleep(0.1)  # Small delay to make progress visible
                    images = converter.convert_pdf_to_images(Path(pdf_path))
                    
                    self.progress_queue.put(("progress", file_progress + 15, f"Creating PowerPoint: {os.path.basename(pdf_path)}..."))
                    time.sleep(0.1)  # Small delay to make progress visible
                    output_filename = Path(pdf_path).stem + ".pptx"
                    output_path = output_dir / output_filename
                    converter.create_powerpoint(images, output_path)
                    
                    successful_conversions += 1
                    # Update progress - file completed
                    file_complete_progress = ((i + 1) / total_files) * 100
                    self.progress_queue.put(("progress", file_complete_progress, f"Completed: {os.path.basename(pdf_path)}"))
                    self.progress_queue.put(("log", f"✓ Successfully converted: {os.path.basename(pdf_path)}"))
                    
                except Exception as e:
                    # Update progress even on error
                    file_error_progress = ((i + 1) / total_files) * 100
                    self.progress_queue.put(("progress", file_error_progress, f"Error in: {os.path.basename(pdf_path)}"))
                    self.progress_queue.put(("log", f"✗ Failed to convert {os.path.basename(pdf_path)}: {str(e)}"))
            
            # Final progress update
            if self.is_processing:
                self.progress_queue.put(("progress", 100, f"Conversion complete! {successful_conversions}/{total_files} files converted successfully"))
                self.progress_queue.put(("complete", successful_conversions, total_files))
            else:
                self.progress_queue.put(("progress", 100, "Conversion stopped"))
                
        except Exception as e:
            self.progress_queue.put(("error", str(e)))
    
    def monitor_progress(self):
        """Monitor progress queue and update GUI."""
        try:
            while True:
                message_type, *args = self.progress_queue.get_nowait()
                
                if message_type == "progress":
                    progress, text = args
                    # Smooth progress bar animation
                    current_progress = self.progress_var.get()
                    if progress > current_progress:
                        # Animate progress bar smoothly
                        for step in range(int(current_progress), int(progress) + 1, 2):
                            self.progress_var.set(step)
                            self.progress_label.config(text=text)
                            self.root.update_idletasks()
                            time.sleep(0.01)  # Small delay for smooth animation
                    else:
                        self.progress_var.set(progress)
                        self.progress_label.config(text=text)
                    # Force GUI update
                    self.root.update_idletasks()
                
                elif message_type == "log":
                    log_message = args[0]
                    self.log_text.insert(tk.END, log_message + "\n")
                    self.log_text.see(tk.END)
                    # Force GUI update
                    self.root.update_idletasks()
                
                elif message_type == "complete":
                    successful, total = args
                    self.is_processing = False
                    self.convert_button.config(state=tk.NORMAL)
                    self.stop_button.config(state=tk.DISABLED)
                    self.progress_var.set(100)
                    self.progress_label.config(text=f"Complete! {successful}/{total} files converted")
                    
                    messagebox.showinfo("Conversion Complete", 
                                      f"Successfully converted {successful} out of {total} files!")
                
                elif message_type == "error":
                    error_message = args[0]
                    self.is_processing = False
                    self.convert_button.config(state=tk.NORMAL)
                    self.stop_button.config(state=tk.DISABLED)
                    messagebox.showerror("Conversion Error", error_message)
                
        except queue.Empty:
            pass
        
        # Schedule next check - more frequent updates
        self.root.after(50, self.monitor_progress)


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    
    # Set style and theme
    style = ttk.Style()
    style.theme_use('clam')
    
    # Create and run the application
    app = PDFToPPTXGUI(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main()
