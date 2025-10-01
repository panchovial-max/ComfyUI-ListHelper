"""
Basic usage examples for ComfyUI ListHelper nodes
"""

# Example 1: Number List Generator
def example_number_list_generator():
    """
    Example of using the NumberListGenerator node
    """
    print("=== Number List Generator Example ===")
    
    # Sequential numbers from 0 to 10
    generator = NumberListGenerator()
    result = generator.generate_numbers(
        start=0.0,
        end=10.0,
        count=11,
        mode="sequential",
        seed=42,
        step=1.0
    )
    print(f"Sequential numbers: {result[0]}")
    
    # Random numbers
    result = generator.generate_numbers(
        start=0.0,
        end=100.0,
        count=5,
        mode="random",
        seed=42
    )
    print(f"Random numbers: {result[0]}")

# Example 2: Prompt Split By Delimiter
def example_prompt_split():
    """
    Example of using the PromptSplitByDelimiter node
    """
    print("\n=== Prompt Split Example ===")
    
    splitter = PromptSplitByDelimiter()
    
    # Split by comma
    text = "apple,banana,cherry,date"
    result = splitter.split_text(
        text=text,
        delimiter=",",
        use_regex=False,
        remove_empty=True,
        strip_whitespace=True
    )
    print(f"Split by comma: {result[0]}")
    
    # Split by regex
    text = "item1; item2; item3"
    result = splitter.split_text(
        text=text,
        delimiter=r";\s*",
        use_regex=True,
        remove_empty=True,
        strip_whitespace=True
    )
    print(f"Split by regex: {result[0]}")

# Example 3: List Filter
def example_list_filter():
    """
    Example of using the ListFilter node
    """
    print("\n=== List Filter Example ===")
    
    filter_node = ListFilter()
    
    # Filter by value
    input_list = ["apple", "banana", "apple", "cherry", "apple"]
    result = filter_node.filter_list(
        input_list=input_list,
        filter_type="by_value",
        invert_filter=False,
        filter_value="apple"
    )
    print(f"Filter by value 'apple': {result[0]}")
    
    # Filter by length
    input_list = ["a", "ab", "abc", "abcd", "abcde"]
    result = filter_node.filter_list(
        input_list=input_list,
        filter_type="by_length",
        invert_filter=False,
        min_length=3,
        max_length=4
    )
    print(f"Filter by length 3-4: {result[0]}")

# Example 4: List Transform
def example_list_transform():
    """
    Example of using the ListTransform node
    """
    print("\n=== List Transform Example ===")
    
    transformer = ListTransform()
    
    # Math transformation
    input_list = [1, 2, 3, 4, 5]
    result = transformer.transform_list(
        input_list=input_list,
        transform_type="math",
        operation="multiply",
        value=2.0
    )
    print(f"Multiply by 2: {result[0]}")
    
    # String transformation
    input_list = ["hello", "world", "test"]
    result = transformer.transform_list(
        input_list=input_list,
        transform_type="string",
        string_operation="upper"
    )
    print(f"Uppercase: {result[0]}")

if __name__ == "__main__":
    # Run all examples
    example_number_list_generator()
    example_prompt_split()
    example_list_filter()
    example_list_transform()
