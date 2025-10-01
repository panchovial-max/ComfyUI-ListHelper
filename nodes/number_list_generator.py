"""
Number List Generator Node for ComfyUI
Generates lists of numbers with customizable parameters
"""

import torch
import random
from typing import List, Union

class NumberListGenerator:
    """
    A ComfyUI custom node that generates lists of numbers with various patterns.
    Supports sequential, random, and custom range generation.
    """
    
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "start": ("FLOAT", {"default": 0.0, "min": -1000000, "max": 1000000, "step": 0.1}),
                "end": ("FLOAT", {"default": 10.0, "min": -1000000, "max": 1000000, "step": 0.1}),
                "count": ("INT", {"default": 10, "min": 1, "max": 10000, "step": 1}),
                "mode": (["sequential", "random", "linspace"], {"default": "sequential"}),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff}),
            },
            "optional": {
                "step": ("FLOAT", {"default": 1.0, "min": 0.001, "max": 1000, "step": 0.001}),
            }
        }
    
    RETURN_TYPES = ("LIST",)
    RETURN_NAMES = ("number_list",)
    FUNCTION = "generate_numbers"
    CATEGORY = "ListHelper"
    
    def generate_numbers(self, start, end, count, mode, seed, step=1.0):
        """
        Generate a list of numbers based on the specified parameters.
        
        Args:
            start: Starting value
            end: Ending value
            count: Number of elements to generate
            mode: Generation mode (sequential, random, linspace)
            seed: Random seed for reproducible results
            step: Step size for sequential mode
            
        Returns:
            List of generated numbers
        """
        # Set random seed for reproducible results
        random.seed(seed)
        
        if mode == "sequential":
            # Generate sequential numbers
            numbers = []
            current = start
            for _ in range(count):
                numbers.append(current)
                current += step
                if current > end:
                    break
                    
        elif mode == "random":
            # Generate random numbers within range
            numbers = [random.uniform(start, end) for _ in range(count)]
            
        elif mode == "linspace":
            # Generate evenly spaced numbers
            if count == 1:
                numbers = [start]
            else:
                step_size = (end - start) / (count - 1)
                numbers = [start + i * step_size for i in range(count)]
        
        return (numbers,)
