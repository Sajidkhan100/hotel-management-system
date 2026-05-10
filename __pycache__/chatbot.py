import random
import re
from datetime import datetime

class HotelChatbot:
    def __init__(self, db_connection=None):
        self.db_connection = db_connection
        self.context = {}
        
        # Predefined responses
        self.responses = {
            "greeting": [
                "Hello! Welcome to our hotel. How can I assist you today?",
                "Hi there! How may I help you with your hotel needs?"
            ],
            "room_types": [
                "We have three room types: Single ($120/night), Double ($240/night), and Luxury ($600/night).",
                "Our rooms include Single, Double, and Luxury options with varying prices."
            ],
            "availability": [
                "Let me check room availability for you...",
                "I'll look up available rooms for your dates..."
            ],
            "booking": [
                "I can help you make a booking. What dates are you interested in?",
                "Let's book your stay. When would you like to check in?"
            ],
            "goodbye": [
                "Thank you for chatting with us! Have a great day!",
                "We hope to see you soon at our hotel. Goodbye!"
            ],
            "default": [
                "I'm sorry, I didn't understand that. Could you rephrase?",
                "I'm still learning. Could you ask about rooms, prices, or bookings?"
            ]
        }

    def get_response(self, message):
        message = message.lower().strip()
        
        # Check for greetings
        if any(word in message for word in ["hi", "hello", "hey"]):
            return random.choice(self.responses["greeting"])
            
        # Check for room types
        if any(word in message for word in ["room", "type", "kind", "category"]):
            return random.choice(self.responses["room_types"])
            
        # Check for availability
        if any(word in message for word in ["available", "vacancy", "free"]):
            return self.check_availability(message)
            
        # Check for booking
        if any(word in message for word in ["book", "reserve", "reservation"]):
            return random.choice(self.responses["booking"])
            
        # Check for goodbye
        if any(word in message for word in ["bye", "goodbye", "thanks"]):
            return random.choice(self.responses["goodbye"])
            
        # Default response
        return random.choice(self.responses["default"])

    def check_availability(self, message):
        # Extract dates from message
        date_pattern = r"(\d{1,2})[/-](\d{1,2})[/-](\d{2,4})"
        dates = re.findall(date_pattern, message)
        
        if len(dates) >= 2:
            try:
                checkin = datetime.strptime(f"{dates[0][0]}/{dates[0][1]}/{dates[0][2]}", "%d/%m/%Y")
                checkout = datetime.strptime(f"{dates[1][0]}/{dates[1][1]}/{dates[1][2]}", "%d/%m/%Y")
                
                # In a real implementation, you would query the database
                return (f"I found available rooms from {checkin.strftime('%d/%m/%Y')} to "
                       f"{checkout.strftime('%d/%m/%Y')}. Would you like to book one?")
            except:
                return "Sorry, I couldn't understand the dates. Please use DD/MM/YYYY format."
        
        return ("Please provide check-in and check-out dates (DD/MM/YYYY) so I can check availability.")