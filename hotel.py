from tkinter import *
from PIL import Image, ImageTk
from customer import Cust_Win
from room import Roombooking
from details import DetailsRoom
from report import ReportWindow
import pymysql
import random
import re
from datetime import datetime, timedelta

# ─── Enhanced Chatbot Class ────────────────────────────────────────────────────

class HotelChatbot:
    def __init__(self, db_connection=None):
        self.db_connection = db_connection
        self.context = {
            "current_room": None,
            "checkin_date": None,
            "checkout_date": None
        }
        
        # Room information database
        self.room_types = {
            "single": {"price": 120, "description": "Cozy single room with basic amenities"},
            "double": {"price": 240, "description": "Spacious double room with king-size bed"},
            "luxury": {"price": 600, "description": "Premium suite with all luxury amenities"}
        }
        
        self.responses = {
            "greeting": [
                "Hello! Welcome to our hotel. How can I assist you today?",
                "Hi there! How may I help you with your hotel needs?"
            ],
            "room_info": [
                "We have {room_list}. Which one would you like to know more about?",
                "Our rooms include {room_list}. Need details on any specific type?"
            ],
            "specific_room": [
                "Our {room_type} room costs ${price}/night. {description}",
                "The {room_type} room is priced at ${price} per night. {description}"
            ],
            "availability": [
                "I can check availability for {room_type} rooms from {checkin} to {checkout}.",
                "Let me look up {room_type} room availability between {checkin} and {checkout}."
            ],
            "booking_start": [
                "Great! Let's book a {room_type} room. When would you like to check in? (DD/MM/YYYY)",
                "I can help book a {room_type} room. What's your check-in date? (DD/MM/YYYY)"
            ],
            "booking_checkout": [
                "When will you be checking out? (DD/MM/YYYY)",
                "What's your checkout date? (DD/MM/YYYY)"
            ],
            "booking_confirm": [
                "Should I book the {room_type} room from {checkin} to {checkout} for ${total_price}?",
                "Confirm booking: {room_type} room, {checkin} to {checkout}, total ${total_price}?"
            ],
            "booking_complete": [
                "Your booking is confirmed! Enjoy your stay in our {room_type} room.",
                "Booking complete! We look forward to hosting you in our {room_type} room."
            ],
            "goodbye": [
                "Thank you for chatting with us! Have a great day!",
                "We hope to see you soon at our hotel. Goodbye!"
            ],
            "default": [
                "I'm here to help with room information, prices, and bookings. What would you like to know?",
                "You can ask me about our rooms, prices, or make a booking."
            ],
            "clarify": [
                "Could you please clarify?",
                "I didn't quite catch that. Could you rephrase?"
            ]
        }

    def get_response(self, message):
        msg = message.lower().strip()
        
        # Check for greetings
        if any(w in msg for w in ["hi", "hello", "hey"]):
            return random.choice(self.responses["greeting"])
            
        # Check for goodbye
        if any(w in msg for w in ["bye", "goodbye", "thanks"]):
            return random.choice(self.responses["goodbye"])
            
        # Check if user is asking about room types
        if any(w in msg for w in ["room", "type", "kind", "category", "rooms"]):
            room_list = ", ".join([f"{rt.capitalize()} (${self.room_types[rt]['price']}/night)" 
                                 for rt in self.room_types])
            return random.choice(self.responses["room_info"]).format(room_list=room_list)
            
        # Check if user is asking about a specific room type
        for room_type in self.room_types:
            if room_type in msg:
                self.context["current_room"] = room_type
                room_data = self.room_types[room_type]
                return random.choice(self.responses["specific_room"]).format(
                    room_type=room_type,
                    price=room_data["price"],
                    description=room_data["description"]
                )
                
        # Check for price inquiries
        if any(w in msg for w in ["price", "cost", "how much"]):
            if self.context["current_room"]:
                room_data = self.room_types[self.context["current_room"]]
                return f"The {self.context['current_room']} room costs ${room_data['price']} per night."
            else:
                return "Which room type would you like to know the price for? We have Single, Double, and Luxury."
                
        # Check for booking requests
        if any(w in msg for w in ["book", "reserve", "reservation", "booking"]):
            if not self.context["current_room"]:
                return "Which room would you like to book? We have Single, Double, and Luxury."
            return random.choice(self.responses["booking_start"]).format(
                room_type=self.context["current_room"])
                
        # Check for dates (check-in/check-out)
        date_pattern = r"(\d{1,2})[/-](\d{1,2})[/-](\d{2,4})"
        dates = re.findall(date_pattern, msg)
        
        if dates:
            try:
                date = datetime.strptime(f"{dates[0][0]}/{dates[0][1]}/{dates[0][2]}", "%d/%m/%Y")
                
                if not self.context["checkin_date"]:
                    self.context["checkin_date"] = date
                    return random.choice(self.responses["booking_checkout"])
                else:
                    self.context["checkout_date"] = date
                    
                    # Calculate total price
                    nights = (self.context["checkout_date"] - self.context["checkin_date"]).days
                    if nights <= 0:
                        return "Check-out date must be after check-in date. Please try again."
                        
                    room_price = self.room_types[self.context["current_room"]]["price"]
                    total_price = nights * room_price
                    
                    return random.choice(self.responses["booking_confirm"]).format(
                        room_type=self.context["current_room"],
                        checkin=self.context["checkin_date"].strftime("%d/%m/%Y"),
                        checkout=self.context["checkout_date"].strftime("%d/%m/%Y"),
                        total_price=total_price
                    )
                    
            except ValueError:
                return "Please provide dates in DD/MM/YYYY format."
                
        # Check for confirmation (yes/no)
        if any(w in msg for w in ["yes", "confirm", "correct", "book it"]):
            if all([self.context["current_room"], self.context["checkin_date"], self.context["checkout_date"]]):
                # Here you would normally save to database
                response = random.choice(self.responses["booking_complete"]).format(
                    room_type=self.context["current_room"]
                )
                # Reset context after booking
                self.context = {"current_room": None, "checkin_date": None, "checkout_date": None}
                return response
            else:
                return "I need more information to complete your booking."
                
        if any(w in msg for w in ["no", "cancel", "wrong"]):
            self.context = {"current_room": None, "checkin_date": None, "checkout_date": None}
            return "Okay, let's start over. How can I help you?"
            
        # Default response
        return random.choice(self.responses["default"])

