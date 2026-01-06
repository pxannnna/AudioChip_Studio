"""Configuration manager for saving/loading profiles."""

import json
from typing import Dict, Any
from pathlib import Path


class ConfigManager:
    """Manages saving and loading chip configuration profiles."""
    
    def __init__(self, config_dir: str = "configs"):
        """
        Initialize config manager.
        
        Args:
            config_dir: Directory for configuration files
        """
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(exist_ok=True)
    
    def save_profile(self, profile_name: str, chip_registers: Dict[int, int], 
                     audio_params: Dict[str, Any]) -> bool:
        """
        Save configuration profile to file.
        
        Args:
            profile_name: Name of the profile
            chip_registers: Dictionary of register addresses to values
            audio_params: Dictionary of audio parameters
            
        Returns:
            True if successful
        """
        profile = {
            "name": profile_name,
            "registers": {hex(addr): val for addr, val in chip_registers.items()},
            "audio_parameters": audio_params,
        }
        
        profile_path = self.config_dir / f"{profile_name}.json"
        
        try:
            with open(profile_path, 'w') as f:
                json.dump(profile, f, indent=2)
            return True
        except Exception:
            return False
    
    def load_profile(self, profile_name: str) -> Dict[str, Any]:
        """
        Load configuration profile from file.
        
        Args:
            profile_name: Name of the profile
            
        Returns:
            Dictionary containing profile data
        """
        profile_path = self.config_dir / f"{profile_name}.json"
        
        try:
            with open(profile_path, 'r') as f:
                profile = json.load(f)
            return profile
        except Exception:
            return {}
    
    def list_profiles(self) -> list:
        """
        List available profiles.
        
        Returns:
            List of profile names
        """
        profiles = []
        for profile_file in self.config_dir.glob("*.json"):
            profiles.append(profile_file.stem)
        return profiles

