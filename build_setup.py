"""
Setup script for creating a standalone EXE from the Spotify to YouTube converter.
This script uses PyInstaller to create a beautiful self-contained executable.
"""
import PyInstaller.__main__
import os
import shutil
from pathlib import Path

def create_exe():
    """Create a standalone EXE."""
    print("Creating Spotify to YouTube Converter EXE...")
    
    # Clean previous builds (with error handling)
    def safe_remove_tree(path):
        if os.path.exists(path):
            try:
                shutil.rmtree(path)
                print(f"Cleaned {path}")
            except PermissionError:
                print(f"Could not remove {path} - file may be in use")
                print(f"   Close any running instances and try again")
                return False
        return True
    
    safe_remove_tree("build")
    safe_remove_tree("dist")
    
    # PyInstaller arguments for a self-contained EXE
    pyinstaller_args = [
        'SpotifyToYoutube.py',          # Main script
        '--onefile',                       # Single EXE file
        '--windowed',                      # No console window (GUI only)
        '--name=SpotifyToYouTube',        # EXE name
        '--distpath=dist',                # Output directory
        '--workpath=build',               # Build directory
        '--add-data=credentials;credentials', # Include credentials folder
        '--hidden-import=spotipy',
        '--hidden-import=google.auth',
        '--hidden-import=google_auth_oauthlib',
        '--hidden-import=googleapiclient',
        '--hidden-import=tkinterdnd2',
        '--hidden-import=cryptography',
        '--hidden-import=fuzzywuzzy',
        '--collect-all=google',
        '--collect-all=spotipy',
        '--clean',                        # Clean cache
    ]
    
    print("Building executable...")
    PyInstaller.__main__.run(pyinstaller_args)
    
    # Check if build was successful
    exe_path = Path("dist/SpotifyToYouTube.exe")
    if exe_path.exists():
        size_mb = exe_path.stat().st_size / (1024 * 1024)
        print(f"Success! Created EXE:")
        print(f"   Location: {exe_path.absolute()}")
        print(f"   Size: {size_mb:.1f} MB")
        print(f"   Ready to distribute!")
    else:
        print("Build failed - EXE not found")

if __name__ == "__main__":
    create_exe()