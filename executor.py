"""
Executor Module
Executes intents and performs actions
"""

import subprocess
import os
import webbrowser
from datetime import datetime
from config import APP_PATHS, DEBUG, TIME_ZONE

class Executor:
    def __init__(self):
        """Initialize the executor"""
        if DEBUG:
            print("⚙️ Executor initialized")
    
    def execute(self, intent):
        """
        Execute an intent and return result
        
        Args:
            intent (dict): Dictionary with 'intent' and 'entity' keys
            
        Returns:
            dict: Dictionary with 'message' and optionally 'action' keys
        """
        intent_type = intent.get("intent")
        entity = intent.get("entity")
        
        if intent_type == "open_app":
            return self._open_app(entity)
        elif intent_type == "close_app":
            return self._close_app(entity)
        elif intent_type == "time":
            return self._get_time()
        elif intent_type == "date":
            return self._get_date()
        elif intent_type == "greeting":
            return {
                "message": "Hello! How are you? You can ask me to open apps or tell you the time and date.",
                "action": None
            }
        elif intent_type == "thanks":
            return {
                "message": "You're welcome! Happy to help.",
                "action": None
            }
        elif intent_type == "exit":
            return {
                "message": "Goodbye! Have a great day!",
                "action": "exit"
            }
        # Chitchat / small-talk responses
        elif intent_type == "chitchat_how_are_you":
            return {
                "message": "I am just code, but I’m feeling great! Aap kaise ho? How are you?",
                "action": None
            }
        elif intent_type == "chitchat_who_are_you":
            return {
                "message": "I am your simple voice assistant. I can listen, talk back, open some apps, and tell you time and date.",
                "action": None
            }
        elif intent_type == "chitchat_capabilities":
            return {
                "message": "Right now I can open a few applications, open ChatGPT or YouTube in browser, and tell you the current time and date. I’m still learning!",
                "action": None
            }
        elif intent_type == "chitchat_joke":
            return {
                "message": "Here is a small joke: Computer ka favourite snack kya hai? Micro-chips!",
                "action": None
            }
        else:
            return {
                "message": "Sorry, I didn’t fully understand that. Right now I can open apps, tell time and date, and do simple chitchat.",
                "action": None
            }
    
    def _open_app(self, app_name):
        """Open an application"""
        if not app_name:
            return {
                "message": "Which application would you like to open?",
                "action": None
            }
        
        app_name_lower = app_name.lower()
        
        # Map app names to URLs or executable paths
        if app_name_lower == "chatgpt":
            try:
                webbrowser.open("https://chatgpt.com")
                return {
                    "message": f"Opening ChatGPT in your browser.",
                    "action": None
                }
            except Exception as e:
                return {
                    "message": f"Sorry, I couldn't open ChatGPT. Error: {str(e)}",
                    "action": None
                }
        
        elif app_name_lower == "youtube":
            try:
                webbrowser.open("https://youtube.com")
                return {
                    "message": "Opening YouTube in your browser.",
                    "action": None
                }
            except Exception as e:
                return {
                    "message": f"Sorry, I couldn't open YouTube. Error: {str(e)}",
                    "action": None
                }
        
        elif app_name_lower == "brave":
            try:
                # Try to open Brave browser
                brave_paths = [
                    r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
                    r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe",
                ]
                for path in brave_paths:
                    if os.path.exists(path):
                        subprocess.Popen([path])
                        return {
                            "message": "Opening Brave browser.",
                            "action": None
                        }
                # If Brave not found, try to open with default browser
                webbrowser.open("https://www.google.com")
                return {
                    "message": "Opening browser.",
                    "action": None
                }
            except Exception as e:
                return {
                    "message": f"Sorry, I couldn't open Brave. Error: {str(e)}",
                    "action": None
                }
        
        elif app_name_lower == "calculator":
            try:
                calc_path = APP_PATHS.get("calculator", r"C:\Windows\System32\calc.exe")
                subprocess.Popen([calc_path])
                return {
                    "message": "Opening Calculator.",
                    "action": None
                }
            except Exception as e:
                return {
                    "message": f"Sorry, I couldn't open Calculator. Error: {str(e)}",
                    "action": None
                }
        
        elif app_name_lower == "notepad":
            try:
                notepad_path = APP_PATHS.get("notepad", r"C:\Windows\System32\notepad.exe")
                subprocess.Popen([notepad_path])
                return {
                    "message": "Opening Notepad.",
                    "action": None
                }
            except Exception as e:
                return {
                    "message": f"Sorry, I couldn't open Notepad. Error: {str(e)}",
                    "action": None
                }
        
        elif app_name_lower == "chrome":
            try:
                chrome_path = APP_PATHS.get("chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
                if os.path.exists(chrome_path):
                    subprocess.Popen([chrome_path])
                    return {
                        "message": "Opening Chrome browser.",
                        "action": None
                    }
                else:
                    webbrowser.open("https://www.google.com")
                    return {
                        "message": "Opening browser.",
                        "action": None
                    }
            except Exception as e:
                return {
                    "message": f"Sorry, I couldn't open Chrome. Error: {str(e)}",
                    "action": None
                }
        
        else:
            return {
                "message": f"I don't know how to open {app_name}. Please try another application.",
                "action": None
            }
    
    def _close_app(self, app_name):
        """Close an application (placeholder implementation)"""
        return {
            "message": f"Closing {app_name}. (Note: This feature is not fully implemented yet.)",
            "action": None
        }
    
    def _get_time(self):
        """Get current time"""
        try:
            now = datetime.now()
            time_str = now.strftime("%I:%M %p")
            return {
                "message": f"The current time is {time_str}.",
                "action": None
            }
        except Exception as e:
            return {
                "message": f"Sorry, I couldn't get the time. Error: {str(e)}",
                "action": None
            }
    
    def _get_date(self):
        """Get current date"""
        try:
            now = datetime.now()
            date_str = now.strftime("%A, %B %d, %Y")
            return {
                "message": f"Today is {date_str}.",
                "action": None
            }
        except Exception as e:
            return {
                "message": f"Sorry, I couldn't get the date. Error: {str(e)}",
                "action": None
            }

if __name__ == "__main__":
    # Test the executor
    print("Testing Executor...")
    executor = Executor()
    
    test_intents = [
        {"intent": "open_app", "entity": "calculator"},
        {"intent": "open_app", "entity": "chatgpt"},
        {"intent": "time", "entity": None},
        {"intent": "date", "entity": None},
        {"intent": "greeting", "entity": None},
    ]
    
    for intent in test_intents:
        print(f"\nExecuting intent: {intent}")
        result = executor.execute(intent)
        print(f"Result: {result}")

