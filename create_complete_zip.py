"""
Create a complete zip of the Hemomemo Ultra-People folder
Excludes existing zip files from being included
"""

import os
import zipfile
import shutil
from datetime import datetime

def create_complete_zip(source_folder, output_name=None):
    """
    Create a complete zip file of the source folder
    
    Args:
        source_folder: Path to the folder to be zipped
        output_name: Optional name for the output zip file
    """
    if not os.path.exists(source_folder):
        print(f"Error: Source folder '{source_folder}' does not exist")
        return False
    
    # Generate output name if not provided
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"hemomemo_ultra_people_{timestamp}.zip"
    
    output_path = os.path.join(os.path.dirname(source_folder), output_name)
    
    print(f"Creating zip: {output_path}")
    print(f"Source folder: {source_folder}")
    
    try:
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Walk through all directories and files
            for root, dirs, files in os.walk(source_folder):
                # Skip .git directory if it exists
                if '.git' in dirs:
                    dirs.remove('.git')
                
                for file in files:
                    # Skip existing zip files
                    if file.endswith('.zip'):
                        print(f"Skipping existing zip file: {file}")
                        continue
                    
                    # Create full file path
                    file_path = os.path.join(root, file)
                    # Create archive name (relative to source folder)
                    archive_name = os.path.relpath(file_path, source_folder)
                    
                    print(f"Adding: {archive_name}")
                    zipf.write(file_path, archive_name)
        
        # Get file size information
        file_size = os.path.getsize(output_path)
        print(f"\nZip file created successfully!")
        print(f"Output file: {output_path}")
        print(f"File size: {file_size:,} bytes ({file_size/1024/1024:.2f} MB)")
        
        return True
    
    except Exception as e:
        print(f"Error creating zip file: {str(e)}")
        return False

def verify_zip_integrity(zip_path):
    """
    Verify the integrity of the created zip file
    
    Args:
        zip_path: Path to the zip file to verify
    
    Returns:
        bool: True if verification passes, False otherwise
    """
    try:
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            # Test the archive
            bad_filelist = zipf.testzip()
            if bad_filelist:
                print(f"Warning: Found corrupted files in zip: {bad_filelist}")
                return False
            
            # List all files in the archive
            file_list = zipf.namelist()
            print(f"\nZip file contains {len(file_list)} files:")
            
            # Count files by extension
            ext_count = {}
            for file in file_list:
                ext = os.path.splitext(file)[1].lower()
                ext_count[ext] = ext_count.get(ext, 0) + 1
            
            print("\nFile types in zip:")
            for ext, count in sorted(ext_count.items()):
                print(f"  {ext or '(no extension)':<10}: {count} files")
            
            return True
    
    except Exception as e:
        print(f"Error verifying zip file: {str(e)}")
        return False

if __name__ == "__main__":
    # Set the source folder path
    source_folder = os.path.dirname(os.path.abspath(__file__))
    
    print("Hemomemo Ultra-People Zip Creator")
    print("=" * 40)
    
    # Create the zip file
    success = create_complete_zip(source_folder)
    
    if success:
        # Verify the created zip
        zip_path = os.path.join(os.path.dirname(source_folder), 
                               [f for f in os.listdir(os.path.dirname(source_folder)) 
                                if f.endswith('.zip') and f.startswith('hemomemo')][-1])
        
        print("\nVerifying zip integrity...")
        verify_zip_integrity(zip_path)
        
        print("\nProcess completed successfully!")
    else:
        print("\nProcess failed!")