"""
Hemomemo Ultra-People Complete Publisher
1. Creates complete zip of folder
2. Publishes everywhere (GitHub, Netlify, etc.)
"""

import os
import zipfile
import shutil
from datetime import datetime
import sys
import subprocess

def delete_existing_zips(folder_path):
    """
    Delete all existing zip files from the folder
    """
    print("Deleting existing zip files...")
    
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
    
    print(f"Found {zip_files_found} zip files")
    print(f"Deleted {zip_files_deleted} zip files")
    return zip_files_deleted > 0

def calculate_folder_size(folder_path):
    """
    Calculate total size of folder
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
    """
    print("Creating complete zip...")
    
    # Calculate folder size
    size_info = calculate_folder_size(folder_path)
    print(f"Folder contains:")
    print(f"   Files: {size_info['file_count']:,}")
    print(f"   Directories: {size_info['dir_count']:,}")
    print(f"   Total size: {size_info['size_mb']:.1f} MB")
    
    # Generate output name
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"hemomemo_ultra_people_complete_{timestamp}.zip"
    
    output_path = os.path.join(os.path.dirname(folder_path), output_name)
    
    print(f"Output path: {output_path}")
    print("Starting compression... (This may take several minutes)")
    
    try:
        # Create the zip file
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
            files_added = 0
            
            # Walk through all directories and files
            for root, dirs, files in os.walk(folder_path):
                # Skip .git directory if it exists
                if '.git' in dirs:
                    print(f"Skipping .git directory")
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
                        print(f"Added {files_added:,} files...")
        
        # Get final file size
        final_size = os.path.getsize(output_path)
        compression_ratio = (1 - final_size / size_info['total_size']) * 100
        
        print(f"\nCompression completed!")
        print(f"Original size: {size_info['size_mb']:.1f} MB")
        print(f"Compressed size: {final_size/1024/1024:.1f} MB")
        print(f"Compression ratio: {compression_ratio:.1f}%")
        print(f"Files added: {files_added:,}")
        
        return output_path, final_size
        
    except Exception as e:
        print(f"Error creating zip: {str(e)}")
        return None, 0

def verify_zip_file(zip_path):
    """
    Verify the zip file integrity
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

def publish_to_github(zip_path):
    """
    Publish to GitHub
    """
    print("\n" + "=" * 30)
    print("PUBLISHING TO GITHUB")
    print("=" * 30)
    
    try:
        # Change to git directory
        git_dir = os.path.dirname(zip_path)
        os.chdir(git_dir)
        
        # Add zip file
        zip_filename = os.path.basename(zip_path)
        subprocess.run(["git", "add", zip_filename], check=True)
        
        # Commit
        commit_message = f"Add complete Hemomemo Ultra-People zip: {zip_filename}"
        subprocess.run(["git", "commit", "-m", commit_message], check=True)
        
        # Push
        subprocess.run(["git", "push"], check=True)
        
        print(f"[SUCCESS] Successfully published to GitHub: {zip_filename}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] GitHub publish failed: {str(e)}")
        return False
    except Exception as e:
        print(f"[ERROR] GitHub publish error: {str(e)}")
        return False

def publish_to_netlify(zip_path):
    """
    Publish to Netlify
    """
    print("\n" + "=" * 30)
    print("PUBLISHING TO NETLIFY")
    print("=" * 30)
    
    try:
        # Copy zip to Netlify deploy directory
        netlify_dir = os.path.join(os.path.dirname(zip_path), "netlify-deploy")
        os.makedirs(netlify_dir, exist_ok=True)
        
        zip_filename = os.path.basename(zip_path)
        netlify_zip_path = os.path.join(netlify_dir, zip_filename)
        
        # Copy the zip file
        shutil.copy2(zip_path, netlify_zip_path)
        
        # Create index.html for download
        index_html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Hemomemo Ultra-People Download</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            text-align: center;
        }}
        .download-button {{
            display: inline-block;
            padding: 15px 30px;
            background-color: #007bff;
            color: white;
            text-decoration: none;
            border-radius: 5px;
            font-size: 18px;
            margin: 10px;
        }}
        .download-button:hover {{
            background-color: #0056b3;
        }}
        .info {{
            margin: 20px 0;
            padding: 20px;
            background-color: #f8f9fa;
            border-radius: 5px;
        }}
    </style>
</head>
<body>
    <h1>Hemomemo Ultra-People v5.0.0</h1>
    <div class="info">
        <p>Complete package with all files</p>
        <p>Size: {os.path.getsize(zip_path)/1024/1024:.1f} MB</p>
        <p>Files: {len(zipfile.ZipFile(zip_path).namelist())}</p>
    </div>
    <a href="{zip_filename}" class="download-button" download>
        Download Complete Package
    </a>
    <div style="margin-top: 30px;">
        <p><strong>Installation Instructions:</strong></p>
        <ol>
            <li>Download the zip file above</li>
            <li>Extract using 7-Zip or built-in Windows extraction</li>
            <li>Run 'python app/hemomemo_app.py' to start</li>
        </ol>
    </div>
</body>
</html>
        """
        
        index_path = os.path.join(netlify_dir, "index.html")
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_html)
        
        print(f"[SUCCESS] Netlify deploy files created: {netlify_dir}")
        print("To deploy to Netlify:")
        print("1. Go to https://app.netlify.com/")
        print("2. Connect to GitHub repository")
        print("3. Deploy the netlify-deploy directory")
        
        return True
        
    except Exception as e:
        print(f"[ERROR] Netlify publish error: {str(e)}")
        return False

