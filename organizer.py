#!/usr/bin/env python3
"""
File organizer for any folder.
Automatically sorts files into Images, Documents, Compressed, and Miscellaneous folders.
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

# Define file categories
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png'],
    'Documents': ['.pdf', '.docx', '.ods', '.xls', '.xlsx', '.csv', '.ppt', '.pptx', '.txt'],
    'Compressed': ['.zip', '.tar', '.gz', '.rar', '.7z', '.bz2', '.xz', '.tgz']
}

def organize_folder(folder_path):
    """Organize files in the specified folder into categorized folders."""
    target_path = Path(folder_path).expanduser().resolve()
    
    if not target_path.exists():
        print(f"Error: Folder not found at {target_path}")
        return
    
    if not target_path.is_dir():
        print(f"Error: {target_path} is not a directory")
        return
    
    print(f"Starting file organization at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Scanning: {target_path}\n")
    
    moved_count = 0
    category_folders = set(FILE_CATEGORIES.keys()) | {'Miscellaneous'}
    
    # Create category folders if they don't exist
    for category in category_folders:
        category_path = target_path / category
        category_path.mkdir(exist_ok=True)
    
    # Scan and organize files
    for item in target_path.iterdir():
        # Skip if not a file or if it's inside a category folder
        if not item.is_file():
            continue
        
        file_ext = item.suffix.lower()
        category_found = None
        
        # Find matching category
        for category, extensions in FILE_CATEGORIES.items():
            if file_ext in extensions:
                category_found = category
                break
        
        # If no category found, use Miscellaneous
        if category_found is None:
            category_found = 'Miscellaneous'
        
        destination = target_path / category_found / item.name
        
        # Handle duplicate filenames
        if destination.exists():
            base = destination.stem
            counter = 1
            while destination.exists():
                destination = target_path / category_found / f"{base}_{counter}{file_ext}"
                counter += 1
        
        try:
            shutil.move(str(item), str(destination))
            print(f"✓ Moved: {item.name} → {category_found}/")
            moved_count += 1
        except Exception as e:
            print(f"✗ Error moving {item.name}: {e}")
    
    print(f"\n{'='*50}")
    print(f"Organization complete! Moved {moved_count} file(s).")
    print(f"{'='*50}")

if __name__ == "__main__":
    print("File Organizer")
    print("=" * 50)
    folder_input = input("Enter the folder path to organize (e.g., ~/Downloads): ").strip()
    
    if not folder_input:
        print("No folder specified. Exiting.")
    else:
        organize_folder(folder_input)
