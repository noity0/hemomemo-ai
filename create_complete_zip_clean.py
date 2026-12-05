"""
Hemomemo Ultra-People Complete Folder Zipper
1. Delete existing zip files from folder
2. Create complete zip of ENTIRE folder
"""

import os
import zipfile
import shutil
from datetime import datetime
import sys

def delete_existing_zips(folder_path):
    """
    Delete all existing zip files from the folder
    
    Args:
        folder_path: Path to the folder to clean
    """
    print("🗑️  Deleting existing zip files...")
    
    zip_files_found = 0
    zip_files_deleted = 0
    
    # Walk through all directories and files
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.zip'):
                zip_path = os.path.join(root, file)
                try:
                    os.remove(zip_path)
                    print(f"   Deleted: {zip_path}")
                    zip_files_deleted += 1
                except Exception as e:
                    print(f"   Error deleting {zip_path}: {str(e)}")
                zip_files_found += 1
    
    print(f"📊 Found {zip_files_found} zip files")
    print(f"📊 Deleted {zip_files_deleted} zip files")
    return zip_files_deleted > 0

def calculate_folder_size(folder_path):
    """
    Calculate total size of folder
    
    Args:
        folder_path: Path to the folder
    
    Returns:
        dict: Size information
    """
    total_size = 0
    file_count = 0
    dir_count = 0
    
    for root, dirs, files in os.walk(folder_path):
        dir_count += len(dirs)
        for file in files:
            file_path = os.path.join(root, file)
            if os.path.exists(file_path):
                total_size += os.path.getsize(file_path)
                file_count += 1
    
    return {
        "total_size": total_size,
        "file_count": file_count,
        "dir_count": dir_count,
        "size_mb": total_size / 1024 / 1024
    }

def create_complete_zip(folder_path, output_name=None):
    """
    Create complete zip of the folder
    
    Args:
        folder_path: Path to the folder to zip
        output_name: Optional name for the output zip file
    """
    print("📦 Creating complete zip...")
    
    # Calculate folder size
    size_info = calculate_folder_size(folder_path)
    print(f"📊 Folder contains:")
    print(f"   Files: {size_info['file_count']:,}")
    print(f"   Directories: {size_info['dir_count']:,}")
    print(f"   Total size: {size_info['size_mb']:.1f} MB")
    
    # Generate output name
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"hemomemo_ultra_people_complete_{timestamp}.zip"
    
    output_path = os.path.join(os.path.dirname(folder_path), output_name)
    
    print(f"📁 Output path: {output_path}")
    print("⏳ Starting compression... (This may take several minutes)")
    
    try:
        # Create the zip file
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
            files_added = 0
            
            # Walk through all directories and files
            for root, dirs, files in os.walk(folder_path):
                # Skip .git directory if it exists
                if '.git' in dirs:
                    print(f"🚫 Skipping .git directory")
                    dirs.remove('.git')
                
                # Process each file
                for file in files:
                    # Skip existing zip files (just in case)
                    if file.endswith('.zip'):
                        continue
                    
                    # Create full file path
                    file_path = os.path.join(root, file)
                    
                    # Create archive name (relative to source folder)
                    archive_name = os.path.relpath(file_path, folder_path)
                    
                    # Add file to zip
                    zipf.write(file_path, archive_name)
                    files_added += 1
                    
                    # Progress indicator
                    if files_added % 100 == 0:
                        print(f"📝 Added {files_added:,} files...")
        
        # Get final file size
        final_size = os.path.getsize(output_path)
        compression_ratio = (1 - final_size / size_info['total_size']) * 100
        
        print(f"\n✅ Compression completed!")
        print(f"📊 Original size: {size_info['size_mb']:.1f} MB")
        print(f"📊 Compressed size: {final_size/1024/1024:.1f} MB")
        print(f"📊 Compression ratio: {compression_ratio:.1f}%")
        print(f"📊 Files added: {files_added:,}")
        
        return output_path, final_size
        
    except Exception as e:
        print(f"❌ Error creating zip: {str(e)}")
        return None, 0

