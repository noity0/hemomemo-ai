"""
Hemomemo Ultra-People Zip File Verifier
Verifies that a downloaded zip file contains all necessary files
"""

import os
import zipfile
import sys

def verify_hemomemo_zip(zip_path):
    """
    Verify a Hemomemo Ultra-People zip file
    
    Args:
        zip_path: Path to the zip file to verify
    
    Returns:
        dict: Verification results
    """
    print("Hemomemo Ultra-People Zip File Verifier")
    print("=" * 40)
    
    # Check if file exists
    if not os.path.exists(zip_path):
        print(f"Error: File '{zip_path}' does not exist")
        return {"valid": False, "error": "File does not exist"}
    
    # Check file size
    file_size = os.path.getsize(zip_path)
    print(f"File size: {file_size:,} bytes ({file_size/1024/1024:.2f} MB)")
    
    # Check if it's a valid zip file
    try:
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            # Test the archive
            bad_files = zipf.testzip()
            if bad_files:
                print(f"Error: Found corrupted files: {bad_files}")
                return {"valid": False, "error": f"Corrupted files: {bad_files}"}
            
            # Count files
            file_list = zipf.namelist()
            print(f"Total files: {len(file_list)}")
            
            # Check file type distribution
            file_types = {}
            for file in file_list:
                ext = os.path.splitext(file)[1].lower()
                file_types[ext] = file_types.get(ext, 0) + 1
            
            print("\nFile type distribution:")
            for ext, count in sorted(file_types.items()):
                print(f"   {ext}: {count} files")
            
            # Check essential files
            essential_files = [
                "model/generate.py",
                "model/understand.py",
                "app/hemomemo_app.py",
                "core/hub.py",
                "README.md"
            ]
            
            print("\nChecking essential files:")
            missing_files = []
            for file in essential_files:
                if file in zipf.namelist():
                    print(f"   [OK] {file}")
                else:
                    print(f"   [MISSING] {file}")
                    missing_files.append(file)
            
            # Check key directories
            key_dirs = [
                "model/",
                "app/",
                "core/",
                "data/",
                "scripts/"
            ]
            
            print("\nChecking key directories:")
            missing_dirs = []
            for dir in key_dirs:
                if any(file.startswith(dir) for file in file_list):
                    print(f"   [OK] {dir}")
                else:
                    print(f"   [MISSING] {dir}")
                    missing_dirs.append(dir)
            
            # Overall assessment
            if missing_files or missing_dirs:
                print("\n[ERROR] Zip file is incomplete!")
                if missing_files:
                    print(f"Missing files: {missing_files}")
                if missing_dirs:
                    print(f"Missing directories: {missing_dirs}")
                return {"valid": False, "error": "Incomplete zip file"}
            else:
                print("\n[SUCCESS] Zip file is complete and valid!")
                return {
                    "valid": True,
                    "file_count": len(file_list),
                    "file_size": file_size,
                    "file_types": file_types
                }
    
    except zipfile.BadZipFile:
        print("Error: Not a valid zip file")
        return {"valid": False, "error": "Not a valid zip file"}
    except Exception as e:
        print(f"Error: {str(e)}")
        return {"valid": False, "error": str(e)}

def main():
    """Main function"""
    # Get zip file path
    if len(sys.argv) > 1:
        zip_path = sys.argv[1]
    else:
        zip_path = input("Enter path to Hemomemo zip file: ").strip()
    
    # Verify the zip file
    result = verify_hemomemo_zip(zip_path)
    
    if result["valid"]:
        print("\nZip file is ready for use!")
        print("\nNext steps:")
        print("1. Extract the zip file using 7-Zip or built-in Windows extraction")
        print("2. Navigate to the extracted folder")
        print("3. Run 'python app/hemomemo_app.py' to start the application")
    else:
        print("\nZip file has issues:")
        print(f"Error: {result['error']}")
        print("\nTroubleshooting:")
        print("1. Download the file again")
        print("2. Check if the file is corrupted")
        print("3. Try downloading from a different source")

if __name__ == "__main__":
    main()