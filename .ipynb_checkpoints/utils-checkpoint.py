"""
Utility functions for the research assistant.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def get_api_key(service):
    """
    Get API key for a service.
    
    Args:
        service: Name of service (e.g., 'openai', 'tavily')
        
    Returns:
        API key string or None
    """
    key_name = f"{service.upper()}_API_KEY"
    return os.getenv(key_name)


def save_output(content, filename, directory='examples'):
    """
    Save output to file.
    
    Args:
        content: Text content to save
        filename: Output filename
        directory: Directory to save in
    """
    os.makedirs(directory, exist_ok=True)
    filepath = os.path.join(directory, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f" Saved to {filepath}")
    return filepath


def format_output(text, max_length=None):
    """
    Format text output for display.
    
    Args:
        text: Text to format
        max_length: Maximum length (truncate if longer)
        
    Returns:
        Formatted text string
    """
    if max_length and len(text) > max_length:
        return text[:max_length] + "..."
    return text