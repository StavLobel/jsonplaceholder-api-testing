"""
Test data loader utility for loading JSON test data files.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any


class TestDataLoader:
    """Utility class for loading test data from JSON files."""
    
    def __init__(self):
        """Initialize the test data loader with the testdata directory path."""
        self.testdata_dir = Path(__file__).parent
    
    def load_data(self, filename: str) -> Dict[str, Any]:
        """
        Load test data from a JSON file.
        
        Args:
            filename (str): Name of the JSON file (with or without .json extension)
            
        Returns:
            Dict[str, Any]: Loaded test data
            
        Raises:
            FileNotFoundError: If the specified file doesn't exist
            json.JSONDecodeError: If the file contains invalid JSON
        """
        if not filename.endswith('.json'):
            filename += '.json'
        
        file_path = self.testdata_dir / filename
        
        if not file_path.exists():
            raise FileNotFoundError(f"Test data file not found: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def get_posts_data(self) -> Dict[str, Any]:
        """Load posts test data."""
        return self.load_data('posts_data.json')
    
    def get_comments_data(self) -> Dict[str, Any]:
        """Load comments test data."""
        return self.load_data('comments_data.json')
    
    def get_users_data(self) -> Dict[str, Any]:
        """Load users test data."""
        return self.load_data('users_data.json')
    
    def get_albums_data(self) -> Dict[str, Any]:
        """Load albums test data."""
        return self.load_data('albums_data.json')
    
    def get_photos_data(self) -> Dict[str, Any]:
        """Load photos test data."""
        return self.load_data('photos_data.json')
    
    def get_todos_data(self) -> Dict[str, Any]:
        """Load todos test data."""
        return self.load_data('todos_data.json')
    
    def get_test_ids(self) -> Dict[str, Any]:
        """Load test IDs data."""
        return self.load_data('test_ids.json')


# Global instance for easy importing
test_data_loader = TestDataLoader()
