"""
Hemomemo Ultra-People Download Handler
Handles potential download errors and provides fallback options
"""

import os
import sys
import shutil
import tempfile
import zipfile
import logging
from datetime import datetime

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DownloadHandler:
    def __init__(self):
        self.temp_dir = tempfile.gettempdir()
        self.download_errors = []
        
    def handle_download_error(self, error_message, error_type="unknown"):
        """
        Handle download errors with appropriate fallbacks
        
        Args:
            error_message: Description of the error
            error_type: Type of error (network, disk, format, etc.)
        """
        self.download_errors.append({
            "error": error_message,
            "type": error_type,
            "timestamp": datetime.now().isoformat()
        })
        
        logger.error(f"Download Error ({error_type}): {error_message}")
        
        # Provide appropriate fallback based on error type
        if error_type == "network":
            return self.network_fallback()
        elif error_type == "disk":
            return self.disk_space_fallback()
        elif error_type == "format":
            return self.format_fallback()
        else:
            return self.general_fallback()
    
    def network_fallback(self):
        """Fallback for network-related errors"""
        fallback_message = """
        Network Error Detected:
        
        Possible solutions:
        1. Check your internet connection
        2. Try downloading again in a few minutes
        3. Use a different network if available
        4. Download using a different method (direct link, torrent, etc.)
        
        Alternative download options:
        - Download from GitHub repository directly
        - Use a download manager for better reliability
        """
        
        print(fallback_message)
        return {
            "success": False,
            "fallback": "network",
            "message": "Please check your connection and try again"
        }
    
    def disk_space_fallback(self):
        """Fallback for disk space related errors"""
        fallback_message = """
        Disk Space Error Detected:
        
        Possible solutions:
        1. Free up disk space (at least 1GB recommended)
        2. Choose a different download location
        3. Clean temporary files
        4. Use an external drive if available
        
        System recommendations:
        - Close unnecessary applications
        - Run disk cleanup utility
        """
        
        print(fallback_message)
        return {
            "success": False,
            "fallback": "disk",
            "message": "Please free up disk space and try again"
        }
    
    def format_fallback(self):
        """Fallback for file format related errors"""
        fallback_message = """
        File Format Error Detected:
        
        Possible solutions:
        1. Ensure you have a proper zip extraction tool
        2. Try extracting with a different program (7-Zip, WinRAR, etc.)
        3. Check if the download was corrupted
        
        Extraction tools:
        - 7-Zip (free and recommended)
        - WinRAR
        - Built-in Windows extraction
        """
        
        print(fallback_message)
        return {
            "success": False,
            "fallback": "format",
            "message": "Please check the file format and extraction tools"
        }
    
    def general_fallback(self):
        """General fallback for unknown errors"""
        fallback_message = """
        Unknown Error Detected:
        
        General troubleshooting steps:
        1. Restart your computer
        2. Try downloading again
        3. Check system requirements
        4. Contact support if the issue persists
        
        For more help:
        - Check the documentation
        - Visit the project GitHub page
        - Join the community forum
        """
        
        print(fallback_message)
        return {
            "success": False,
            "fallback": "general",
            "message": "Please try the general troubleshooting steps"
        }
    
    def validate_download(self, file_path):
        """
        Validate the downloaded file
        
        Args:
            file_path: Path to the downloaded file
            
        Returns:
            dict: Validation results
        """
        if not os.path.exists(file_path):
            return {
                "valid": False,
                "error": "File does not exist",
                "suggestion": "Check the download location"
            }
        
        # Check file size
        file_size = os.path.getsize(file_path)
        if file_size < 1024:  # Less than 1KB
            return {
                "valid": False,
                "error": "File too small, likely corrupted",
                "suggestion": "Download the file again"
            }
        
        # Check if it's a valid zip file
        if file_path.endswith('.zip'):
            try:
                with zipfile.ZipFile(file_path, 'r') as zipf:
                    # Test the archive
                    bad_files = zipf.testzip()
                    if bad_files:
                        return {
                            "valid": False,
                            "error": f"Corrupted files in archive: {bad_files}",
                            "suggestion": "Download the file again"
                        }
                    
                    # Check minimum number of files
                    file_list = zipf.namelist()
                    if len(file_list) < 10:
                        return {
                            "valid": False,
                            "error": "Archive contains too few files",
                            "suggestion": "Download the file again"
                        }
                
            except zipfile.BadZipFile:
                return {
                    "valid": False,
                    "error": "Not a valid zip file",
                    "suggestion": "Download the file again"
                }
        
        return {
            "valid": True,
            "file_size": file_size,
            "file_count": len(zipfile.ZipFile(file_path).namelist()) if file_path.endswith('.zip') else 1
        }
    
    def extract_with_fallback(self, zip_path, extract_to=None):
        """
        Extract zip file with fallback options
        
        Args:
            zip_path: Path to the zip file
            extract_to: Directory to extract to (default: same as zip)
            
        Returns:
            dict: Extraction results
        """
        if extract_to is None:
            extract_to = os.path.dirname(zip_path)
        
        # First validate the file
        validation = self.validate_download(zip_path)
        if not validation["valid"]:
            return {
                "success": False,
                "error": validation["error"],
                "suggestion": validation["suggestion"]
            }
        
        try:
            # Try standard extraction
            with zipfile.ZipFile(zip_path, 'r') as zipf:
                zipf.extractall(extract_to)
            
            return {
                "success": True,
                "extracted_to": extract_to,
                "file_count": len(zipf.namelist())
            }
            
        except Exception as e:
            # Try alternative extraction methods
            logger.error(f"Standard extraction failed: {str(e)}")
            
            # Try using command line
            try:
                import subprocess
                result = subprocess.run(['powershell', '-Command', 
                    f"Expand-Archive -Path '{zip_path}' -DestinationPath '{extract_to}' -Force"],
                    capture_output=True, text=True)
                
                if result.returncode == 0:
                    return {
                        "success": True,
                        "extracted_to": extract_to,
                        "method": "powershell",
                        "file_count": len(os.listdir(extract_to))
                    }
                else:
                    raise Exception(f"PowerShell extraction failed: {result.stderr}")
                    
            except Exception as ps_error:
                logger.error(f"PowerShell extraction failed: {str(ps_error)}")
                
                # Try manual extraction
                try:
                    manual_extract_dir = os.path.join(extract_to, "hemomemo_manual_extract")
                    os.makedirs(manual_extract_dir, exist_ok=True)
                    
                    with zipfile.ZipFile(zip_path, 'r') as zipf:
                        for file in zipf.namelist():
                            # Skip directories
                            if not file.endswith('/'):
                                zipf.extract(file, manual_extract_dir)
                    
                    return {
                        "success": True,
                        "extracted_to": manual_extract_dir,
                        "method": "manual",
                        "file_count": len([f for f in os.listdir(manual_extract_dir) if not os.path.isdir(os.path.join(manual_extract_dir, f))])
                    }
                    
                except Exception as manual_error:
                    logger.error(f"Manual extraction failed: {str(manual_error)}")
                    
                    return {
                        "success": False,
                        "error": "All extraction methods failed",
                        "suggestion": "Try extracting manually using 7-Zip or another zip tool"
                    }

