"""User profile management for storing and retrieving speech analysis data."""
import json
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime
import config


class UserProfileManager:
    """Manages user speech profiles for personalized speech generation."""
    
    def __init__(self, profiles_dir: Path = None):
        """
        Initialize user profile manager.
        
        Args:
            profiles_dir: Directory to store user profiles (defaults to config.USER_PROFILES_DIR)
        """
        self.profiles_dir = profiles_dir or config.USER_PROFILES_DIR
        self.profiles_dir.mkdir(exist_ok=True)
    
    def _get_profile_path(self, username: str) -> Path:
        """
        Get the file path for a user's profile.
        
        Args:
            username: User's name
            
        Returns:
            Path: Path to user's profile file
        """
        # Sanitize username for filename
        safe_username = "".join(c for c in username if c.isalnum() or c in (' ', '_', '-')).strip()
        safe_username = safe_username.replace(' ', '_').lower()
        return self.profiles_dir / f"{safe_username}.json"
    
    def user_exists(self, username: str) -> bool:
        """
        Check if a user profile exists.
        
        Args:
            username: User's name
            
        Returns:
            bool: True if profile exists, False otherwise
        """
        profile_path = self._get_profile_path(username)
        return profile_path.exists()
    
    def save_profile(self, username: str, profile_data: Dict[str, Any]) -> Path:
        """
        Save a user's speech profile.
        
        Args:
            username: User's name
            profile_data: Dictionary containing profile information
            
        Returns:
            Path: Path to saved profile file
        """
        profile_path = self._get_profile_path(username)
        
        # Add metadata
        profile_data['username'] = username
        profile_data['last_updated'] = datetime.now().isoformat()
        
        # If profile exists, preserve history
        if profile_path.exists():
            existing_data = self.load_profile(username)
            if 'history' not in existing_data:
                existing_data['history'] = []
            
            # Add current profile to history (without the history field itself)
            current_profile = {k: v for k, v in existing_data.items() if k != 'history'}
            existing_data['history'].append(current_profile)
            
            # Update with new data
            profile_data['history'] = existing_data['history']
        
        # Save to file
        with open(profile_path, 'w') as f:
            json.dump(profile_data, f, indent=2)
        
        print(f"✅ Profile saved for user: {username}")
        return profile_path
    
    def load_profile(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Load a user's speech profile.
        
        Args:
            username: User's name
            
        Returns:
            Dict containing profile data, or None if not found
        """
        profile_path = self._get_profile_path(username)
        
        if not profile_path.exists():
            return None
        
        with open(profile_path, 'r') as f:
            profile_data = json.load(f)
        
        return profile_data
    
    def get_profile_summary(self, username: str) -> Optional[str]:
        """
        Get a human-readable summary of a user's profile.
        
        Args:
            username: User's name
            
        Returns:
            str: Profile summary, or None if not found
        """
        profile = self.load_profile(username)
        
        if not profile:
            return None
        
        summary = f"""
User Profile: {username}
{'=' * 50}
Last Updated: {profile.get('last_updated', 'Unknown')}
Speaking Rate: {profile.get('words_per_minute', 'N/A')} words/minute
Vocabulary Level: {profile.get('vocabulary_level', 'N/A')}
Average Sentence Length: {profile.get('avg_sentence_length', 'N/A')} words
Speech Style: {profile.get('speech_style', 'N/A')}
Pronunciation: {profile.get('pronunciation_accuracy', 'N/A')}
Fluency: {profile.get('fluency', 'N/A')}
{'=' * 50}
"""
        return summary.strip()
    
    def delete_profile(self, username: str) -> bool:
        """
        Delete a user's profile.
        
        Args:
            username: User's name
            
        Returns:
            bool: True if deleted, False if not found
        """
        profile_path = self._get_profile_path(username)
        
        if not profile_path.exists():
            return False
        
        profile_path.unlink()
        print(f"🗑️  Profile deleted for user: {username}")
        return True
    
    def list_all_users(self) -> list:
        """
        List all users with saved profiles.
        
        Returns:
            list: List of usernames
        """
        profile_files = self.profiles_dir.glob("*.json")
        usernames = []
        
        for pf in profile_files:
            try:
                with open(pf, 'r') as f:
                    data = json.load(f)
                    usernames.append(data.get('username', pf.stem))
            except:
                usernames.append(pf.stem)
        
        return sorted(usernames)
    
    def update_profile_field(self, username: str, field: str, value: Any) -> bool:
        """
        Update a specific field in a user's profile.
        
        Args:
            username: User's name
            field: Field name to update
            value: New value for the field
            
        Returns:
            bool: True if updated, False if user not found
        """
        profile = self.load_profile(username)
        
        if not profile:
            return False
        
        profile[field] = value
        self.save_profile(username, profile)
        return True
    
    def get_profile_for_speech_generation(self, username: str) -> Dict[str, Any]:
        """
        Get profile data formatted for speech generation.
        
        Args:
            username: User's name
            
        Returns:
            Dict containing relevant metrics for speech generation
        """
        profile = self.load_profile(username)
        
        if not profile:
            # Return default profile if user doesn't exist
            return {
                'words_per_minute': 150,
                'vocabulary_level': 'intermediate',
                'avg_sentence_length': 15,
                'speech_style': 'balanced'
            }
        
        return {
            'words_per_minute': profile.get('words_per_minute', 150),
            'vocabulary_level': profile.get('vocabulary_level', 'intermediate'),
            'avg_sentence_length': profile.get('avg_sentence_length', 15),
            'speech_style': profile.get('speech_style', 'balanced'),
            'pronunciation_accuracy': profile.get('pronunciation_accuracy', 'good'),
            'fluency': profile.get('fluency', 'fluent')
        }
