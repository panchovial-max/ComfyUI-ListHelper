"""
ComfyUI ListHelper - Custom nodes for enhanced list manipulation and AI integration
"""

# Import all custom nodes
from .nodes.number_list_generator import NumberListGenerator
from .nodes.prompt_split_by_delimiter import PromptSplitByDelimiter
from .nodes.audio_list_combine import AudioListCombine
from .nodes.list_filter import ListFilter
from .nodes.list_transform import ListTransform

# Define the node class mappings for ComfyUI
NODE_CLASS_MAPPINGS = {
    "NumberListGenerator": NumberListGenerator,
    "PromptSplitByDelimiter": PromptSplitByDelimiter,
    "AudioListCombine": AudioListCombine,
    "ListFilter": ListFilter,
    "ListTransform": ListTransform,
}

# Define the display names for the nodes
NODE_DISPLAY_NAME_MAPPINGS = {
    "NumberListGenerator": "Number List Generator",
    "PromptSplitByDelimiter": "Prompt Split By Delimiter",
    "AudioListCombine": "Audio List Combine",
    "ListFilter": "List Filter",
    "ListTransform": "List Transform",
}

# Export the mappings
__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
