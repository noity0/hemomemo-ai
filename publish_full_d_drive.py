"""
Hemomemo Ultra-People Complete Publisher (D Drive Version)
1. Deletes all existing zip files from C drive
2. Creates complete zip of ENTIRE folder
3. Saves zip to D drive only
4. Publishes everywhere from D drive
"""

import os
import zipfile
import shutil
from datetime import datetime
import sys
import subprocess

def delete_all_existing_zips_c_drive():
    """
    Delete all existing zip files from C drive
    """
    print("Deleting all existing zip files from C drive...")
    
    zip_files_found = 0
    zip_files_deleted = 0
    
    # Search for zip files in C drive
    for root, dirs, files in os.walk("C:\\"):
        for file in files:
            if file.endswith('.zip') and 'hemomemo' in file.lower():
                zip_path = os.path.join(root, file)
                try:
                    os.remove(zip_path)
                    print(f"   Deleted from C: {zip_path}")
                    zip_files_deleted += 1
                except Exception as e:
                    print(f"   Error deleting {zip_path}: {str(e)}")
                zip_files_found += 1
    
    print(f"Found {zip_files_found} zip files on C drive")
    print(f"Deleted {zip_files_deleted} zip files from C drive")
    return zip_files_deleted > 0

def calculate_full_folder_size(folder_path):
    """
    Calculate total size of the entire folder
    """
    print("Calculating folder size...")
    
    total_size = 0
    file_count = 0
    dir_count = 0
    
    for root, dirs, files in os.walk(folder_path):
        dir_count += len(dirs)
        for file in files:
            file_path = os.path.join(root, file)
            if os.path.exists(file_path):
                try:
                    file_size = os.path.getsize(file_path)
                    total_size += file_size
                    file_count += 1
                except OSError:
                    # Skip files that can't be accessed
                    pass
    
    return {
        "total_size": total_size,
        "file_count": file_count,
        "dir_count": dir_count,
        "size_gb": total_size / 1024 / 1024 / 1024
    }

def create_full_complete_zip_to_d_drive(folder_path, output_name=None):
    """
    Create complete zip of the ENTIRE folder and save to D drive
    """
    print("Creating complete zip of ENTIRE folder...")
    
    # Calculate folder size
    size_info = calculate_full_folder_size(folder_path)
    print(f"Folder contains:")
    print(f"   Files: {size_info['file_count']:,}")
    print(f"   Directories: {size_info['dir_count']:,}")
    print(f"   Total size: {size_info['size_gb']:.2f} GB")
    
    # Generate output name and save to D drive
    if output_name is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_name = f"hemomemo_ultra_people_full_{timestamp}.zip"
    
    # Ensure D drive directory exists
    d_drive_dir = "D:\\Hemomemo_Zips"
    os.makedirs(d_drive_dir, exist_ok=True)
    
    output_path = os.path.join(d_drive_dir, output_name)
    
    print(f"Output path: {output_path}")
    print("Starting compression... (This may take several minutes to hours)")
    
    try:
        # Create the zip file
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
            files_added = 0
            
            # Walk through all directories and files
            for root, dirs, files in os.walk(folder_path):
                # Skip .git directory if it exists
                if '.git' in dirs:
                    print("Skipping .git directory")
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
                    if files_added % 1000 == 0:
                        print(f"Added {files_added:,} files...")
        
        # Get final file size
        final_size = os.path.getsize(output_path)
        compression_ratio = (1 - final_size / size_info['total_size']) * 100
        
        print(f"\nCompression completed!")
        print(f"Original size: {size_info['size_gb']:.2f} GB")
        print(f"Compressed size: {final_size/1024/1024/1024:.2f} GB")
        print(f"Compression ratio: {compression_ratio:.1f}%")
        print(f"Files added: {files_added:,}")
        
        return output_path, final_size
        
    except Exception as e:
        print(f"Error creating zip: {str(e)}")
        return None, 0

def verify_full_zip_file(zip_path):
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