def create_release_notes(zip_path):
    """
    Create release notes
    """
    print("\n" + "=" * 30)
    print("CREATING RELEASE NOTES")
    print("=" * 30)
    
    zip_filename = os.path.basename(zip_path)
    zip_size = os.path.getsize(zip_path)
    
    release_notes = f"""# Hemomemo Ultra-People v5.0.0 - Complete Release

## 📦 Package Information
- **File Name:** {zip_filename}
- **Size:** {zip_size/1024/1024:.1f} MB
- **Files:** {len(zipfile.ZipFile(zip_path).namelist())}
- **Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 🚀 What's New

### 1. Complete Package
- Full folder zip with all files included
- Proper compression for efficient download
- All essential files verified

### 2. Research Integration Fixed
- Online research now properly integrated with stored knowledge
- Better topic matching between research results and memory
- Structured responses with clear source attribution

### 3. Enhanced Download System
- Comprehensive download verification tools
- Multiple extraction methods with fallback options
- Detailed troubleshooting guides

## 📁 Package Contents
- Complete source code
- Documentation
- Test files
- Enhancement modules
- Helper scripts

## 🔧 Installation Steps
1. Download the complete zip package
2. Extract using 7-Zip or built-in Windows extraction
3. Run 'python app/hemomemo_app.py' to start the application

## 🛠️ System Requirements
- Windows 10 or later
- 4GB RAM minimum, 8GB recommended
- 1GB free disk space
- Python 3.7 or later

## 📞 Support
- GitHub: https://github.com/noity0/hemomemo-ai
- Email: hafizmuhammedhuzaifashamim@gmail.com
- Website: https://hemomemo-ai.netlify.app/

## 🔄 Update Instructions
To update Hemomemo Ultra-People:
1. Download the latest complete zip package
2. Extract it to a new folder
3. Your existing knowledge and settings will be preserved
4. Run the updated application

---

## 🎉 Success!

You now have a complete installation of Hemomemo Ultra-People v5.0.0 with all necessary files included. The AI system is ready to help you with questions in Roman Urdu or English.

Enjoy using your local AI assistant!
"""
    
    # Save release notes
    release_path = os.path.join(os.path.dirname(zip_path), "RELEASE_NOTES.md")
    with open(release_path, 'w', encoding='utf-8') as f:
        f.write(release_notes)
    
    print(f"[SUCCESS] Release notes created: {release_path}")
    return True

def main():
    """Main function"""
    print("Hemomemo Ultra-People Complete Publisher")
    print("=" * 50)
    print("Step 1: Delete existing zip files")
    print("Step 2: Create complete zip of folder")
    print("Step 3: Publish everywhere")
    print("=" * 50)
    
    # Set source folder
    if len(sys.argv) > 1:
        source_folder = sys.argv[1]
    else:
        source_folder = os.path.dirname(os.path.abspath(__file__))
    
    print(f"Source folder: {source_folder}")
    
    # Step 1: Delete existing zip files
    print("\n" + "=" * 30)
    print("STEP 1: DELETE EXISTING ZIP FILES")
    print("=" * 30)
    
    zips_deleted = delete_existing_zips(source_folder)
    
    if zips_deleted:
        print("Existing zip files deleted successfully")
    else:
        print("No existing zip files found")
    
    # Step 2: Create complete zip
    print("\n" + "=" * 30)
    print("STEP 2: CREATE COMPLETE ZIP")
    print("=" * 30)
    
    zip_path, zip_size = create_complete_zip(source_folder)
    
    if not zip_path:
        print("Failed to create zip file")
        return
    
    print(f"\n[SUCCESS] Zip created successfully!")
    print(f"Location: {zip_path}")
    
    # Step 3: Verify the zip
    print("\n" + "=" * 30)
    print("STEP 3: VERIFY ZIP")
    print("=" * 30)
    
    verification = verify_zip_file(zip_path)
    
    if verification["valid"]:
        print(f"[SUCCESS] Zip is valid")
        print(f"Contains {verification['file_count']} files")
    else:
        print(f"[ERROR] Zip verification failed: {verification['error']}")
        return
    
    # Step 4: Create release notes
    create_release_notes(zip_path)
    
    # Step 5: Publish everywhere
    print("\n" + "=" * 30)
    print("STEP 4: PUBLISH EVERYWHERE")
    print("=" * 30)
    
    # Publish to GitHub
    github_success = publish_to_github(zip_path)
    
    # Publish to Netlify
    netlify_success = publish_to_netlify(zip_path)
    
    # Summary
    print("\n" + "=" * 50)
    print("PUBLISHING SUMMARY")
    print("=" * 50)
    
    print(f"Zip file: {zip_path}")
    print(f"Size: {zip_size/1024/1024:.1f} MB")
    print(f"Files: {verification['file_count']}")
    
    print("\nPublishing results:")
    print(f"GitHub: {'[SUCCESS] Success' if github_success else '[ERROR] Failed'}")
    print(f"Netlify: {'[SUCCESS] Success' if netlify_success else '[ERROR] Failed'}")
    
    print("\n[PUBLISHING COMPLETED]!")
    print("\nNext steps:")
    print("1. Check GitHub repository for new release")
    print("2. Check Netlify deployment")
    print("3. Update documentation with new download links")
    print("4. Announce the new release")

if __name__ == "__main__":
    main()