"""
List Filter Node for ComfyUI
Filters lists based on various criteria
"""

from typing import List, Union, Any

class ListFilter:
    """
    A ComfyUI custom node that filters lists based on various criteria.
    Supports filtering by value, type, length, and custom conditions.
    """
    
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_list": ("LIST", {"default": []}),
                "filter_type": (["by_value", "by_type", "by_length", "by_condition"], {"default": "by_value"}),
                "invert_filter": ("BOOLEAN", {"default": False}),
            },
            "optional": {
                "filter_value": ("STRING", {"default": ""}),
                "target_type": (["string", "int", "float", "bool", "list", "dict"], {"default": "string"}),
                "min_length": ("INT", {"default": 0, "min": 0, "max": 10000, "step": 1}),
                "max_length": ("INT", {"default": 1000, "min": 0, "max": 10000, "step": 1}),
                "condition": ("STRING", {"default": "x > 0"}),
            }
        }
    
    RETURN_TYPES = ("LIST",)
    RETURN_NAMES = ("filtered_list",)
    FUNCTION = "filter_list"
    CATEGORY = "ListHelper"
    
    def filter_list(self, input_list, filter_type, invert_filter, filter_value="", target_type="string", 
                   min_length=0, max_length=1000, condition="x > 0"):
        """
        Filter a list based on the specified criteria.
        
        Args:
            input_list: Input list to filter
            filter_type: Type of filtering to apply
            invert_filter: Whether to invert the filter result
            filter_value: Value to filter by (for by_value mode)
            target_type: Target type to filter by (for by_type mode)
            min_length: Minimum length for filtering (for by_length mode)
            max_length: Maximum length for filtering (for by_length mode)
            condition: Custom condition for filtering (for by_condition mode)
            
        Returns:
            Filtered list
        """
        if not input_list:
            return ([],)
        
        try:
            filtered_items = []
            
            for item in input_list:
                should_include = False
                
                if filter_type == "by_value":
                    should_include = str(item) == filter_value
                    
                elif filter_type == "by_type":
                    should_include = self._check_type(item, target_type)
                    
                elif filter_type == "by_length":
                    if hasattr(item, '__len__'):
                        length = len(item)
                        should_include = min_length <= length <= max_length
                    else:
                        should_include = min_length <= 1 <= max_length
                        
                elif filter_type == "by_condition":
                    should_include = self._evaluate_condition(item, condition)
                
                # Apply inversion if requested
                if invert_filter:
                    should_include = not should_include
                
                if should_include:
                    filtered_items.append(item)
            
            return (filtered_items,)
            
        except Exception as e:
            print(f"Error filtering list: {e}")
            return (input_list,)
    
    def _check_type(self, item, target_type):
        """Check if item matches the target type."""
        type_mapping = {
            "string": str,
            "int": int,
            "float": float,
            "bool": bool,
            "list": list,
            "dict": dict,
        }
        
        if target_type in type_mapping:
            try:
                return isinstance(item, type_mapping[target_type])
            except:
                return False
        return False
    
    def _evaluate_condition(self, item, condition):
        """Safely evaluate a condition on an item."""
        try:
            # Create a safe evaluation context
            safe_dict = {
                "x": item,
                "len": len if hasattr(item, '__len__') else lambda x: 1,
                "str": str,
                "int": int,
                "float": float,
            }
            
            # Evaluate the condition
            result = eval(condition, {"__builtins__": {}}, safe_dict)
            return bool(result)
        except:
            return False
