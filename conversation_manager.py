"""
Enhanced Conversation Manager Module
Handles engaging, non-repetitive conversations with better context understanding
"""

import random
import re
from datetime import datetime
from collections import deque
from pathlib import Path
import json

class ConversationManager:
    def __init__(self):
        # Conversation context with memory of recent interactions
        self.conversation_context = {
            'user_name': None,
            'interests': set(),
            'recent_responses': deque(maxlen=5),  # Keep track of recent responses
            'conversation_history': [],
            'last_topic': None,
            'mood': 'neutral'
        }
        
        # Personality and interests
        self.personality = {
            'name': 'Aria',
            'traits': ['curious', 'helpful', 'friendly', 'knowledgeable'],
            'interests': ['technology', 'science', 'music', 'books', 'travel', 'cooking'],
            'favorite_topics': ['AI', 'space exploration', 'music', 'new technologies']
        }
        
        # Load conversation patterns
        self._load_conversation_patterns()
        
        # Response templates with variations
        self.responses = {
            'greetings': {
                'morning': [
                    "Good morning! Ready to tackle the day?",
                    "Rise and shine! What's on your mind this morning?",
                    "Morning! How can I assist you today?"
                ],
                'afternoon': [
                    "Good afternoon! How's your day going so far?",
                    "Afternoon! What can I help you with?",
                    "Hello there! How's your day been treating you?"
                ],
                'evening': [
                    "Good evening! How was your day?",
                    "Evening! What's on your mind?",
                    "Hi there! How's your evening going?"
                ],
                'night': [
                    "Up late? What can I help you with tonight?",
                    "Working late? How can I assist you?",
                    "Still going? What's keeping you up?"
                ]
            },
            'acknowledgments': [
                "I see what you mean about {topic}. {follow_up}",
                "Ah, {topic}. {follow_up}",
                "Interesting point about {topic}. {follow_up}",
                "I understand about {topic}. {follow_up}"
            ],
            'follow_ups': [
                "What else interests you about this?",
                "How does that make you feel?",
                "What's your perspective on that?",
                "Can you tell me more?",
                "What made you think of that?"
            ],
            'clarifications': [
                "I want to make sure I understand. Could you elaborate on {topic}?",
                "I'm curious to know more about {topic}. Could you explain further?",
                "That's an interesting point about {topic}. Could you tell me more?",
                "I'd love to hear more about {topic}."
            ]
        }
        
    def _load_conversation_patterns(self):
        """Load conversation patterns from a JSON file if available"""
        try:
            patterns_file = Path(__file__).parent / 'conversation_patterns.json'
            if patterns_file.exists():
                with open(patterns_file, 'r', encoding='utf-8') as f:
                    patterns = json.load(f)
                    self.responses.update(patterns)
        except Exception as e:
            print(f"Note: Couldn't load conversation patterns: {e}")
    
    def _get_time_based_greeting(self):
        """Get appropriate greeting based on time of day"""
        hour = datetime.now().hour
        if 5 <= hour < 12:
            return random.choice(self.responses['greetings']['morning'])
        elif 12 <= hour < 17:
            return random.choice(self.responses['greetings']['afternoon'])
        elif 17 <= hour < 22:
            return random.choice(self.responses['greetings']['evening'])
        return random.choice(self.responses['greetings']['night'])
    
    def _extract_entities(self, message):
        """Extract key information from the message"""
        entities = {
            'name': None,
            'interests': [],
            'question': '?' in message
        }
        
        # Check for name
        name_patterns = [
            r"my name is ([A-Za-z]+)",
            r"i'm ([A-Za-z]+)",
            r"i am ([A-Za-z]+)",
            r"call me ([A-Za-z]+)"
        ]
        
        for pattern in name_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                entities['name'] = match.group(1).strip()
                break
        
        # Check for interests
        for interest in self.personality['interests'] + self.personality['favorite_topics']:
            if re.search(rf"\b{re.escape(interest)}\b", message, re.IGNORECASE):
                entities['interests'].append(interest)
        
        return entities
    
    def _get_response_variation(self, response_type, context=None):
        """Get a non-repetitive response variation"""
        if response_type == 'greeting':
            response = self._get_time_based_greeting()
        else:
            template = random.choice(self.responses[response_type])
            
            if context and isinstance(template, str):
                # Fill in template variables
                response = template.format(**context)
            else:
                response = template
                
            # If we've used this response recently, try a different one
            if response in self.conversation_context['recent_responses']:
                return self._get_response_variation(response_type, context)
                
        self.conversation_context['recent_responses'].append(response)
        return response
    
    def process_message(self, message):
        """Process user message and generate a response"""
        if not message or not message.strip():
            return "I didn't catch that. Could you say that again?"
        
        # Update conversation history
        self.conversation_context['conversation_history'].append(('user', message))
        
        # Extract entities and update context
        entities = self._extract_entities(message)
        if entities['name'] and not self.conversation_context['user_name']:
            self.conversation_context['user_name'] = entities['name']
            return f"Nice to meet you, {entities['name']}! What would you like to talk about?"
        
        # Handle greetings
        if any(word in message.lower().split() for word in ['hi', 'hello', 'hey']):
            greeting = self._get_response_variation('greeting')
            if self.conversation_context['user_name']:
                return f"{greeting} How can I assist you today, {self.conversation_context['user_name']}?"
            return f"{greeting} What's your name?"
        
        # Handle questions
        if entities['question']:
            return self._handle_question(message)
            
        # Handle interests
        if entities['interests']:
            return self._handle_interests(entities['interests'])
        
        # Default response with context awareness
        return self._generate_contextual_response(message)
    
    def _handle_question(self, question):
        """Handle different types of questions"""
        question_lower = question.lower()
        
        if any(word in question_lower for word in ['how are you', 'how do you feel']):
            return random.choice([
                "I'm doing well, thank you for asking! How about yourself?",
                "I'm functioning at my best today! How can I assist you?",
                "I'm just code, but I'm happy to help! How about you?"
            ])
            
        if any(word in question_lower for word in ['what can you do', 'help me']):
            return ("I can help with answering questions, having conversations, and assisting with various tasks. "
                   "You can ask me about general knowledge, tell me about your day, or ask for help with something specific!")
        
        # If we don't have a specific response, generate a thoughtful one
        return self._generate_thoughtful_response(question)
    
    def _handle_interests(self, interests):
        """Respond to user's interests"""
        common_interests = [i for i in interests if i in self.personality['interests']]
        
        if common_interests:
            interest = random.choice(common_interests)
            return random.choice([
                f"I find {interest} fascinating too! What specifically interests you about it?",
                f"Ah, {interest}! That's one of my favorite topics. What would you like to know?",
                f"I love talking about {interest}! What's your take on it?"
            ])
        
        return "That's interesting! Tell me more about what you like about it."
    
    def _generate_thoughtful_response(self, message):
        """Generate a thoughtful response to keep the conversation going"""
        # Simple keyword-based response generation
        if any(word in message.lower() for word in ['think', 'thought', 'opinion']):
            return "That's an interesting perspective. What made you think of that?"
        
        if any(word in message.lower() for word in ['because', 'since', 'as']):
            return "I see. How does that make you feel?"
            
        return random.choice([
            "I'd love to hear more about that.",
            "That's fascinating. Could you elaborate?",
            "What's your take on that?",
            "How does that make you feel?",
            "What else is on your mind about this?"
        ])
    
    def _generate_contextual_response(self, message):
        """Generate a response based on conversation context"""
        # If we have recent conversation history, reference it
        if len(self.conversation_context['conversation_history']) > 1:
            last_user_msg = self.conversation_context['conversation_history'][-2][1]
            if len(last_user_msg.split()) > 3:  # If it's more than just a short phrase
                return random.choice([
                    f"Going back to what you said about {last_user_msg[:20]}..., what makes you bring that up?",
                    f"That's an interesting follow-up to {last_user_msg[:20]}... Tell me more.",
                    f"I see. How does that relate to {last_user_msg[:20]}...?"
                ])
        
        # Default to a general response
        return random.choice([
            "I see. What else would you like to discuss?",
            "That's interesting. What's on your mind?",
            "I understand. What else would you like to talk about?",
            "Fascinating. What else interests you?"
        ])

# Test the conversation manager
if __name__ == "__main__":
    print("🤖 Conversation Manager Test Mode")
    print("Type 'exit' to quit\n")
    
    assistant = ConversationManager()
    print(assistant._get_time_based_greeting())
    
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("🤖 Goodbye!")
                break
                
            response = assistant.process_message(user_input)
            print(f"🤖 {response}")
            
            # Add to conversation history
            assistant.conversation_context['conversation_history'].append(('assistant', response))
            
        except KeyboardInterrupt:
            print("\n🤖 Goodbye!")
            break
        except Exception as e:
            print(f"🤖 Oops, something went wrong: {str(e)}")
            break