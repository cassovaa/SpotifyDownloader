# Animated GIF Help Files

This folder contains animated GIFs that provide visual guidance in the YouTube API setup process, following the actual Google Cloud Console workflow.

## Setup Images:

### `spotify_redirectURI.png`
- **Purpose**: Shows where to add the redirect URI in Spotify app settings
- **Content**: Screenshot showing the redirect URI field with `http://127.0.0.1:8888/callback`
- **Usage**: Displayed in main README Spotify API setup section

### `youtube_oauth_app_information.png`
- **Purpose**: Shows the OAuth consent screen app information form
- **Content**: Screenshot showing App name field and other consent screen settings
- **Dimensions**: 600x400 pixels for better readability
- **Usage**: Displayed in main README YouTube API setup section and in setup interface Step 2

### `youtube_branding_audience.png`
- **Purpose**: Shows the OAuth consent screen branding and audience configuration
- **Content**: Screenshot showing the App Information section with form fields
- **Dimensions**: 500x600 pixels (optimized for taller aspect ratio to prevent squishing)
- **Usage**: Displayed in setup interface Step 2 - Configure OAuth Consent Screen

### `youtube_oauth_consent.png`
- **Purpose**: Shows the OAuth client creation screen for desktop applications
- **Content**: Screenshot showing application type selection and naming
- **Dimensions**: 550x350 pixels (optimized to prevent squishing)
- **Usage**: Displayed in setup interface Step 2 - Configure OAuth Consent Screen

### `youtube_publish_user.png`
- **Purpose**: Shows the CRITICAL Test Users section where users must add their Gmail address
- **Content**: Screenshot showing Publishing status (Testing), OAuth user cap info, and Test Users section
- **Dimensions**: 600x450 pixels (optimized for clear visibility)
- **Usage**: Displayed in setup interface Step 2 - CRITICAL step for authentication to work

## Required GIF Files (in correct order):

### `youtube_api_enable.gif`
- **Purpose**: Shows how to create project and enable YouTube Data API v3
- **Dimensions**: 450x280 pixels (will be automatically resized if different)
- **Content**: Screen recording showing:
  1. Creating a new Google Cloud project
  2. Going to APIs & Services → Library
  3. Scrolling down to find "YouTube Data API v3" 
  4. Clicking to enable the API
- **Usage**: Displayed in STEP 1 - Create Project & Enable YouTube API

### `youtube_oauth_consent.gif`
- **Purpose**: Shows how to configure the OAuth consent screen (required before creating credentials)
- **Dimensions**: 550x350 pixels (optimized to prevent squishing)
- **Content**: Screen recording showing:
  1. Go to APIs & Services → OAuth consent screen
  2. Choose "User data" (not "Public data")
  3. Fill in App name: "YouTube Playlist Converter"
  4. Complete consent screen configuration
- **Usage**: Displayed in STEP 2 - Configure OAuth Consent Screen

### `youtube_create_credentials.gif`
- **Purpose**: Shows creating OAuth credentials AFTER consent screen is configured
- **Dimensions**: 450x280 pixels (will be automatically resized if different)
- **Content**: Screen recording showing:
  1. Go to APIs & Services → Credentials
  2. Click "Create Credentials" → "OAuth client ID"
  3. Choose "Desktop application" as application type
  4. Download the JSON file
- **Usage**: Displayed in STEP 3 - Create OAuth Credentials

## Technical Notes:

- **Supported Formats**: Standard GIF format with multiple frames
- **Automatic Loading**: GIFs are loaded and animated automatically when present
- **Graceful Fallback**: If GIF files are missing, helpful placeholder text is shown instead
- **Performance**: GIFs are resized on load and cached in memory for smooth animation
- **Frame Rate**: Animation cycles through frames every 100ms (adjustable in code)

## Creating GIFs:

1. **Screen Recording**: Use tools like OBS, ScreenToGif, or LICEcap
2. **Optimal Duration**: 3-8 seconds showing the complete process
3. **Clear Actions**: Make mouse movements slow and deliberate
4. **Highlight Elements**: Circle or highlight the specific UI elements users need to find
5. **File Size**: Keep under 2MB for good performance

## Installation:

Simply place your GIF files in this folder with the exact filenames listed above. The interface will automatically detect and display them.