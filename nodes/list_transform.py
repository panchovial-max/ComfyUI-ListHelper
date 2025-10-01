"""
List Transform Node for ComfyUI
Transforms list elements using custom functions
"""

from typing import List, Union, Any, Callable

class ListTransform:
    """
    A ComfyUI custom node that transforms list elements using various operations.
    Supports mathematical operations, string transformations, and custom functions.
    """
    
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input_list": ("LIST", {"default": []}),
                "transform_type": (["math", "string", "custom", "type_cast"], {"default": "math"}),
                "operation": (["add", "subtract", "multiply", "divide", "power"], {"default": "add"}),
            },
            "optional": {
                "value": ("FLOAT", {"default": 1.0, "min": -1000000, "max": 1000000, "step": 0.1}),
                "string_operation": (["upper", "lower", "strip", "replace", "prefix", "suffix"], {"default": "upper"}),
                "replace_from": ("STRING", {"default": ""}),
                "replace_to": ("STRING", {"default": ""}),
                "prefix_text": ("STRING", {"default": ""}),
                "suffix_text": ("STRING", {"default": ""}),
                "target_type": (["string", "int", "float", "bool"], {"default": "string"}),
                "custom_function": ("STRING", {"default": "x * 2"}),
            }
        }
    
    RETURN_TYPES = ("LIST",)
    RETURN_NAMES = ("transformed_list",)
    FUNCTION = "transform_list"
    CATEGORY = "ListHelper"
    
    def transform_list(self, input_list, transform_type, operation, value=1.0, string_operation="upper",
                      replace_from="", replace_to="", prefix_text="", suffix_text="", 
                      target_type="string", custom_function="x * 2"):
        """
        Transform list elements using the specified operation.
        
        Args:
            input_list: Input list to transform
            transform_type: Type of transformation to apply
            operation: Mathematical operation (for math type)
            value: Value to use in mathematical operations
            string_operation: String operation to apply
            replace_from: Text to replace (for string operations)
            replace_to: Replacement text (for string operations)
            prefix_text: Prefix to add (for string operations)
            suffix_text: Suffix to add (for string operations)
            target_type: Target type for type casting
            custom_function: Custom function expression
            
        Returns:
            Transformed list
        """
        if not input_list:
            return ([],)
        
        try:
            transformed_items = []
            
            for item in input_list:
                transformed_item = self._transform_item(
                    item, transform_type, operation, value, string_operation,
                    replace_from, replace_to, prefix_text, suffix_text,
                    target_type, custom_function
                )
                transformed_items.append(transformed_item)
            
            return (transformed_items,)
            
        except Exception as e:
            print(f"Error transforming list: {e}")
            return (input_list,)
    
    def _transform_item(self, item, transform_type, operation, value, string_operation,
                       replace_from, replace_to, prefix_text, suffix_text, target_type, custom_function):
        """Transform a single item based on the specified parameters."""
        
        if transform_type == "math":
            return self._math_transform(item, operation, value)
        elif transform_type == "string":
            return self._string_transform(item, string_operation, replace_from, replace_to, prefix_text, suffix_text)
        elif transform_type == "type_cast":
            return self._type_cast(item, target_type)
        elif transform_type == "custom":
            return self._custom_transform(item, custom_function)
        else:
            return item
    
    def _math_transform(self, item, operation, value):
        """Apply mathematical transformation to an item."""
        try:
            # Convert to float for mathematical operations
            num_item = float(item)
            
            if operation == "add":
                return num_item + value
            elif operation == "subtract":
                return num_item - value
            elif operation == "multiply":
                return num_item * value
            elif operation == "divide":
                return num_item / value if value != 0 else num_item
            elif operation == "power":
                return num_item ** value
            else:
                return num_item
        except (ValueError, TypeError):
            return item
    
    def _string_transform(self, item, operation, replace_from, replace_to, prefix_text, suffix_text):
        """Apply string transformation to an item."""
        try:
            str_item = str(item)
            
            if operation == "upper":
                return str_item.upper()
            elif operation == "lower":
                return str_item.lower()
            elif operation == "strip":
                return str_item.strip()
            elif operation == "replace":
                return str_item.replace(replace_from, replace_to)
            elif operation == "prefix":
                return prefix_text + str_item
            elif operation == "suffix":
                return str_item + suffix_text
            else:
                return str_item
        except:
            return item
    
    def _type_cast(self, item, target_type):
        """Cast an item to the target type."""
        try:
            if target_type == "string":
                return str(item)
            elif target_type == "int":
                return int(float(item))  # Convert via float first to handle string numbers
            elif target_type == "float":
                return float(item)
            elif target_type == "bool":
                return bool(item)
            else:
                return item
        except (ValueError, TypeError):
            return item
    
    def _custom_transform(self, item, custom_function):
        """Apply custom transformation using a function expression."""
        try:
            # Create a safe evaluation context
            safe_dict = {
                "x": item,
                "len": len if hasattr(item, '__len__') else lambda x: 1,
                "str": str,
                "int": int,
                "float": float,
                "abs": abs,
                "round": round,
            }
            
            # Evaluate the custom function
            result = eval(custom_function, {"__builtins__": {}}, safe_dict)
            return result
        except:
            return item
