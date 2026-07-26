"""
Voice Assistant GUI Application
A user-friendly graphical interface for the voice assistant
"""

import sys
import io
import threading
import queue
from tkinter import *
from tkinter import ttk, scrolledtext, messagebox
from datetime import datetime

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from speech_to_text import SpeechToText
from intent_parser import IntentParser
from executor import Executor
from text_to_speech import TextToSpeech
from config import WAKE_WORDS, DEBUG


class VoiceAssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Assistant")
        self.root.geometry("800x700")
        self.root.configure(bg='#2b2b2b')
        
        # Initialize assistant components
        self.stt = SpeechToText()
        self.intent_parser = IntentParser()
        self.executor = Executor()
        self.tts = TextToSpeech()
        
        # State variables
        self.is_running = False
        self.is_active = False
        self.assistant_thread = None
        self.command_queue = queue.Queue()
        
        # Setup UI
        self.setup_ui()
        
        # Start processing queue
        self.process_queue()
        
        # Center window
        self.center_window()
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main container
        main_frame = Frame(self.root, bg='#2b2b2b', padx=20, pady=20)
        main_frame.pack(fill=BOTH, expand=True)
        
        # Title
        title_label = Label(
            main_frame,
            text="🤖 Voice Assistant",
            font=('Arial', 24, 'bold'),
            bg='#2b2b2b',
            fg='#ffffff'
        )
        title_label.pack(pady=(0, 20))
        
        # Status frame
        status_frame = Frame(main_frame, bg='#2b2b2b')
        status_frame.pack(fill=X, pady=(0, 20))
        
        # Status indicator
        self.status_indicator = Label(
            status_frame,
            text="●",
            font=('Arial', 30),
            bg='#2b2b2b',
            fg='#ff4444'
        )
        self.status_indicator.pack(side=LEFT, padx=(0, 15))
        
        # Status text
        self.status_label = Label(
            status_frame,
            text="Stopped",
            font=('Arial', 14),
            bg='#2b2b2b',
            fg='#ffffff'
        )
        self.status_label.pack(side=LEFT)
        
        # Control buttons frame
        button_frame = Frame(main_frame, bg='#2b2b2b')
        button_frame.pack(fill=X, pady=(0, 20))
        
        # Start/Stop button
        self.start_stop_btn = Button(
            button_frame,
            text="Start Assistant",
            font=('Arial', 12, 'bold'),
            bg='#4CAF50',
            fg='white',
            activebackground='#45a049',
            activeforeground='white',
            relief=FLAT,
            padx=30,
            pady=10,
            command=self.toggle_assistant,
            cursor='hand2'
        )
        self.start_stop_btn.pack(side=LEFT, padx=(0, 10))
        
        # Manual listen button
        self.listen_btn = Button(
            button_frame,
            text="Listen Now",
            font=('Arial', 12),
            bg='#2196F3',
            fg='white',
            activebackground='#0b7dda',
            activeforeground='white',
            relief=FLAT,
            padx=30,
            pady=10,
            command=self.manual_listen,
            cursor='hand2',
            state=DISABLED
        )
        self.listen_btn.pack(side=LEFT)
        
        # Wake words info
        wake_frame = Frame(main_frame, bg='#3b3b3b', relief=RAISED, borderwidth=1)
        wake_frame.pack(fill=X, pady=(0, 20))
        
        wake_label = Label(
            wake_frame,
            text="Wake Words: " + ", ".join([f'"{w}"' for w in WAKE_WORDS]),
            font=('Arial', 10),
            bg='#3b3b3b',
            fg='#cccccc',
            padx=15,
            pady=10
        )
        wake_label.pack()
        
        # Activity log
        log_label = Label(
            main_frame,
            text="Activity Log:",
            font=('Arial', 12, 'bold'),
            bg='#2b2b2b',
            fg='#ffffff',
            anchor='w'
        )
        log_label.pack(fill=X, pady=(0, 10))
        
        # Scrolled text for logs
        self.log_text = scrolledtext.ScrolledText(
            main_frame,
            height=15,
            font=('Consolas', 10),
            bg='#1e1e1e',
            fg='#ffffff',
            insertbackground='#ffffff',
            relief=FLAT,
            borderwidth=1,
            wrap=WORD
        )
        self.log_text.pack(fill=BOTH, expand=True)
        
        # Configure text tags for colors
        self.log_text.tag_config('success', foreground='#4CAF50')
        self.log_text.tag_config('error', foreground='#f44336')
        self.log_text.tag_config('info', foreground='#2196F3')
        self.log_text.tag_config('warning', foreground='#FF9800')
        self.log_text.tag_config('command', foreground='#FFC107')
        
        # Add welcome message
        self.add_log("Voice Assistant GUI Ready", "info")
        self.add_log(f"Wake words: {', '.join(WAKE_WORDS)}", "info")
        self.add_log("Click 'Start Assistant' to begin", "info")
    
    def add_log(self, message, tag='info'):
        """Add a message to the activity log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.insert(END, log_entry, tag)
        self.log_text.see(END)
        self.root.update_idletasks()
    
    def toggle_assistant(self):
        """Start or stop the assistant"""
        if not self.is_running:
            self.start_assistant()
        else:
            self.stop_assistant()
    
    def start_assistant(self):
        """Start the voice assistant"""
        self.is_running = True
        self.start_stop_btn.config(text="Stop Assistant", bg='#f44336', activebackground='#da190b')
        self.listen_btn.config(state=NORMAL)
        self.status_indicator.config(fg='#4CAF50')
        self.status_label.config(text="Running - Listening for wake words")
        
        self.add_log("Voice Assistant Started", "success")
        self.add_log(f"Listening for wake words: {', '.join(WAKE_WORDS)}", "info")
        
        # Start assistant thread
        self.assistant_thread = threading.Thread(target=self.assistant_loop, daemon=True)
        self.assistant_thread.start()
    
    def stop_assistant(self):
        """Stop the voice assistant"""
        self.is_running = False
        self.is_active = False
        self.start_stop_btn.config(text="Start Assistant", bg='#4CAF50', activebackground='#45a049')
        self.listen_btn.config(state=DISABLED)
        self.status_indicator.config(fg='#ff4444')
        self.status_label.config(text="Stopped")
        
        self.add_log("Voice Assistant Stopped", "warning")
    
    def manual_listen(self):
        """Manually trigger listening"""
        if self.is_running:
            self.command_queue.put(('manual_listen', None))
    
    def assistant_loop(self):
        """Main assistant loop running in separate thread"""
        if not self.is_active:
            self.add_log("Say a wake word to activate...", "info")
        
        try:
            while self.is_running:
                if not self.is_active:
                    # Listen for wake word
                    text = self.stt.listen_and_recognize()
                    
                    if text:
                        self.command_queue.put(('heard', text))
                        
                        if self._is_wake_word(text):
                            self.is_active = True
                            self.command_queue.put(('activated', None))
                            self.tts.speak("Yes, I'm listening.")
                else:
                    # Process command
                    command_text = self.stt.listen_and_recognize()
                    
                    if command_text:
                        self.command_queue.put(('command', command_text))
                        
                        # Parse intent
                        intent = self.intent_parser.parse(command_text)
                        
                        if intent:
                            result = self.executor.execute(intent)
                            self.command_queue.put(('result', result))
                            
                            # Speak result
                            self.tts.speak(result["message"])
                            
                            # Check if should exit
                            if result.get("action") == "exit":
                                self.command_queue.put(('exit', None))
                                break
                        else:
                            self.command_queue.put(('no_intent', command_text))
                            self.tts.speak("Sorry, I didn't understand.")
                        
                        self.is_active = False
                        self.command_queue.put(('deactivated', None))
                    else:
                        self.is_active = False
                        self.command_queue.put(('no_command', None))
        except Exception as e:
            self.command_queue.put(('error', str(e)))
    
    def process_queue(self):
        """Process messages from the assistant thread"""
        try:
            while True:
                msg_type, data = self.command_queue.get_nowait()
                
                if msg_type == 'heard':
                    self.add_log(f"Heard: {data}", "info")
                
                elif msg_type == 'activated':
                    self.status_label.config(text="ACTIVE - Listening for command")
                    self.status_indicator.config(fg='#FFC107')
                    self.add_log("✨ ACTIVATED! Listening for command...", "success")
                
                elif msg_type == 'command':
                    self.add_log(f"💭 Processing: {data}", "command")
                
                elif msg_type == 'result':
                    self.add_log(f"✅ {data['message']}", "success")
                
                elif msg_type == 'no_intent':
                    self.add_log(f"❓ Could not understand: {data}", "warning")
                
                elif msg_type == 'no_command':
                    self.add_log("❓ No command received", "warning")
                
                elif msg_type == 'deactivated':
                    self.status_label.config(text="Running - Listening for wake words")
                    self.status_indicator.config(fg='#4CAF50')
                    self.add_log("Ready for next wake word...", "info")
                
                elif msg_type == 'error':
                    self.add_log(f"❌ Error: {data}", "error")
                    messagebox.showerror("Error", f"An error occurred: {data}")
                
                elif msg_type == 'exit':
                    self.add_log("👋 Assistant exiting...", "warning")
                    self.stop_assistant()
                
                elif msg_type == 'manual_listen':
                    if not self.is_active:
                        self.is_active = True
                        self.command_queue.put(('activated', None))
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(100, self.process_queue)
    
    def _is_wake_word(self, text):
        """Check if text contains wake word"""
        text_lower = text.lower()
        for wake_word in WAKE_WORDS:
            if wake_word in text_lower:
                return True
        return False


def main():
    """Main entry point"""
    root = Tk()
    app = VoiceAssistantGUI(root)
    
    # Handle window close
    def on_closing():
        if app.is_running:
            app.stop_assistant()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()

