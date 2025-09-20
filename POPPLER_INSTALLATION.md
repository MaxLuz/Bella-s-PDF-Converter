# Poppler Installation Guide for Windows

## What is Poppler?

Poppler is a PDF rendering library that `pdf2image` uses to convert PDF pages into images. It's a separate system dependency that needs to be installed on your Windows machine.

## Quick Installation (Recommended)

### Method 1: Automatic Installation

1. **Run as Administrator**: Right-click on `install_poppler_windows.bat` and select "Run as administrator"
2. **Wait for completion**: The script will download and install Poppler automatically
3. **Restart your command prompt/IDE**: Close and reopen your terminal/IDE
4. **Test**: Run `python test_converter.py` to verify installation

### Method 2: Manual Installation

1. **Download Poppler**:

   - Go to: https://github.com/oschwartz10612/poppler-windows/releases/
   - Download the latest `Release-XX.XX.X-X.zip` file
   - Extract it to `C:\poppler` (create the folder if it doesn't exist)

2. **Add to PATH**:

   - Press `Win + R`, type `sysdm.cpl`, press Enter
   - Click "Environment Variables"
   - Under "System Variables", find and select "Path", click "Edit"
   - Click "New" and add: `C:\poppler\bin`
   - Click "OK" on all dialogs

3. **Restart**: Close and reopen your command prompt/IDE

### Method 3: Using Conda (if you have Anaconda/Miniconda)

```bash
conda install -c conda-forge poppler
```

## Verify Installation

After installation, test with:

```bash
python test_converter.py
```

You should see:

```
✓ pdf2image imported successfully
✓ All tests passed! The converter is ready to use.
```

## Troubleshooting

### "poppler not found" error

- Make sure you restarted your command prompt/IDE after installation
- Check that `C:\poppler\bin` is in your PATH
- Try running: `C:\poppler\bin\pdftoppm.exe -h` in command prompt

### Permission errors

- Run the installation script as Administrator
- Or manually add to PATH through System Properties

### Still having issues?

- Try the manual installation method
- Make sure you downloaded the correct version for your system (64-bit)
- Check that the poppler folder structure is: `C:\poppler\bin\pdftoppm.exe`

## File Structure After Installation

```
C:\poppler\
├── bin\
│   ├── pdftoppm.exe
│   ├── pdftocairo.exe
│   └── ... (other poppler tools)
└── ... (other files)
```

Once Poppler is installed, your PDF converter will work perfectly!
