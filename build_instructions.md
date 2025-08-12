# Building EXE for Distribution

## Quick Setup

1. Install build requirements:
```bash
pip install -r build_requirements.txt
```

2. Build the EXE:
```bash
python build_setup.py
```

## What happens:
- Creates a single EXE file in the `dist` folder
- Includes all dependencies (no Python installation needed)
- Self-contained with GUI (no console window)
- Ready to distribute!

## Output file:
`dist/SpotifyToYouTube.exe` - This is the complete application

## Notes:
- The EXE will be ~80-120 MB (includes Python + all libraries)
- First run may be slower as it extracts files
- Windows may show security warning - click "More info" → "Run anyway"
- Users will need to get API credentials on first run