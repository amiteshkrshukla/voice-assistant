"""
Main Voice Assistant Application
Orchestrates all modules into a working voice assistant
"""

import sys
import io
import time
import random

# Fix Windows console encoding for emojis
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
from speech_to_text import SpeechToText
from intent_parser import IntentParser
from executor import Executor
from text_to_speech import TextToSpeech
from config import WAKE_WORDS, DEBUG
from conversation_manager import ConversationManager


class VoiceAssistant:
    def __init__(self):
        """Initialize all modules"""
        print("\n" + "="*50)
        print("🤖 AI VOICE ASSISTANT STARTING...")
        print("="*50 + "\n")
        
        # Initialize modules
        self.stt = SpeechToText()
        self.intent_parser = IntentParser()
        self.executor = Executor()
        self.tts = TextToSpeech()
        self.conversation = ConversationManager()
        
        self.is_active = False
        self.running = True
        self.conversation_mode = False
        
        print("\n✅ All systems initialized!\n")
    
    def start(self):
        """Start the voice assistant main loop"""
        greeting = f"{self.conversation.get_time_based_greeting()} {self.conversation.get_greeting()}"
        self.tts.speak(greeting)
        print("🎤 Say 'Hey AI' or 'Hello AI' to activate\n")
        print("💬 You can also just start talking naturally in conversation mode!\n")
        
        try:
            while self.running:
                if not self.is_active and not self.conversation_mode:
                    # Listen for wake word or natural start
                    self._listen_for_wake_word()
                else:
                    if not self.conversation_mode:
                        self.conversation_mode = True
                        self.tts.sak("Conversation mode activated. You can talk to me naturally!")
                    # Process natural conversation
                    self._handle_conversation()
        
        except KeyboardInterrupt:
            print("\n\n⚠️ Interrupted by user")
            self._shutdown()
        
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
            self._shutdown()
    
    def _listen_for_wake_word(self):
        """Listen for the wake word or natural start"""
        print("🔍 Listening for wake word or natural start...")
        text = self.stt.listen()
        
        if text:
            text_lower = text.lower()
            # Check for wake words
            if any(wake_word in text_lower for wake_word in WAKE_WORDS):
                self.is_active = True
                self.tts.speak("Yes? How can I help you?")
                print("\n🎤 Wake word detected! You can speak now.\n")
            # Check for natural conversation start
            elif any(word in text_lower for word in ['hi', 'hello', 'hey']):
                self.is_active = True
                self.conversation_mode = True
                response = self.conversation.process_message(text)
                self.tts.speak(response)
                print("\n💬 Conversation mode activated!\n")
    
    def _handle_conversation(self):
        """Handle natural conversation with the user"""
        print("🎤 Listening... (say 'goodbye' to end conversation)")
        user_input = self.stt.listen()
        
        if not user_input:
            self.tts.speak("I didn't catch that. Could you please repeat?")
            return
            
        print(f"You: {user_input}")
        
        # Check for exit command
        if any(word in user_input.lower() for word in ['goodbye', 'bye', 'see you', 'exit']):
            farewell = random.choice([
                "Goodbye! It was nice talking to you!",
                "See you later! Have a great day!",
                "Bye! Don't hesitate to come back if you need anything else."
            ])
            self.tts.speak(farewell)
            self.is_active = False
            self.conversation_mode = False
            return
            
        # First try to process as a command
        intent = self.intent_parser.parse(user_input)
        if intent and intent.get('intent') != 'unknown':
            response = self.executor.execute(intent)
        else:
            # If not a command, use conversation manager
            response = self.conversation.process_message(user_input)
        
        # Speak the response
        if response:
            print(f"🤖 {response}")
            self.tts.speak(response)
            
            # If we're in conversation mode, keep it going
            self.is_active = True
        print("\n🎤 Ready for next wake word...\n")
    
    def _shutdown(self):
        """Graceful shutdown"""
        print("\n" + "="*50)
        print("🛑 SHUTTING DOWN VOICE ASSISTANT")
        print("="*50 + "\n")
        self.tts.speak("अलविदा। Goodbye!")
        time.sleep(1)


def print_help():
    """Print help information"""
    print("\n" + "="*50)
    print("📖 VOICE ASSISTANT HELP")
    print("="*50)
    print("\n🎯 How to use:")
    print("1. Say 'Hey AI' or 'Hello AI' to activate")
    print("2. Say your command when you hear the response")
    print("3. Wait for the action to complete")
    print("\n📝 Example commands:")
    print("  • Open Brave / Brave kholo")
    print("  • Open ChatGPT / ChatGPT kholo")
    print("  • Open Calculator / Calculator kholo")
    print("  • Open YouTube / YouTube kholo")
    print("  • Goodbye / Band karo (to exit)")
    print("\n⚙️ Commands are NOT case-sensitive")
    print("💡 You can mix Hindi and English!")
    print("="*50 + "\n")


def main():
    """Main entry point"""
    print_help()
    
    # Start assistant
    assistant = VoiceAssistant()
    assistant.start()


if __name__ == "__main__":
    main()
