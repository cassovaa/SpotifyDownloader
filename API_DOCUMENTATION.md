# API Documentation

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![API Version](https://img.shields.io/badge/API%20Version-2.3.0-green.svg)](API_DOCUMENTATION.md)

## Overview
This document provides comprehensive API documentation for the Spotify to YouTube Playlist Converter application, including all classes, methods, and their usage patterns with professional-grade type annotations and detailed examples.

## Table of Contents
- [Core Classes](#core-classes)
  - [SecureCredentialManager](#securecredentialmanager)
  - [EnhancedYouTubeClient](#enhancedyoutubeclient)  
  - [HealthMonitor](#healthmonitor)
  - [VideoCache](#videocache)
  - [BeautifulDarkGUI](#beautifuldarkgui)
- [Utility Functions](#utility-functions)
  - [Input Validation](#input-validation)
  - [Security Functions](#security-functions)
  - [Network Utilities](#network-utilities)
- [Error Handling](#error-handling)
- [Configuration](#configuration)
- [Usage Examples](#usage-examples)
- [Type Definitions](#type-definitions)

## Core Classes

### SecureCredentialManager
Handles secure storage and retrieval of API credentials with multiple fallback mechanisms.

```python
class SecureCredentialManager:
    """Enhanced secure credential storage with keyring and encryption fallback."""
    
    def __init__(self):
        """Initialize credential manager with platform-specific storage."""
        
    def save_credentials(self, spotify_creds, youtube_creds_path) -> bool:
        """
        Securely save credentials using best available method.
        
        Args:
            spotify_creds (dict): Spotify API credentials
            youtube_creds_path (str): Path to YouTube credentials file
            
        Returns:
            bool: True if successful, False otherwise
        """
        
    def load_credentials(self) -> tuple:
        """
        Load credentials using best available method.
        
        Returns:
            tuple: (spotify_creds, youtube_path) or (None, None)
        """
```

### EnhancedYouTubeClient
YouTube API client with quota management, caching, and error recovery.

```python
class EnhancedYouTubeClient:
    """Enhanced YouTube client with quota management and optimized search."""
    
    def __init__(self, client_secrets_file: str):
        """
        Initialize YouTube client.
        
        Args:
            client_secrets_file (str): Path to client_secret.json file
        """
        
    def authenticate(self) -> bool:
        """
        Enhanced authentication with PKCE support.
        
        Returns:
            bool: True if authentication successful
        """
        
    def search_video(self, query: str, max_results: int = 5) -> tuple:
        """
        Search for videos with intelligent caching.
        
        Args:
            query (str): Search query
            max_results (int): Maximum results to return
            
        Returns:
            tuple: (video_id, match_score, video_title) or (None, 0, None)
        """
        
    def create_playlist(self, name: str, privacy: str = "private") -> str:
        """
        Create YouTube playlist with quota tracking.
        
        Args:
            name (str): Playlist name (sanitized automatically)
            privacy (str): Privacy setting (private/unlisted/public)
            
        Returns:
            str: Playlist ID
            
        Raises:
            QuotaExceededException: If quota limit reached
            ValueError: If invalid parameters
        """
        
    def add_video_to_playlist(self, playlist_id: str, video_id: str) -> bool:
        """
        Add video to playlist with error handling.
        
        Args:
            playlist_id (str): YouTube playlist ID
            video_id (str): YouTube video ID
            
        Returns:
            bool: True if successful
        """
```

### HealthMonitor
Monitors API usage, performance metrics, and system health.

```python
class HealthMonitor:
    """Monitor API health and track usage metrics."""
    
    def __init__(self):
        """Initialize health monitor with metric tracking."""
        
    def record_youtube_quota_usage(self, units: int, operation: str):
        """
        Record YouTube quota usage.
        
        Args:
            units (int): Quota units consumed
            operation (str): Operation description
        """
        
    def get_health_status(self) -> dict:
        """
        Get comprehensive health status.
        
        Returns:
            dict: Health metrics including quota, cache, errors
        """
```

### VideoCache
Intelligent caching system for YouTube search results.

```python
class VideoCache:
    """Intelligent video search result caching with TTL."""
    
    def __init__(self, cache_dir: str = "cache", ttl: int = 3600):
        """
        Initialize cache.
        
        Args:
            cache_dir (str): Cache directory path
            ttl (int): Time-to-live in seconds
        """
        
    def get(self, query: str) -> tuple:
        """
        Get cached result.
        
        Args:
            query (str): Search query
            
        Returns:
            tuple: (found, data) - found is bool, data is cached result
        """
        
    def set(self, query: str, data: dict):
        """
        Cache search result.
        
        Args:
            query (str): Search query
            data (dict): Result data to cache
        """
```

### BeautifulDarkGUI
Main application GUI with premium dark theme.

```python
class BeautifulDarkGUI:
    """Beautiful premium dark-themed GUI with stunning visual effects."""
    
    def __init__(self):
        """Initialize GUI with dark theme and security features."""
        
    def thread_safe_update(self, func, *args):
        """
        Execute UI updates safely from any thread.
        
        Args:
            func: Function to execute
            *args: Arguments for function
        """
        
    def convert_playlist(self, playlist_id: str):
        """
        Convert playlist with beautiful progress updates.
        
        Args:
            playlist_id (str): Spotify playlist ID
        """
```

## Utility Functions

### Input Validation

```python
class InputValidator:
    """Secure input validation for URLs and user data."""
    
    @staticmethod
    def validate_spotify_url(url: str) -> str:
        """
        Validate and extract playlist ID from Spotify URL.
        
        Args:
            url (str): Spotify playlist URL
            
        Returns:
            str: Playlist ID
            
        Raises:
            ValueError: If URL is invalid or insecure
        """
        
    @staticmethod
    def validate_playlist_name(name: str) -> str:
        """
        Validate and sanitize playlist name.
        
        Args:
            name (str): Raw playlist name
            
        Returns:
            str: Sanitized name (max 150 chars, safe characters)
        """
```

### Security Functions

```python
def generate_pkce_pair() -> tuple:
    """
    Generate PKCE code verifier and challenge for secure OAuth.
    
    Returns:
        tuple: (code_verifier, code_challenge) or (None, None) if error
    """

def setup_logging() -> logging.Logger:
    """
    Configure secure logging with sensitive data filtering.
    
    Returns:
        logging.Logger: Configured logger instance
    """
```

### Network Utilities

```python
def create_robust_session() -> requests.Session:
    """
    Create requests session with enhanced retry and timeout configuration.
    
    Returns:
        requests.Session: Configured session with retry logic
    """

def validate_api_response(response: dict, expected_keys: list = None) -> dict:
    """
    Validate API response structure and content.
    
    Args:
        response (dict): API response to validate
        expected_keys (list): Required keys to check for
        
    Returns:
        dict: Validated response
        
    Raises:
        ValueError: If response is invalid or contains errors
    """
```

## Error Handling

### Custom Exceptions

```python
class QuotaExceededException(Exception):
    """Raised when YouTube API quota is exceeded."""
    pass

class CircuitBreakerOpenException(Exception):
    """Raised when circuit breaker is open due to failures."""
    pass
```

### Error Recovery Patterns

The application implements several error recovery patterns:

1. **Circuit Breaker Pattern**: Automatically stops making API calls after repeated failures
2. **Exponential Backoff**: Increases delay between retry attempts
3. **Graceful Degradation**: Falls back to basic functionality when advanced features fail
4. **User-Friendly Messaging**: Converts technical errors to actionable user messages

## Configuration

### Constants
```python
# API Limits
YOUTUBE_DAILY_QUOTA_LIMIT = 10000
YOUTUBE_SEARCH_COST = 100
QUOTA_WARNING_THRESHOLD = 0.8  # 80%
QUOTA_SAFETY_THRESHOLD = 0.9   # 90%

# Performance
MAX_RESULTS_PER_SEARCH = 5
MAX_WORKER_THREADS = 3
DELAY_BETWEEN_REQUESTS = 0.5
DEFAULT_LIMIT = 100

# Security
SPOTIFY_REDIRECT_URI = 'http://127.0.0.1:8888/callback'
SPOTIFY_SCOPE = 'user-library-read playlist-read-private playlist-read-collaborative'
YOUTUBE_SCOPES = ['https://www.googleapis.com/auth/youtube']
```

### Color Scheme
The application uses a comprehensive dark mode color palette defined in `BEAUTIFUL_COLORS` dictionary with semantic color naming for consistency.

## Usage Examples

### Basic Conversion
```python
# Initialize GUI
app = BeautifulDarkGUI()

# Run conversion (called internally by GUI)
playlist_id = InputValidator.validate_spotify_url(user_url)
app.convert_playlist(playlist_id)
```

### Manual API Usage
```python
# Setup YouTube client
yt_client = EnhancedYouTubeClient("client_secret.json")
yt_client.authenticate()

# Search for video
video_id, score, title = yt_client.search_video("Artist Song Name")

# Create playlist
playlist_id = yt_client.create_playlist("My Playlist", privacy="private")

# Add video to playlist
success = yt_client.add_video_to_playlist(playlist_id, video_id)
```

### Health Monitoring
```python
# Get current health status
health = yt_client.health_monitor.get_health_status()
print(f"Quota used: {health['youtube_quota']['used']}")
print(f"Cache hit rate: {health['cache_performance']['hit_rate_percentage']:.1f}%")
```

## Security Considerations

1. **Credential Storage**: Never store credentials in plain text in production
2. **Input Validation**: Always validate and sanitize user inputs
3. **Network Security**: Use HTTPS and verify SSL certificates
4. **Logging**: Filter sensitive data from log outputs
5. **OAuth Security**: Implement PKCE where supported

## Performance Best Practices

1. **Use Caching**: Enable video cache for repeated searches
2. **Monitor Quota**: Track YouTube API quota usage
3. **Batch Operations**: Process multiple items efficiently
4. **Connection Pooling**: Reuse HTTP connections
5. **Circuit Breakers**: Implement failure detection and recovery

## Rate Limiting

The application automatically handles rate limiting through:
- **Exponential backoff** on API failures
- **Quota monitoring** with configurable thresholds
- **Circuit breaker pattern** for automatic recovery
- **Request spacing** to avoid overwhelming APIs

## Type Definitions

### Common Type Aliases
```python
from typing import Dict, List, Tuple, Optional, Union, Any

# API Response Types
SpotifyCredentials = Dict[str, str]  # {'client_id': str, 'client_secret': str}
HealthMetrics = Dict[str, Union[int, float, str, Dict[str, Any]]]
SearchResult = Tuple[Optional[str], int, Optional[str]]  # (video_id, score, title)
CacheEntry = Dict[str, Any]  # Cached search result data

# UI Callback Types  
ProgressCallback = Optional[Callable[[str], None]]
StatusCallback = Optional[Callable[[str, str], None]]  # (message, level)
```

### Exception Hierarchy
```
Exception
├── QuotaExceededException
│   └── Raised when YouTube API quota limits are exceeded
├── CircuitBreakerOpenException
│   └── Raised when circuit breaker is open due to failures
└── ValueError (built-in)
    ├── Invalid URL formats
    ├── Invalid playlist names
    └── Invalid API responses
```

### Configuration Constants
```python
# API Quotas
YOUTUBE_DAILY_QUOTA_LIMIT: int = 10000
YOUTUBE_SEARCH_COST: int = 100
YOUTUBE_PLAYLIST_INSERT_COST: int = 50
YOUTUBE_PLAYLIST_ITEM_INSERT_COST: int = 50

# Performance Tuning
MAX_RESULTS_PER_SEARCH: int = 5
MAX_WORKER_THREADS: int = 3
DELAY_BETWEEN_REQUESTS: float = 0.5
DEFAULT_LIMIT: int = 100

# Security Settings
SPOTIFY_REDIRECT_URI: str = 'http://127.0.0.1:8888/callback'
SPOTIFY_SCOPE: str = 'user-library-read playlist-read-private playlist-read-collaborative'
YOUTUBE_SCOPES: List[str] = ['https://www.googleapis.com/auth/youtube']
```

---

For detailed implementation examples, see the main application code and comprehensive unit tests in the `tests/` directory.