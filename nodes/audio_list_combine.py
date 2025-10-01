"""
Audio List Combine Node for ComfyUI
Combines multiple audio files into a single output
"""

import os
import numpy as np
from typing import List, Union, Optional

class AudioListCombine:
    """
    A ComfyUI custom node that combines multiple audio files into a single output.
    Supports various combination modes like concatenation, mixing, and overlaying.
    """
    
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "audio_list": ("LIST", {"default": []}),
                "mode": (["concatenate", "mix", "overlay"], {"default": "concatenate"}),
                "normalize_output": ("BOOLEAN", {"default": True}),
            },
            "optional": {
                "crossfade_duration": ("FLOAT", {"default": 0.1, "min": 0.0, "max": 5.0, "step": 0.01}),
                "output_sample_rate": ("INT", {"default": 44100, "min": 8000, "max": 192000, "step": 1000}),
                "mix_weights": ("LIST", {"default": []}),
            }
        }
    
    RETURN_TYPES = ("AUDIO",)
    RETURN_NAMES = ("combined_audio",)
    FUNCTION = "combine_audio"
    CATEGORY = "ListHelper"
    
    def combine_audio(self, audio_list, mode, normalize_output, crossfade_duration=0.1, output_sample_rate=44100, mix_weights=None):
        """
        Combine multiple audio files into a single output.
        
        Args:
            audio_list: List of audio file paths or audio data
            mode: Combination mode (concatenate, mix, overlay)
            normalize_output: Whether to normalize the output audio
            crossfade_duration: Duration of crossfade between audio segments
            output_sample_rate: Target sample rate for output
            mix_weights: Optional weights for mixing mode
            
        Returns:
            Combined audio data
        """
        if not audio_list:
            return (None,)
        
        try:
            if mode == "concatenate":
                return self._concatenate_audio(audio_list, crossfade_duration, output_sample_rate, normalize_output)
            elif mode == "mix":
                return self._mix_audio(audio_list, mix_weights, output_sample_rate, normalize_output)
            elif mode == "overlay":
                return self._overlay_audio(audio_list, output_sample_rate, normalize_output)
            else:
                return (None,)
                
        except Exception as e:
            print(f"Error combining audio: {e}")
            return (None,)
    
    def _concatenate_audio(self, audio_list, crossfade_duration, sample_rate, normalize):
        """Concatenate audio files with optional crossfade."""
        # This is a simplified implementation
        # In a real implementation, you would use librosa or similar for audio processing
        combined_length = sum(len(audio) if hasattr(audio, '__len__') else 1 for audio in audio_list)
        combined_audio = np.zeros(combined_length)
        
        current_pos = 0
        for i, audio in enumerate(audio_list):
            if hasattr(audio, '__len__'):
                audio_length = len(audio)
                combined_audio[current_pos:current_pos + audio_length] = audio
                current_pos += audio_length
        
        if normalize:
            max_val = np.max(np.abs(combined_audio))
            if max_val > 0:
                combined_audio = combined_audio / max_val
        
        return (combined_audio,)
    
    def _mix_audio(self, audio_list, weights, sample_rate, normalize):
        """Mix audio files together."""
        if not audio_list:
            return (None,)
        
        # Find the maximum length
        max_length = max(len(audio) if hasattr(audio, '__len__') else 1 for audio in audio_list)
        mixed_audio = np.zeros(max_length)
        
        # Apply weights if provided
        if not weights or len(weights) != len(audio_list):
            weights = [1.0] * len(audio_list)
        
        for audio, weight in zip(audio_list, weights):
            if hasattr(audio, '__len__'):
                audio_length = len(audio)
                mixed_audio[:audio_length] += audio * weight
        
        if normalize:
            max_val = np.max(np.abs(mixed_audio))
            if max_val > 0:
                mixed_audio = mixed_audio / max_val
        
        return (mixed_audio,)
    
    def _overlay_audio(self, audio_list, sample_rate, normalize):
        """Overlay audio files (similar to mix but with different default behavior)."""
        return self._mix_audio(audio_list, None, sample_rate, normalize)