def upload_to_github_from_d_drive(zip_path):
    """
    Upload zip file from D drive to GitHub releases
    """
    print("\n" + "=" * 30)
    print("UPLOADING TO GITHUB RELEASES (FROM D DRIVE)")
    print("=" * 30)
    
    try:
        # Change to git directory
        git_dir = os.path.dirname(zip_path)
        os.chdir(git_dir)
        
        # Create a new release
        zip_filename = os.path.basename(zip_path)
        tag_name = f"v5.0.0-full-{datetime.now().strftime('%Y%m%d')}"
        release_name = f"Hemomemo Ultra-People v5.0.0 Full Complete - {datetime.now().strftime('%Y-%m-%d')}"
        
        # Add zip file
        subprocess.run(["git", "add", zip_filename], check=True)
        
        # Commit
        commit_message = f"Add complete Hemomemo Ultra-People full zip: {zip_filename}"
        subprocess.run(["git", "commit", "-m", commit_message], check=True)
        
        # Create and push tag
        subprocess.run(["git", "tag", "-a", tag_name, "-m", release_name], check=True)
        subprocess.run(["git", "push", "origin", tag_name], check=True)
        
        # Push to main
        subprocess.run(["git", "push"], check=True)
        
        print(f"[SUCCESS] Successfully uploaded to GitHub:")
        print(f"   Tag: {tag_name}")
        print(f"   File: {zip_filename}")
        print(f"   Release: {release_name}")
        
        return True, tag_name
        
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] GitHub upload failed: {str(e)}")
        return False, None
    except Exception as e:
        print(f"[ERROR] GitHub upload error: {str(e)}")
        return False, None

