"""
Complete Hemomemo Ultra-People Full Folder Zipper
Creates a complete zip of the ENTIRE 3GB folder with proper compression
"""

import os
import zipfile
import shutil
from datetime import datetime
import sys

def create_full_folder_zip(source_folder, output_name=None):
    """
    Create a complete zip of the ENTIRE source folder (3GB) excluding existing zip files
    
    Args:
        source_folder: Path to the folder to be zipped (3GB)
        output_name: Optional name for the output zip file
    """
    print("Hemomemo Ultra-People FULL FOLDER Zipper")
    print("=" * 60)
    print("Creating complete zip of ENTIRE folder...")
    
    # Validate source folder
    if not os.path.exists(source_folder):
        print(f"❌ Error: Source folder '{source_folder}' does not exist")
        return False
    
    # Calculate total folder size
    total_size = 0
    file_count = 0
    for root, dirs, files in os.walk(source_folder):
        for file in files:
            file_path = os.path.join(root, file)
            if os.path.exists(file_path):
                total_size += os.path.getsize(file_path)
                file_count += 1
    
    print(f"📁 Source folder: {source_folder}")
    print(f"📊 Total files: {file_count:,}")
    print(f"💾 Total size: {total_size:,} bytes ({total_size/1024/1024:.1f} MB)")
    
    # Generate output name
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"hemomemo_ultra_people_full_{timestamp}.zip"
    
    output_path = os.path.join(os.path.dirname(source_folder), output_name)
    
    print(f"📦 Output zip: {output_path}")
    print("⏳ Starting compression... (This may take several minutes)")
    
    try:
        # Create the zip file with maximum compression
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
            # Count files added
            files_added = 0
            files_skipped = 0
            total_compressed = 0
            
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
                    total_compressed += os.path.getsize(file_path)
                    
                    # Progress indicator
                    if files_added % 100 == 0:
                        compressed_size = os.path.getsize(output_path)
                        ratio = (1 - compressed_size / total_compressed) * 100
                        print(f"📝 Added {files_added:,} files | Compression: {ratio:.1f}%")
        
        # Get final file size information
        final_size = os.path.getsize(output_path)
        compression_ratio = (1 - final_size / total_size) * 100
        
        print(f"\n✅ Compression completed!")
        print(f"📊 Original size: {total_size:,} bytes ({total_size/1024/1024:.1f} MB)")
        print(f"📊 Compressed size: {final_size:,} bytes ({final_size/1024/1024:.1f} MB)")
        print(f"📊 Compression ratio: {compression_ratio:.1f}%")
        print(f"📊 Files added: {files_added:,}")
        print(f"📊 Files skipped: {files_skipped:,}")
        
        # Verify the zip file
        print("\n🔍 Verifying zip integrity...")
        verify_result = verify_full_zip_file(output_path)
        
        if verify_result["valid"]:
            print(f"✅ Zip file is valid")
            print(f"📁 Contains {verify_result['file_count']} files")
            
            # Show file type distribution
            file_types = verify_result.get("file_types", {})
            print("\n📋 File type distribution:")
            for ext, count in sorted(file_types.items()):
                print(f"   {ext}: {count} files")
            
            # Check for key directories
            key_dirs = ["model/", "app/", "core/", "data/", "scripts/", "enhancements/"]
            print("\n📁 Key directories:")
            for dir in key_dirs:
                if any(file.startswith(dir) for file in verify_result["file_list"]):
                    dir_count = sum(1 for file in verify_result["file_list"] if file.startswith(dir))
                    print(f"   ✓ {dir} ({dir_count} files)")
                else:
                    print(f"   ✗ {dir} (missing)")
            
            print(f"\n🎉 FULL FOLDER zip created successfully!")
            print(f"📦 Location: {output_path}")
            print(f"📦 Size: {final_size/1024/1024:.1f} MB")
            
            return True
        else:
            print(f"❌ Zip verification failed: {verify_result['error']}")
            return False
    
    except Exception as e:
        print(f"❌ Error creating zip file: {str(e)}")
        return False

def verify_full_zip_file(zip_path):
    """
    Verify the integrity of a full zip file
    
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
                "file_types": file_types,
                "file_list": file_list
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

def create_full_zip_with_progress(source_folder):
    """
    Create a zip file with detailed progress tracking
    """
    print("🔄 Creating full zip with progress tracking...")
    
    # Create the zip
    success = create_full_folder_zip(source_folder)
    
    if success:
        # Additional verification steps
        zip_path = os.path.join(os.path.dirname(source_folder), 
                               [f for f in os.listdir(os.path.dirname(source_folder)) 
                                if f.startswith('hemomemo_ultra_people_full') and f.endswith('.zip')][-1])
        
        print(f"\n📋 Final verification report:")
        print("=" * 50)
        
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
                print(f"❌ Missing essential files: {missing_files}")
            else:
                print(f"✅ All essential files are included")
        
        # Calculate estimated extraction time
        zip_size = os.path.getsize(zip_path)
        estimated_time = zip_size / 1024 / 1024 * 0.5  # Rough estimate: 0.5 min per MB
        
        print(f"\n📊 Extraction estimates:")
        print(f"   Zip size: {zip_size/1024/1024:.1f} MB")
        print(f"   Estimated extraction time: {estimated_time:.1f} minutes")
        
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
    
    print(f"📂 Source folder: {source_folder}")
    print(f"📂 Full path: {os.path.abspath(source_folder)}")
    
    # Confirm with user
    response = input("\nCreate FULL FOLDER zip? (y/N): ").strip().lower()
    if response != 'y':
        print("Operation cancelled.")
        return
    
    # Create the zip
    success = create_full_zip_with_progress(source_folder)
    
    if success:
        print("\n🎉 Full folder zip created successfully!")
        print("\n📦 Next steps:")
        print("1. Download the complete zip file")
        print("2. Extract using 7-Zip or built-in Windows extraction")
        print("3. Run 'python app/hemomemo_app.py' to start the application")
    else:
        print("\n❌ Process failed!")
        print("\n🔧 Troubleshooting:")
        print("1. Check if the source folder exists")
        print("2. Ensure you have write permissions")
        print("3. Check available disk space (at least 2GB free)")
        print("4. Close other applications to free up resources")

if __name__ == "__main__":
    main()