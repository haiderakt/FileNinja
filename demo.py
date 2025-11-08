"""
FileNinja Demo Script

This script creates a demo folder with sample files and demonstrates
FileNinja's capabilities.
"""

import os
from pathlib import Path
import tempfile
import shutil


def create_demo_files():
    """Create a temporary directory with sample files for demonstration."""
    
    # Create a demo directory in the user's temp folder
    demo_path = Path(tempfile.gettempdir()) / "fileninja_demo"
    
    # Clean up if it already exists
    if demo_path.exists():
        shutil.rmtree(demo_path)
    
    demo_path.mkdir()
    
    # Create sample files with various naming issues
    sample_files = [
        "My Document 1.txt",
        "My Document 2.txt",
        "vacation photo.jpg",
        "IMG 001.jpg",
        "IMG 002.jpg",
        "report FINAL.pdf",
        "report FINAL v2.pdf",
        "Screenshot 2025-11-08.png",
        "random file name.docx",
        "Another File.xlsx",
    ]
    
    for filename in sample_files:
        (demo_path / filename).write_text(f"Sample content for {filename}")
    
    # Create a subdirectory with more files
    subdir = demo_path / "photos"
    subdir.mkdir()
    
    photo_files = [
        "vacation 1.jpg",
        "vacation 2.jpg",
        "family photo.png",
    ]
    
    for filename in photo_files:
        (subdir / filename).write_text(f"Sample content for {filename}")
    
    return demo_path


def print_demo_instructions(demo_path):
    """Print instructions for using the demo."""
    
    print("\n" + "="*70)
    print("🥷 FileNinja Demo Environment Created!")
    print("="*70)
    print(f"\nDemo folder: {demo_path}\n")
    
    print("Sample files created with common naming issues:")
    print("  • Spaces in filenames")
    print("  • Inconsistent capitalization")
    print("  • Unclear numbering")
    print("  • Generic prefixes (IMG, Screenshot, etc.)\n")
    
    print("="*70)
    print("Try these commands to see FileNinja in action:")
    print("="*70)
    
    # Use raw string or escape backslashes for Windows paths
    path_str = str(demo_path).replace("\\", "\\\\")
    
    commands = [
        ("1. Scan the demo folder", f'fileninja scan --path "{demo_path}"'),
        
        ("2. Preview replacing spaces with underscores", 
         f'fileninja preview --path "{demo_path}" --replace " " "_"'),
        
        ("3. Preview adding a date prefix",
         f'fileninja preview --path "{demo_path}" --prefix "2025-11-08_"'),
        
        ("4. Preview multiple changes at once",
         f'fileninja preview --path "{demo_path}" --replace " " "_" --lowercase'),
        
        ("5. Scan recursively (including subdirectories)",
         f'fileninja scan --path "{demo_path}" --recursive'),
        
        ("6. Preview changes only for .jpg files",
         f'fileninja preview --path "{demo_path}" --pattern "*.jpg" --replace "IMG " "photo_" --number'),
        
        ("7. Actually rename files (after previewing!)",
         f'fileninja rename --path "{demo_path}" --replace " " "_" --lowercase'),
        
        ("8. Undo the last operation",
         'fileninja undo'),
        
        ("9. View operation history",
         'fileninja history'),
    ]
    
    for i, (description, command) in enumerate(commands, 1):
        print(f"\n{description}:")
        print(f"  {command}")
    
    print("\n" + "="*70)
    print("💡 Tips:")
    print("="*70)
    print("  • Always use 'preview' before 'rename' to see what will happen")
    print("  • You can combine multiple rules (--replace, --prefix, --suffix, etc.)")
    print("  • Use 'undo' if you make a mistake")
    print("  • The demo folder will be preserved so you can experiment")
    print("  • To reset the demo, just run this script again")
    print("\n" + "="*70)
    
    print(f"\n📁 Demo folder location: {demo_path}")
    print("🗑️  To clean up: Delete the folder above when you're done\n")


def main():
    """Run the demo setup."""
    print("Setting up FileNinja demo environment...")
    
    demo_path = create_demo_files()
    print_demo_instructions(demo_path)
    
    # Open the folder in file explorer (Windows)
    if os.name == 'nt':
        try:
            os.startfile(demo_path)
            print("✅ Demo folder opened in File Explorer")
        except:
            pass


if __name__ == "__main__":
    main()