def verify_zip_file(zip_path):
    """
    Verify the zip file integrity
    
    Args:
        zip_path: Path to the zip file
    
    Returns:
        dict: Verification results
    """
    try:
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            # Test the archive
            bad_files = zipf.testzip()
            if bad_files:
                return {"valid": False, "error": f"Corrupted files: {bad_files}"}
            
            # Count files
            file_list = zipf.namelist()
            file_types = {}
            
            for file in file_list:
                ext = os.path.splitext(file)[1].lower()
                file_types[ext] = file_types.get(ext, 0) + 1
            
            return {
                "valid": True,
                "file_count": len(file_list),
                "file_types": file_types,
                "file_list": file_list
            }
    
    except Exception as e:
        return {"valid": False, "error": str(e)}

def main():
    """Main function"""
    print("Hemomemo Ultra-People Complete Folder Zipper")
    print("=" * 50)
    print("Step 1: Delete existing zip files")
    print("Step 2: Create complete zip of folder")
    print("=" * 50)
    
    # Set source folder
    if len(sys.argv) > 1:
        source_folder = sys.argv[1]
    else:
        source_folder = os.path.dirname(os.path.abspath(__file__))
    
    print(f"📁 Source folder: {source_folder}")
    
    # Step 1: Delete existing zip files
    print("\n" + "=" * 30)
    print("STEP 1: DELETE EXISTING ZIP FILES")
    print("=" * 30)
    
    zips_deleted = delete_existing_zips(source_folder)
    
    if zips_deleted:
        print("✅ Existing zip files deleted successfully")
    else:
        print("ℹ️  No existing zip files found")
    
    # Step 2: Create complete zip
    print("\n" + "=" * 30)
    print("STEP 2: CREATE COMPLETE ZIP")
    print("=" * 30)
    
    # Confirm with user
    response = input("\nCreate complete zip? (y/N): ").strip().lower()
    if response != 'y':
        print("Operation cancelled.")
        return
    
    # Create the zip
    zip_path, zip_size = create_complete_zip(source_folder)
    
    if zip_path:
        print(f"\n✅ Zip created successfully!")
        print(f"📦 Location: {zip_path}")
        
        # Step 3: Verify the zip
        print("\n" + "=" * 30)
        print("STEP 3: VERIFY ZIP")
        print("=" * 30)
        
        verification = verify_zip_file(zip_path)
        
        if verification["valid"]:
            print(f"✅ Zip is valid")
            print(f"📊 Contains {verification['file_count']} files")
            
            # Show file type distribution
            file_types = verification.get("file_types", {})
            print("\n📋 File type distribution:")
            for ext, count in sorted(file_types.items()):
                print(f"   {ext}: {count} files")
            
            # Check for key files
            key_files = [
                "model/generate.py",
                "model/understand.py",
                "app/hemomemo_app.py",
                "core/hub.py",
                "README.md"
            ]
            
            print("\n📁 Key files:")
            all_present = True
            for file in key_files:
                if file in verification["file_list"]:
                    print(f"   ✓ {file}")
                else:
                    print(f"   ✗ {file}")
                    all_present = False
            
            if all_present:
                print("\n🎉 ALL KEY FILES PRESENT!")
            else:
                print("\n⚠️  Some key files missing!")
            
            print(f"\n📦 Final zip size: {zip_size/1024/1024:.1f} MB")
            print("\n🚀 Next steps:")
            print("1. Download the complete zip file")
            print("2. Extract using 7-Zip or built-in Windows extraction")
            print("3. Run 'python app/hemomemo_app.py' to start the application")
            
        else:
            print(f"❌ Zip verification failed: {verification['error']}")
    else:
        print("\n❌ Failed to create zip file")

if __name__ == "__main__":
    main()