"""
Intent Parser Module
Parses user commands and extracts intent and entities
"""

import re
from config import COMMAND_PATTERNS, DEBUG

class IntentParser:
    def __init__(self):
        """Initialize the intent parser"""
        if DEBUG:
            print("🧠 IntentParser initialized")
    
    def parse(self, command_text):
        """
        Parse a command and extract intent and entity
        
        Args:
            command_text (str): The user's command text
            
        Returns:
            dict: Dictionary with 'intent' and 'entity' keys, or None if no intent found
        """
        if not command_text:
            return None
        
        command_lower = command_text.lower().strip()
        
        # Check for exit/goodbye commands
        if any(pattern in command_lower for pattern in COMMAND_PATTERNS.get("goodbye", [])):
            return {
                "intent": "exit",
                "entity": None,
                "original_text": command_text
            }
        
        # Check for open_app commands
        open_patterns = COMMAND_PATTERNS.get("open_app", [])
        for pattern in open_patterns:
            if pattern in command_lower:
                # Extract the app name
                entity = self._extract_entity(command_lower, pattern)
                if entity:
                    return {
                        "intent": "open_app",
                        "entity": entity,
                        "original_text": command_text
                    }
        
        # Check for close_app commands
        close_patterns = COMMAND_PATTERNS.get("close_app", [])
        for pattern in close_patterns:
            if pattern in command_lower:
                entity = self._extract_entity(command_lower, pattern)
                if entity:
                    return {
                        "intent": "close_app",
                        "entity": entity,
                        "original_text": command_text
                    }
        
        # Check for time commands
        if any(pattern in command_lower for pattern in COMMAND_PATTERNS.get("time", [])):
            return {
                "intent": "time",
                "entity": None,
                "original_text": command_text
            }
        
        # Check for date commands
        if any(pattern in command_lower for pattern in COMMAND_PATTERNS.get("date", [])):
            return {
                "intent": "date",
                "entity": None,
                "original_text": command_text
            }
        
        # Check for greeting commands
        if any(pattern in command_lower for pattern in COMMAND_PATTERNS.get("greeting", [])):
            return {
                "intent": "greeting",
                "entity": None,
                "original_text": command_text
            }
        
        # Check for thanks commands
        if any(pattern in command_lower for pattern in COMMAND_PATTERNS.get("thanks", [])):
            return {
                "intent": "thanks",
                "entity": None,
                "original_text": command_text
            }

        # Simple chitchat / small-talk patterns
        if "how are you" in command_lower:
            return {
                "intent": "chitchat_how_are_you",
                "entity": None,
                "original_text": command_text
            }

        if "who are you" in command_lower or "what are you" in command_lower:
            return {
                "intent": "chitchat_who_are_you",
                "entity": None,
                "original_text": command_text
            }

        if "what can you do" in command_lower or "help me" in command_lower or "how can you help" in command_lower:
            return {
                "intent": "chitchat_capabilities",
                "entity": None,
                "original_text": command_text
            }

        if "tell me a joke" in command_lower or "joke sunao" in command_lower:
            return {
                "intent": "chitchat_joke",
                "entity": None,
                "original_text": command_text
            }
        
        # If no intent found, return None
        if DEBUG:
            print(f"⚠️ No intent found for: {command_text}")
        return None
    
    def _extract_entity(self, command_text, pattern):
        """
        Extract entity (e.g., app name) from command text
        
        Args:
            command_text (str): The command text
            pattern (str): The pattern to look for (e.g., "open", "launch")
            
        Returns:
            str: The extracted entity, or None if not found
        """
        # Remove the pattern from the text
        text_after_pattern = command_text.replace(pattern, "", 1).strip()
        
        # Common app names and their variations
        app_mapping = {
            "brave": "brave",
            "chrome": "chrome",
            "chatgpt": "chatgpt",
            "calculator": "calculator",
            "calc": "calculator",
            "notepad": "notepad",
            "youtube": "youtube",
            "spotify": "spotify",
            "code": "code",
            "vscode": "code",
            "visual studio code": "code",
        }
        
        # Check if any app name is in the remaining text
        for key, value in app_mapping.items():
            if key in text_after_pattern:
                return value
        
        # If no mapping found, return the first word after the pattern
        words = text_after_pattern.split()
        if words:
            return words[0]
        
        return None

if __name__ == "__main__":
    # Test the intent parser
    print("Testing IntentParser...")
    parser = IntentParser()
    
    test_commands = [
        "open brave",
        "open calculator",
        "open chatgpt",
        "what time is it",
        "goodbye",
        "hello",
        "brave kholo",  # Hindi-English mix
        "chatgpt kholo"
    ]
    
    for cmd in test_commands:
        intent = parser.parse(cmd)
        print(f"\nCommand: {cmd}")
        print(f"Intent: {intent}")

