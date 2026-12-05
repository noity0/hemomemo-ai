"""
Complete Hemomemo Ultra-People Folder Zipper
Creates a complete zip of the entire folder excluding existing zip files
"""

import os
import zipfile
import shutil
from datetime import datetime
import sys

def create_complete_folder_zip(source_folder, output_name=None):
    """
    Create a complete zip of the source folder excluding existing zip files
    
    Args:
        source_folder: Path to the folder to be zipped
        output_name: Optional name for the output zip file
    """
    print("Hemomemo Ultra-People Complete Folder Zipper")
    print("=" * 50)
    
    # Validate source folder
    if not os.path.exists(source_folder):
        print(f"❌ Error: Source folder '{source_folder}' does not exist")
        return False
    
    # Generate output name if not provided
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"hemomemo_ultra_people_complete_{timestamp}.zip"
    
    output_path = os.path.join(os.path.dirname(source_folder), output_name)
    
    print(f"📁 Source folder: {source_folder}")
    print(f"📦 Output zip: {output_path}")
    
    try:
        # Create the zip file
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Count files added
            files_added = 0
            files_skipped = 0
            
            # Walk through all directories and files
            for root, dirs, files in os.walk(source_folder):
                # Skip .git directory if it exists
                if '.git' in dirs:
                    print(f"🚫 Skipping .git directory")
                    dirs.remove('.git')
                
                # Process each file
                for file in files:
                    # Skip existing zip files
                    if file.endswith('.zip'):
                        print(f"🚫 Skipping existing zip file: {file}")
                        files_skipped += 1
                        continue
                    
                    # Create full file path
                    file_path = os.path.join(root, file)
                    
                    # Create archive name (relative to source folder)
                    archive_name = os.path.relpath(file_path, source_folder)
                    
                    # Add file to zip
                    zipf.write(file_path, archive_name)
                    files_added += 1
                    
                    # Progress indicator
                    if files_added % 50 == 0:
                        print(f"📝 Added {files_added} files...")
            
            print(f"✅ Added {files_added} files to zip")
            print(f"🚫 Skipped {files_skipped} zip files")
        
        # Get file size information
        file_size = os.path.getsize(output_path)
        print(f"📊 Zip file size: {file_size:,} bytes ({file_size/1024/1024:.2f} MB)")
        
        # Verify the zip file
        print("\n🔍 Verifying zip integrity...")
        verify_result = verify_zip_file(output_path)
        
        if verify_result["valid"]:
            print(f"✅ Zip file is valid")
            print(f"📁 Contains {verify_result['file_count']} files")
            
            # Show file type distribution
            file_types = verify_result.get("file_types", {})
            print("\n📋 File type distribution:")
            for ext, count in sorted(file_types.items()):
                print(f"   {ext}: {count} files")
            
            print(f"\n🎉 Complete zip created successfully!")
            print(f"📦 Location: {output_path}")
            
            return True
        else:
            print(f"❌ Zip verification failed: {verify_result['error']}")
            return False
    
    except Exception as e:
        print(f"❌ Error creating zip file: {str(e)}")
        return False

def verify_zip_file(zip_path):
    """
    Verify the integrity of a zip file
    
    Args:
        zip_path: Path to the zip file to verify
    
    Returns:
        dict: Verification results
    """
    try:
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            # Test the archive
            bad_filelist = zipf.testzip()
            if bad_filelist:
                return {
                    "valid": False,
                    "error": f"Found corrupted files: {bad_filelist}"
                }
            
            # Count files and analyze file types
            file_list = zipf.namelist()
            file_types = {}
            
            for file in file_list:
                # Get file extension
                ext = os.path.splitext(file)[1].lower()
                file_types[ext] = file_types.get(ext, 0) + 1
            
            return {
                "valid": True,
                "file_count": len(file_list),
                "file_types": file_types
            }
    
    except zipfile.BadZipFile:
        return {
            "valid": False,
            "error": "Not a valid zip file"
        }
    except Exception as e:
        return {
            "valid": False,
            "error": f"Verification error: {str(e)}"
        }

def create_zip_with_verification(source_folder):
    """
    Create a zip file with multiple verification steps
    """
    print("🔄 Creating zip with enhanced verification...")
    
    # Create the zip
    success = create_complete_folder_zip(source_folder)
    
    if success:
        # Additional verification steps
        zip_path = os.path.join(os.path.dirname(source_folder), 
                               [f for f in os.listdir(os.path.dirname(source_folder)) 
                                if f.startswith('hemomemo_ultra_people_complete') and f.endswith('.zip')][-1])
        
        # Check if essential files are included
        essential_files = [
            "model/generate.py",
            "model/understand.py",
            "app/hemomemo_app.py",
            "core/hub.py",
            "README.md"
        ]
        
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            missing_files = []
            for file in essential_files:
                if file not in zipf.namelist():
                    missing_files.append(file)
            
            if missing_files:
                print(f"⚠️  Missing essential files: {missing_files}")
            else:
                print("✅ All essential files are included")
        
        return True
    else:
        return False

def main():
    """Main function"""
    # Set source folder
    if len(sys.argv) > 1:
        source_folder = sys.argv[1]
    else:
        source_folder = os.path.dirname(os.path.abspath(__file__))
    
    print("Source folder: " + source_folder)
    
    # Create the zip
    success = create_zip_with_verification(source_folder)
    
    if success:
        print("\nProcess completed successfully!")
        print("\nNext steps:")
        print("1. Download the complete zip file")
        print("2. Extract using 7-Zip or built-in Windows extraction")
        print("3. Run 'python app/hemomemo_app.py' to start the application")
    else:
        print("\nProcess failed!")
        print("\nTroubleshooting:")
        print("1. Check if the source folder exists")
        print("2. Ensure you have write permissions")
        print("3. Check available disk space")

if __name__ == "__main__":
    main()