def create_download_guide():
    """Create a comprehensive download guide"""
    guide = """
    Hemomemo Ultra-People Download Guide
    =====================================
    
    System Requirements:
    - Windows 10 or later
    - At least 1GB of free disk space
    - Stable internet connection
    
    Download Steps:
    1. Click the download link
    2. Wait for download to complete (may take a few minutes)
    3. Save the file to a convenient location
    4. Extract the zip file using one of these methods:
       a. Right-click and select "Extract All"
       b. Use 7-Zip (recommended)
       c. Use PowerShell: Expand-Archive -Path "file.zip" -DestinationPath "."
    
    Troubleshooting:
    - If download fails, check your internet connection
    - If extraction fails, try using 7-Zip
    - If files are missing, download again
    
    Post-Download:
    1. Navigate to the extracted folder
    2. Run "python app/hemomemo_app.py" to start the application
    3. Follow the on-screen instructions
    
    Support:
    - If you encounter issues, check the documentation
    - Visit the GitHub repository for updates
    - Join the community forum for help
    """
    
    print(guide)
    return guide

if __name__ == "__main__":
    # Create download guide
    create_download_guide()
    
    # Example usage
    handler = DownloadHandler()
    
    # Test validation
    zip_path = "C:\\Users\\user\\AppData\\Local\\Temp\\opencode\\hemomemo_ultra_people_20261205_143025.zip"
    validation = handler.validate_download(zip_path)
    print(f"\nValidation Result: {validation}")
    
    # Test extraction
    extract_result = handler.extract_with_fallback(zip_path)
    print(f"\nExtraction Result: {extract_result}")