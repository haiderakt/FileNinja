# FileNinja Installation Script for Windows PowerShell
# Run this script to set up FileNinja on your system

Write-Host "🥷 FileNinja Installation Script" -ForegroundColor Cyan
Write-Host "=================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.7+ from https://www.python.org/" -ForegroundColor Red
    exit 1
}

# Check if pip is available
Write-Host "Checking pip installation..." -ForegroundColor Yellow
try {
    $pipVersion = pip --version 2>&1
    Write-Host "✓ Found pip" -ForegroundColor Green
} catch {
    Write-Host "✗ pip not found. Please ensure pip is installed." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Installing FileNinja dependencies..." -ForegroundColor Yellow
Write-Host ""

# Install dependencies
pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dependencies installed successfully" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install dependencies" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Installing FileNinja..." -ForegroundColor Yellow
Write-Host ""

# Install FileNinja in development mode
pip install -e .

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ FileNinja installed successfully" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install FileNinja" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Verifying installation..." -ForegroundColor Yellow
Write-Host ""

# Verify installation
try {
    fileninja version
    Write-Host ""
    Write-Host "=================================" -ForegroundColor Cyan
    Write-Host "✓ Installation completed successfully!" -ForegroundColor Green
    Write-Host "=================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "  1. Run: python demo.py           - to create a demo environment"
    Write-Host "  2. Run: fileninja --help         - to see all commands"
    Write-Host "  3. Run: fileninja scan           - to scan current directory"
    Write-Host ""
    Write-Host "Quick example:" -ForegroundColor Yellow
    Write-Host '  fileninja preview --path "C:\Users\YourName\Downloads" --replace " " "_"'
    Write-Host ""
    Write-Host "Read QUICKSTART.md for more information!" -ForegroundColor Cyan
    Write-Host ""
} catch {
    Write-Host "✗ Installation verification failed" -ForegroundColor Red
    Write-Host "The 'fileninja' command is not available in your PATH" -ForegroundColor Red
    Write-Host "You may need to restart your terminal or add Python Scripts to your PATH" -ForegroundColor Yellow
}