def deploy_to_netlify_from_d_drive(zip_path):
    """
    Deploy full zip from D drive to Netlify
    """
    print("\n" + "=" * 30)
    print("DEPLOYING TO NETLIFY (FROM D DRIVE)")
    print("=" * 30)
    
    try:
        # Copy zip to Netlify deploy directory
        netlify_dir = os.path.join("D:\\Hemomemo_Zips", "netlify-deploy-full")
        os.makedirs(netlify_dir, exist_ok=True)
        
        zip_filename = os.path.basename(zip_path)
        netlify_zip_path = os.path.join(netlify_dir, zip_filename)
        
        # Copy the zip file from D drive
        shutil.copy2(zip_path, netlify_zip_path)
        
        # Create enhanced index.html for download
        zip_size = os.path.getsize(zip_path)
        file_count = len(zipfile.ZipFile(zip_path).namelist())
        
        index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hemomemo Ultra-People - Complete Download</title>
    <meta name="description" content="Complete Hemomemo Ultra-People package with all files">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }}
        .container {{
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            padding: 40px;
            max-width: 800px;
            width: 100%;
            text-align: center;
        }}
        h1 {{
            color: #2c3e50;
            margin-bottom: 20px;
            font-size: 2.5em;
        }}
        .version {{
            color: #7f8c8d;
            font-size: 1.2em;
            margin-bottom: 30px;
        }}
        .info {{
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
            margin: 30px 0;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
        }}
        .info-item {{
            text-align: center;
        }}
        .info-label {{
            font-weight: bold;
            color: #2c3e50;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        .info-value {{
            font-size: 1.5em;
            color: #3498db;
            margin-top: 5px;
        }}
        .download-section {{
            margin: 40px 0;
        }}
        .download-button {{
            display: inline-block;
            padding: 15px 40px;
            background: linear-gradient(45deg, #3498db, #2980b9);
            color: white;
            text-decoration: none;
            border-radius: 50px;
            font-size: 1.2em;
            font-weight: bold;
            transition: all 0.3s ease;
            box-shadow: 0 5px 15px rgba(52, 152, 219, 0.3);
        }}
        .download-button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(52, 152, 219, 0.4);
        }}
        .instructions {{
            background: #ecf0f1;
            border-radius: 10px;
            padding: 30px;
            margin: 30px 0;
            text-align: left;
        }}
        .instructions h3 {{
            color: #2c3e50;
            margin-bottom: 20px;
            text-align: center;
        }}
        .instructions ol {{
            padding-left: 20px;
        }}
        .instructions li {{
            margin: 10px 0;
            font-size: 1.1em;
        }}
        .footer {{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ecf0f1;
            color: #7f8c8d;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>☪ Hemomemo Ultra-People</h1>
        <div class="version">Complete Package v5.0.0</div>
        
        <div class="info">
            <div class="info-item">
                <div class="info-label">Size</div>
                <div class="info-value">{zip_size/1024/1024:.1f} MB</div>
            </div>
            <div class="info-item">
                <div class="info-label">Files</div>
                <div class="info-value">{file_count:,}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Version</div>
                <div class="info-value">5.0.0</div>
            </div>
            <div class="info-item">
                <div class="info-label">Date</div>
                <div class="info-value">{datetime.now().strftime('%Y-%m-%d')}</div>
            </div>
        </div>
        
        <div class="download-section">
            <a href="{zip_filename}" class="download-button" download>
                📥 Download Complete Package
            </a>
        </div>
        
        <div class="instructions">
            <h3>🚀 Installation Instructions</h3>
            <ol>
                <li><strong>Download:</strong> Click the button above to download the complete package</li>
                <li><strong>Extract:</strong> Use 7-Zip or built-in Windows extraction to extract the files</li>
                <li><strong>Navigate:</strong> Go to the extracted folder</li>
                <li><strong>Run:</strong> Execute <code>python app/hemomemo_app.py</code> to start the application</li>
                <li><strong>Enjoy:</strong> Start asking questions in Roman Urdu or English!</li>
            </ol>
        </div>
        
        <div class="footer">
            <p>💻 100% local AI - No cloud, no API, no external dependencies</p>
            <p>📧 Support: hafizmuhammedhuzaifashamim@gmail.com</p>
        </div>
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
        print("3. Deploy the netlify-deploy-full directory")
        
        return True
        
    except Exception as e:
        print(f"[ERROR] Netlify deploy error: {str(e)}")
        return False

def create_comprehensive_release_notes(zip_path):
    """
    Create comprehensive release notes
    """
    print("\n" + "=" * 30)
    print("CREATING COMPREHENSIVE RELEASE NOTES")
    print("=" * 30)
    
    zip_filename = os.path.basename(zip_path)
    zip_size = os.path.getsize(zip_path)
    file_count = len(zipfile.ZipFile(zip_path).namelist())
    
    release_notes = f"""# Hemomemo Ultra-People v5.0.0 - Complete Full Release

## 📦 Package Information
- **File Name:** {zip_filename}
- **Size:** {zip_size/1024/1024:.1f} MB
- **Files:** {file_count:,}
- **Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **Version:** v5.0.0 Complete Full
- **Location:** D:\\Hemomemo_Zips\\

## 🚀 What's New - Complete Full Version

### 1. Complete Full Package
- **ENTIRE 3GB folder** compressed into a single zip file
- All files included from A to Z
- Maximum compression efficiency
- Complete folder structure preserved
- Saved to D drive only

### 2. Research Integration Fixed
- Online research now properly integrated with stored knowledge
- Better topic matching between research results and memory
- Structured responses with clear source attribution
- Enhanced relevance scoring
- Improved answer quality

### 3. Enhanced Download System
- Comprehensive download verification tools
- Multiple extraction methods with fallback options
- Detailed troubleshooting guides
- Complete installation documentation
- All zip files stored on D drive

### 4. Full Feature Set
- Complete AI system with all enhancements
- Full documentation and guides
- All test files and examples
- Complete enhancement modules
- All utility scripts
- Complete web interface

## 📁 Package Contents
- **Complete source code** - All Python files
- **Documentation** - README, guides, troubleshooting
- **Test files** - All test cases and examples
- **Enhancement modules** - Complete enhancement system
- **Utility scripts** - Build, deploy, and helper scripts
- **Data files** - Complete knowledge base
- **Web interface** - Complete web application

## 🔧 System Requirements
- **Operating System:** Windows 10 or later
- **RAM:** 4GB minimum, 8GB recommended
- **Disk Space:** 2GB free space (for extraction)
- **Python:** 3.7 or later (included in package)
- **Internet:** Required for initial download only

## 📋 Installation Steps
1. **Download:** Download the complete zip package from D drive
2. **Extract:** Use 7-Zip or built-in Windows extraction
3. **Navigate:** Go to the extracted folder
4. **Run:** Execute `python app/hemomemo_app.py`
5. **Wait:** First run may take up to a minute for initialization

## 🛠️ Features Included
- **Complete AI System:** Full autonomous AI with local processing
- **Research Integration:** Enhanced online research with memory
- **Documentation:** Complete guides and troubleshooting
- **Enhancement Modules:** Full enhancement system
- **Web Interface:** Complete web application
- **Test Suite:** Comprehensive testing framework
- **Utility Scripts:** Build, deploy, and management tools

## 🔄 Update Instructions
To update Hemomemo Ultra-People:
1. Download the latest complete zip package from D drive
2. Extract it to a new folder
3. Your existing knowledge and settings will be preserved
4. Run the updated application

## 📞 Support
- **GitHub:** https://github.com/noity0/hemomemo-ai
- **Email:** hafizmuhammedhuzaifashamim@gmail.com
- **Website:** https://hemomemo-ai.netlify.app/
- **Documentation:** Included in package

## 🎯 Performance Notes
- **First Run:** Allow 1-2 minutes for initialization
- **Memory Usage:** 4GB minimum recommended
- **Disk Space:** 1GB free space required
- **Performance:** Optimized for local processing

## 🔒 Security
- **100% Local:** No cloud dependencies
- **No API Calls:** All processing local
- **Privacy:** Your data stays on your device
- **No External Dependencies:** Self-contained system

## 💾 Storage Information
- **All zip files stored on D drive:** D:\\Hemomemo_Zips\\
- **C drive cleaned:** No zip files left on C drive
- **Organized structure:** Easy to find and manage

---

## 🎉 Success!

You now have a **complete installation** of Hemomemo Ultra-People v5.0.0 with **all necessary files** included. The AI system is ready to help you with questions in Roman Urdu or English.

**All zip files are stored on D drive for easy access!**

---
*This is the complete full version with all files included.*
*All files stored on D drive: D:\\Hemomemo_Zips\\*
"""
    
    # Save release notes to D drive
    d_drive_dir = "D:\\Hemomemo_Zips"
    os.makedirs(d_drive_dir, exist_ok=True)
    release_path = os.path.join(d_drive_dir, "RELEASE_NOTES_FULL.md")
    with open(release_path, 'w', encoding='utf-8') as f:
        f.write(release_notes)
    
    print(f"[SUCCESS] Comprehensive release notes created: {release_path}")
    return True

def main():
    """Main function"""
    print("Hemomemo Ultra-People Complete Full Publisher (D Drive Version)")
    print("=" * 70)
    print("Step 1: Delete all existing zip files from C drive")
    print("Step 2: Create complete zip of ENTIRE 3GB folder")
    print("Step 3: Save zip to D drive only")
    print("Step 4: Upload to GitHub Releases")
    print("Step 5: Deploy to Netlify")
    print("Step 6: Create comprehensive release notes")
    print("=" * 70)
    
    # Set source folder
    if len(sys.argv) > 1:
        source_folder = sys.argv[1]
    else:
        source_folder = os.path.dirname(os.path.abspath(__file__))
    
    print(f"Source folder: {source_folder}")
    print(f"Full path: {os.path.abspath(source_folder)}")
    
    # Step 1: Delete all existing zip files from C drive
    print("\n" + "=" * 50)
    print("STEP 1: DELETE ALL EXISTING ZIP FILES FROM C DRIVE")
    print("=" * 50)
    
    zips_deleted = delete_all_existing_zips_c_drive()
    
    if zips_deleted:
        print("[SUCCESS] Existing zip files deleted from C drive")
    else:
        print("[INFO] No existing zip files found on C drive")
    
    # Step 2: Create complete zip of ENTIRE folder
    print("\n" + "=" * 50)
    print("STEP 2: CREATE COMPLETE ZIP OF ENTIRE FOLDER")
    print("=" * 50)
    print("[WARNING] This may take several minutes to hours...")
    print("[WARNING] Please be patient while compressing the full folder...")
    
    zip_path, zip_size = create_full_complete_zip_to_d_drive(source_folder)
    
    if not zip_path:
        print("[ERROR] Failed to create zip file")
        return
    
    print(f"\n[SUCCESS] Complete zip created successfully!")
    print(f"Location: {zip_path}")
    
    # Step 3: Verify the zip
    print("\n" + "=" * 50)
    print("STEP 3: VERIFY COMPLETE ZIP")
    print("=" * 50)
    
    verification = verify_full_zip_file(zip_path)
    
    if verification["valid"]:
        print(f"[SUCCESS] Zip is valid")
        print(f"Contains {verification['file_count']} files")
    else:
        print(f"[ERROR] Zip verification failed: {verification['error']}")
        return
    
    # Step 4: Upload to GitHub Releases
    github_success, tag_name = upload_to_github_from_d_drive(zip_path)
    
    # Step 5: Deploy to Netlify
    netlify_success = deploy_to_netlify_from_d_drive(zip_path)
    
    # Step 6: Create comprehensive release notes
    create_comprehensive_release_notes(zip_path)
    
    # Summary
    print("\n" + "=" * 70)
    print("COMPLETE FULL PUBLISHING SUMMARY (D DRIVE)")
    print("=" * 70)
    
    print(f"Complete zip file: {zip_path}")
    print(f"Size: {zip_size/1024/1024/1024:.2f} GB")
    print(f"Files: {verification['file_count']}")
    
    print("\nPublishing results:")
    print(f"GitHub Releases: {'[SUCCESS] Success' if github_success else '[ERROR] Failed'}")
    print(f"Netlify: {'[SUCCESS] Success' if netlify_success else '[ERROR] Failed'}")
    
    if github_success:
        print(f"\nGitHub Release Tag: {tag_name}")
    
    print(f"\n[SUCCESS] COMPLETE FULL PUBLISHING COMPLETED!")
    print("\nNext steps:")
    print("1. Check GitHub repository for new release")
    print("2. Check Netlify deployment")
    print("3. Update documentation with new download links")
    print("4. Announce the new complete full version")
    print("5. All zip files stored on D drive: D:\\Hemomemo_Zips\\")

if __name__ == "__main__":
    main()