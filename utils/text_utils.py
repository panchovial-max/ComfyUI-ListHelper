"""
Text utility functions for ComfyUI ListHelper
"""

import re
from typing import List, Union, Optional

def clean_text(text: str, remove_extra_spaces: bool = True, 
               remove_special_chars: bool = False) -> str:
    """
    Clean and normalize text.
    
    Args:
        text: Input text to clean
        remove_extra_spaces: Whether to remove extra whitespace
        remove_special_chars: Whether to remove special characters
        
    Returns:
        Cleaned text
    """
    if not text:
        return ""
    
    result = text
    
    if remove_extra_spaces:
        # Replace multiple spaces with single space
        result = re.sub(r'\s+', ' ', result)
        result = result.strip()
    
    if remove_special_chars:
        # Keep only alphanumeric characters and basic punctuation
        result = re.sub(r'[^a-zA-Z0-9\s.,!?;:-]', '', result)
    
    return result

def split_text_smart(text: str, delimiters: List[str], 
                    preserve_delimiters: bool = False) -> List[str]:
    """
    Split text using multiple delimiters intelligently.
    
    Args:
        text: Input text to split
        delimiters: List of delimiters to use
        preserve_delimiters: Whether to include delimiters in results
        
    Returns:
        List of split text segments
    """
    if not text or not delimiters:
        return [text] if text else []
    
    # Create regex pattern from delimiters
    escaped_delimiters = [re.escape(d) for d in delimiters]
    pattern = '|'.join(escaped_delimiters)
    
    if preserve_delimiters:
        # Split but keep delimiters
        pattern = f'({pattern})'
        parts = re.split(pattern, text)
        # Filter out empty strings
        parts = [part for part in parts if part.strip()]
    else:
        # Regular split
        parts = re.split(pattern, text)
        # Filter out empty strings
        parts = [part.strip() for part in parts if part.strip()]
    
    return parts

def extract_numbers(text: str, return_type: str = "float") -> List[Union[int, float]]:
    """
    Extract numbers from text.
    
    Args:
        text: Input text to extract numbers from
        return_type: Type of numbers to return ("int" or "float")
        
    Returns:
        List of extracted numbers
    """
    if not text:
        return []
    
    # Find all number patterns
    number_pattern = r'-?\d+\.?\d*'
    matches = re.findall(number_pattern, text)
    
    numbers = []
    for match in matches:
        try:
            if return_type == "int":
                numbers.append(int(float(match)))
            else:
                numbers.append(float(match))
        except ValueError:
            continue
    
    return numbers

def format_list_as_text(items: List, separator: str = ", ", 
                       prefix: str = "", suffix: str = "") -> str:
    """
    Format a list as text with custom formatting.
    
    Args:
        items: List of items to format
        separator: Separator between items
        prefix: Prefix for the entire text
        suffix: Suffix for the entire text
        
    Returns:
        Formatted text string
    """
    if not items:
        return prefix + suffix
    
    text = separator.join(str(item) for item in items)
    return prefix + text + suffix

def truncate_text(text: str, max_length: int, 
                 truncation_suffix: str = "...") -> str:
    """
    Truncate text to a maximum length.
    
    Args:
        text: Input text to truncate
        max_length: Maximum length of the result
        truncation_suffix: Suffix to add when truncating
        
    Returns:
        Truncated text
    """
    if not text or len(text) <= max_length:
        return text
    
    if len(truncation_suffix) >= max_length:
        return truncation_suffix[:max_length]
    
    return text[:max_length - len(truncation_suffix)] + truncation_suffix
