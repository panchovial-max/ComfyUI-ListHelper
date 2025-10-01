"""
Prompt Split By Delimiter Node for ComfyUI
Splits text content using customizable delimiters
"""

import re
from typing import List, Union

class PromptSplitByDelimiter:
    """
    A ComfyUI custom node that splits text content using customizable delimiters.
    Supports both simple strings and regular expressions.
    """
    
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {"multiline": True, "default": "item1,item2,item3"}),
                "delimiter": ("STRING", {"default": ","}),
                "use_regex": ("BOOLEAN", {"default": False}),
                "remove_empty": ("BOOLEAN", {"default": True}),
                "strip_whitespace": ("BOOLEAN", {"default": True}),
            },
            "optional": {
                "max_splits": ("INT", {"default": -1, "min": -1, "max": 1000, "step": 1}),
                "preserve_delimiter": ("BOOLEAN", {"default": False}),
            }
        }
    
    RETURN_TYPES = ("LIST",)
    RETURN_NAMES = ("split_list",)
    FUNCTION = "split_text"
    CATEGORY = "ListHelper"
    
    def split_text(self, text, delimiter, use_regex, remove_empty, strip_whitespace, max_splits=-1, preserve_delimiter=False):
        """
        Split text using the specified delimiter.
        
        Args:
            text: Input text to split
            delimiter: Delimiter to use for splitting
            use_regex: Whether to treat delimiter as regex
            remove_empty: Whether to remove empty strings from result
            strip_whitespace: Whether to strip whitespace from each item
            max_splits: Maximum number of splits (-1 for no limit)
            preserve_delimiter: Whether to include delimiter in results
            
        Returns:
            List of split text items
        """
        if not text:
            return ([],)
        
        try:
            if use_regex:
                # Use regex for splitting
                if preserve_delimiter:
                    # Split but keep delimiters
                    pattern = f'({delimiter})'
                    parts = re.split(pattern, text)
                    # Filter out empty strings if requested
                    if remove_empty:
                        parts = [part for part in parts if part.strip()]
                else:
                    # Regular regex split
                    parts = re.split(delimiter, text, maxsplit=max_splits if max_splits > 0 else 0)
            else:
                # Simple string split
                if preserve_delimiter:
                    # Split but keep delimiters
                    parts = []
                    remaining = text
                    while remaining:
                        if delimiter in remaining:
                            split_pos = remaining.find(delimiter)
                            parts.append(remaining[:split_pos])
                            parts.append(delimiter)
                            remaining = remaining[split_pos + len(delimiter):]
                        else:
                            parts.append(remaining)
                            break
                else:
                    # Regular string split
                    parts = text.split(delimiter, max_splits if max_splits > 0 else -1)
            
            # Process the results
            result = []
            for part in parts:
                if strip_whitespace:
                    part = part.strip()
                
                if not remove_empty or part:
                    result.append(part)
            
            return (result,)
            
        except re.error as e:
            # If regex fails, fall back to simple string split
            parts = text.split(delimiter, max_splits if max_splits > 0 else -1)
            result = []
            for part in parts:
                if strip_whitespace:
                    part = part.strip()
                if not remove_empty or part:
                    result.append(part)
            return (result,)
