"""
Audio utility functions for ComfyUI ListHelper
"""

import numpy as np
from typing import List, Union, Optional

def normalize_audio(audio_data: np.ndarray, target_level: float = 0.95) -> np.ndarray:
    """
    Normalize audio data to a target level.
    
    Args:
        audio_data: Input audio data
        target_level: Target normalization level (0.0 to 1.0)
        
    Returns:
        Normalized audio data
    """
    if audio_data is None or len(audio_data) == 0:
        return audio_data
    
    max_val = np.max(np.abs(audio_data))
    if max_val == 0:
        return audio_data
    
    return audio_data * (target_level / max_val)

def resample_audio(audio_data: np.ndarray, original_rate: int, target_rate: int) -> np.ndarray:
    """
    Resample audio data to a different sample rate.
    
    Args:
        audio_data: Input audio data
        original_rate: Original sample rate
        target_rate: Target sample rate
        
    Returns:
        Resampled audio data
    """
    if original_rate == target_rate:
        return audio_data
    
    # Simple linear interpolation resampling
    # For production use, consider using librosa or scipy.signal.resample
    ratio = target_rate / original_rate
    new_length = int(len(audio_data) * ratio)
    
    if new_length == 0:
        return np.array([])
    
    # Create new time indices
    old_indices = np.linspace(0, len(audio_data) - 1, len(audio_data))
    new_indices = np.linspace(0, len(audio_data) - 1, new_length)
    
    # Interpolate
    resampled = np.interp(new_indices, old_indices, audio_data)
    
    return resampled

def apply_fade(audio_data: np.ndarray, fade_in_duration: float = 0.0, 
               fade_out_duration: float = 0.0, sample_rate: int = 44100) -> np.ndarray:
    """
    Apply fade in and fade out to audio data.
    
    Args:
        audio_data: Input audio data
        fade_in_duration: Fade in duration in seconds
        fade_out_duration: Fade out duration in seconds
        sample_rate: Sample rate of the audio
        
    Returns:
        Audio data with fades applied
    """
    if audio_data is None or len(audio_data) == 0:
        return audio_data
    
    result = audio_data.copy()
    
    # Apply fade in
    if fade_in_duration > 0:
        fade_in_samples = int(fade_in_duration * sample_rate)
        fade_in_samples = min(fade_in_samples, len(result))
        
        if fade_in_samples > 0:
            fade_curve = np.linspace(0, 1, fade_in_samples)
            result[:fade_in_samples] *= fade_curve
    
    # Apply fade out
    if fade_out_duration > 0:
        fade_out_samples = int(fade_out_duration * sample_rate)
        fade_out_samples = min(fade_out_samples, len(result))
        
        if fade_out_samples > 0:
            fade_curve = np.linspace(1, 0, fade_out_samples)
            result[-fade_out_samples:] *= fade_curve
    
    return result

def mix_audio_tracks(audio_tracks: List[np.ndarray], weights: Optional[List[float]] = None) -> np.ndarray:
    """
    Mix multiple audio tracks together.
    
    Args:
        audio_tracks: List of audio tracks to mix
        weights: Optional weights for each track
        
    Returns:
        Mixed audio data
    """
    if not audio_tracks:
        return np.array([])
    
    # Find the maximum length
    max_length = max(len(track) for track in audio_tracks if track is not None)
    
    if max_length == 0:
        return np.array([])
    
    # Initialize result
    mixed = np.zeros(max_length)
    
    # Set default weights if not provided
    if weights is None:
        weights = [1.0] * len(audio_tracks)
    
    # Mix tracks
    for track, weight in zip(audio_tracks, weights):
        if track is not None and len(track) > 0:
            track_length = min(len(track), max_length)
            mixed[:track_length] += track[:track_length] * weight
    
    return mixed