# ─── Main Application ─────────────────────────────────────────────────────────

class HotelManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+0+0")

        # ——— Database & Chatbot
        self.db_connection = pymysql.connect(
            host="localhost", user="root", password="sajid123@", database="hotel_management_system"
        )
        self.chatbot = HotelChatbot(self.db_connection)

        # ——— Header Images
        img1 = Image.open(r"images\hotel2.png").resize((1550, 120), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        Label(self.root, image=self.photoimg1, bd=4, relief=RIDGE).place(x=0, y=0, width=1550, height=120)

        img2 = Image.open(r"images\hotellogo3.png").resize((230, 120), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        Label(self.root, image=self.photoimg2, bd=4, relief=RIDGE).place(x=0, y=0, width=230, height=120)

        # ——— Title
        Label(self.root, text="Hotel Management System", font=("times new roman", 28, "bold"),
              bg="black", fg="gold", bd=4, relief=RIDGE).place(x=0, y=120, width=1550, height=50)

        # ——— Main Frame
        main_frame = Frame(self.root, bd=4, relief=RIDGE)
        main_frame.place(x=0, y=170, width=1550, height=630)

        # ——— MENU + CHATBOT button
        Label(main_frame, text="MENU", font=("times new roman", 20, "bold"),
              bg="black", fg="gold", bd=4, relief=RIDGE).place(x=0, y=0, width=230, height=40)
        Button(main_frame, text="CHATBOT", command=self.open_chat_window,
               width=22, font=("times new roman", 13, "bold"),
               bg="black", fg="gold", bd=0, cursor="hand1").place(x=0, y=40, width=230, height=40)

        # ——— Other Menu Buttons
        btn_frame = Frame(main_frame, bd=4, relief=RIDGE)
        btn_frame.place(x=0, y=80, width=230, height=160)
        Button(btn_frame, text="CUSTOMER", command=self.cust_details, width=22,
               font=("times new roman", 13, "bold"), bg="black", fg="gold", bd=0, cursor="hand1")\
            .grid(row=0, column=0, pady=5)
        Button(btn_frame, text="ROOM", command=self.roombooking, width=22,
               font=("times new roman", 13, "bold"), bg="black", fg="gold", bd=0, cursor="hand1")\
            .grid(row=1, column=0, pady=5)
        Button(btn_frame, text="DETAILS", command=self.details, width=22,
               font=("times new roman", 13, "bold"), bg="black", fg="gold", bd=0, cursor="hand1")\
            .grid(row=2, column=0, pady=5)
        Button(btn_frame, text="REPORT", command=self.report, width=22,
               font=("times new roman", 13, "bold"), bg="black", fg="gold", bd=0, cursor="hand1")\
            .grid(row=3, column=0, pady=5)

        # ——— Side Images
        img4 = Image.open(r"images\hotel6.jpg").resize((230, 180), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        Label(main_frame, image=self.photoimg4, bd=4, relief=RIDGE)\
            .place(x=0, y=240, width=230, height=180)
        img5 = Image.open(r"images\hotel8.jpg").resize((230, 180), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)
        Label(main_frame, image=self.photoimg5, bd=4, relief=RIDGE)\
            .place(x=0, y=420, width=230, height=180)

        # ——— Main Content Image
        img3 = Image.open(r"images\hotel4.jpg").resize((1310, 590), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        Label(main_frame, image=self.photoimg3, bd=4, relief=RIDGE)\
            .place(x=230, y=0, width=1310, height=590)

    # ─── Chat Window as Toplevel ────────────────────────────────────────────────

    def open_chat_window(self):
        # if already open, bring to front
        if hasattr(self, 'chat_win') and self.chat_win.winfo_exists():
            self.chat_win.lift()
            return

        self.chat_win = Toplevel(self.root)
        self.chat_win.title("Hotel Chatbot")
        self.chat_win.geometry("400x600+200+100")

        # Chat display
        self.chat_display = Text(self.chat_win, wrap=WORD, state='disabled',
                                 font=("Arial", 12), bg="white", fg="black")
        self.chat_display.place(x=0, y=0, width=380, height=500)

        scrollbar = Scrollbar(self.chat_win, command=self.chat_display.yview)
        scrollbar.place(x=380, y=0, height=500)
        self.chat_display.config(yscrollcommand=scrollbar.set)

        # User input
        self.user_input = Entry(self.chat_win, font=("Arial", 12))
        self.user_input.place(x=0, y=505, width=300, height=30)
        self.user_input.bind("<Return>", self.send_message)

        self.send_btn = Button(self.chat_win, text="Send", command=self.send_message,
                               font=("Arial", 10), bg="black", fg="gold")
        self.send_btn.place(x=305, y=505, width=85, height=30)

        # initial greeting
        self.display_message("bot", "Hello! I'm your hotel assistant. How can I help you today?")

    def display_message(self, sender, message):
        self.chat_display.config(state='normal')
        tag = "bot" if sender=="bot" else "user"
        prefix = "HotelBot: " if sender=="bot" else "You: "
        color = "blue" if sender=="bot" else "green"
        self.chat_display.insert(END, prefix, (tag,))
        self.chat_display.tag_config(tag, foreground=color, font=("Arial", 12, "bold"))
        self.chat_display.insert(END, message + "\n\n")
        self.chat_display.config(state='disabled')
        self.chat_display.see(END)

    def send_message(self, event=None):
        msg = self.user_input.get().strip()
        if not msg:
            return
        self.display_message("user", msg)
        self.user_input.delete(0, END)
        reply = self.chatbot.get_response(msg)
        self.display_message("bot", reply)

    # ─── Other windows ──────────────────────────────────────────────────────────

    def cust_details(self):
        w = Toplevel(self.root)
        Cust_Win(w)

    def roombooking(self):
        w = Toplevel(self.root)
        Roombooking(w)

    def details(self):
        w = Toplevel(self.root)
        DetailsRoom(w)

    def report(self):
        w = Toplevel(self.root)
        ReportWindow(w)

if __name__ == "__main__":
    root = Tk()
    HotelManagementSystem(root)
    root.mainloop()