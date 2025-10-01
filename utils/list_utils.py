"""
List utility functions for ComfyUI ListHelper
"""

from typing import List, Any, Union

def validate_list(input_data: Any) -> List:
    """
    Validate and convert input data to a list.
    
    Args:
        input_data: Input data to validate
        
    Returns:
        Validated list
    """
    if input_data is None:
        return []
    
    if isinstance(input_data, list):
        return input_data
    
    if isinstance(input_data, (tuple, set)):
        return list(input_data)
    
    # Convert single items to list
    return [input_data]

def flatten_list(nested_list: List, max_depth: int = -1) -> List:
    """
    Flatten a nested list structure.
    
    Args:
        nested_list: Nested list to flatten
        max_depth: Maximum depth to flatten (-1 for unlimited)
        
    Returns:
        Flattened list
    """
    result = []
    current_depth = 0
    
    def _flatten(items, depth):
        nonlocal current_depth
        current_depth = depth
        
        if max_depth != -1 and depth >= max_depth:
            result.extend(items)
            return
        
        for item in items:
            if isinstance(item, list):
                _flatten(item, depth + 1)
            else:
                result.append(item)
    
    _flatten(nested_list, 0)
    return result

def chunk_list(input_list: List, chunk_size: int) -> List[List]:
    """
    Split a list into chunks of specified size.
    
    Args:
        input_list: List to chunk
        chunk_size: Size of each chunk
        
    Returns:
        List of chunks
    """
    if chunk_size <= 0:
        return [input_list]
    
    chunks = []
    for i in range(0, len(input_list), chunk_size):
        chunks.append(input_list[i:i + chunk_size])
    
    return chunks

def remove_duplicates(input_list: List, preserve_order: bool = True) -> List:
    """
    Remove duplicates from a list.
    
    Args:
        input_list: List to deduplicate
        preserve_order: Whether to preserve original order
        
    Returns:
        List with duplicates removed
    """
    if not preserve_order:
        return list(set(input_list))
    
    seen = set()
    result = []
    for item in input_list:
        if item not in seen:
            seen.add(item)
            result.append(item)
    
    return result
