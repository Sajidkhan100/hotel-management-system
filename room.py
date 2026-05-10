from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import pymysql
from datetime import datetime
import random
import re


class Roombooking:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+9+150")

        # Room database with ranges
        self.room_ranges = {
            "Single": (101, 150),  # Single rooms 101-150
            "Double": (201, 245),  # Double rooms 201-245
            "Luxury": (301, 324)  # Luxury rooms 301-324
        }

        self.booked_rooms = set()

        # ============== Variables =============
        self.var_conatct = StringVar()
        self.var_checkin = StringVar()
        self.var_checkout = StringVar()
        self.var_roomtype = StringVar()
        self.var_roomavailable = StringVar()
        self.var_meal = StringVar()
        self.var_noofdays = StringVar()
        self.var_paidtax = StringVar()
        self.var_actualtotal = StringVar()
        self.var_total = StringVar()

        self.search_var = StringVar()
        self.txt_search = StringVar()

        # ======================= Title =====================
        lbl_title = Label(self.root, text="ROOMBOOKING", font=("times new roman", 18, "bold"), bg="black", fg="gold",
                          bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1280, height=50)

        # ======================== Logo ======================
        img2 = Image.open(r"C:\Users\DTech\Desktop\hotel management system\images\hotellogo3.png")
        img2 = img2.resize((100, 45), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=45)

        # =================== Label Frame ====================
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="RoomBooking Details",
                                    font=("times new roman", 12, "bold"), padx=2)
        labelframeleft.place(x=5, y=50, width=425, height=490)

        # =============== Labels and Entries ================
        # Customer Contact
        lbl_cust_contact = Label(labelframeleft, text="Customer Contact", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_cust_contact.grid(row=0, column=0, sticky=W)
        ent_cust_contact = ttk.Entry(labelframeleft, textvariable=self.var_conatct, font=("arial", 13, "bold"),
                                     width=18)
        ent_cust_contact.grid(row=0, column=1, sticky=W)

        # Fetch Data Button
        btnFetchData = Button(labelframeleft, command=self.Fetch_contact, text="Fetch Data", font=("arial", 8, "bold"),
                              bg="black", fg="gold", width=8)
        btnFetchData.place(x=330, y=4)

        # Check-in Date
        lbl_check_in_date = Label(labelframeleft, font=("arial", 12, "bold"), text="Check-in Date:", padx=2, pady=6)
        lbl_check_in_date.grid(row=1, column=0, sticky=W)
        txt_check_in_date = ttk.Entry(labelframeleft, textvariable=self.var_checkin, font=("arial", 13, "bold"),
                                      width=27)
        txt_check_in_date.grid(row=1, column=1)

        # Check-out Date
        lbl_check_out_date = Label(labelframeleft, font=("arial", 12, "bold"), text="Check-out Date:", padx=2, pady=6)
        lbl_check_out_date.grid(row=2, column=0, sticky=W)
        txt_check_out_date = ttk.Entry(labelframeleft, textvariable=self.var_checkout, font=("arial", 13, "bold"),
                                       width=27)
        txt_check_out_date.grid(row=2, column=1)

        # Room Type
        lbl_room_type = Label(labelframeleft, font=("arial", 12, "bold"), text="Room Type:", padx=2, pady=6)
        lbl_room_type.grid(row=3, column=0, sticky=W)
        combo_room_type = ttk.Combobox(labelframeleft, textvariable=self.var_roomtype, font=("arial", 12, "bold"),
                                       width=25, state="readonly")
        combo_room_type["value"] = ("Single", "Double", "Luxury")
        combo_room_type.current(0)
        combo_room_type.grid(row=3, column=1)

        # Available Room
        lblRoomAvailable = Label(labelframeleft, font=("arial", 12, "bold"), text="Available Room:", padx=2, pady=6)
        lblRoomAvailable.grid(row=4, column=0, sticky=W)
        txtRoomAvailable = ttk.Entry(labelframeleft, textvariable=self.var_roomavailable, font=("arial", 13, "bold"),
                                     width=27, state="readonly")
        txtRoomAvailable.grid(row=4, column=1)

        # Meal
        lblMeal = Label(labelframeleft, font=("arial", 12, "bold"), text="Meal:", padx=2, pady=6)
        lblMeal.grid(row=5, column=0, sticky=W)
        combo_meal = ttk.Combobox(labelframeleft, textvariable=self.var_meal, font=("arial", 12, "bold"), width=25,
                                  state="readonly")
        combo_meal["value"] = ("Breakfast", "Lunch", "Dinner", "Full Board")
        combo_meal.current(0)
        combo_meal.grid(row=5, column=1)

        # No of Days
        lblNoOfDays = Label(labelframeleft, font=("arial", 12, "bold"), text="No Of Days:", padx=2, pady=6)
        lblNoOfDays.grid(row=6, column=0, sticky=W)
        txtNoOfDays = ttk.Entry(labelframeleft, textvariable=self.var_noofdays, font=("arial", 13, "bold"), width=27,
                                state="readonly")
        txtNoOfDays.grid(row=6, column=1)

        # Paid Tax
        lblPaidTax = Label(labelframeleft, font=("arial", 12, "bold"), text="Paid Tax:", padx=2, pady=6)
        lblPaidTax.grid(row=7, column=0, sticky=W)
        txtPaidTax = ttk.Entry(labelframeleft, textvariable=self.var_paidtax, font=("arial", 13, "bold"), width=27,
                               state="readonly")
        txtPaidTax.grid(row=7, column=1)

        # Sub Total
        lblSubTotal = Label(labelframeleft, font=("arial", 12, "bold"), text="Sub Total:", padx=2, pady=6)
        lblSubTotal.grid(row=8, column=0, sticky=W)
        txtSubTotal = ttk.Entry(labelframeleft, textvariable=self.var_actualtotal, font=("arial", 13, "bold"), width=27,
                                state="readonly")
        txtSubTotal.grid(row=8, column=1)

        # Total Cost
        lblTotal = Label(labelframeleft, font=("arial", 12, "bold"), text="Total Cost:", padx=2, pady=6)
        lblTotal.grid(row=9, column=0, sticky=W)
        txtTotal = ttk.Entry(labelframeleft, textvariable=self.var_total, font=("arial", 13, "bold"), width=27,
                             state="readonly")
        txtTotal.grid(row=9, column=1)

        # ======================= Bill Button ===================
        btnBill = Button(labelframeleft, text="Bill", command=self.total, font=("arial", 11, "bold"), bg="black",
                         fg="gold", width=10)
        btnBill.grid(row=10, column=0, padx=1, sticky=W)

        # ======================= Buttons Frame ===================
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=385, width=412, height=40)
        Button(btn_frame, text="Add", command=self.add_data, font=("arial", 11, "bold"), bg="black", fg="gold",
               width=10).grid(row=0, column=0, padx=1)
        Button(btn_frame, text="Update", command=self.update, font=("arial", 11, "bold"), bg="black", fg="gold",
               width=10).grid(row=0, column=1, padx=1)
        Button(btn_frame, text="Delete", command=self.delete_data, font=("arial", 11, "bold"), bg="black", fg="gold",
               width=10).grid(row=0, column=2, padx=1)
        Button(btn_frame, text="Reset", command=self.reset_data, font=("arial", 11, "bold"), bg="black", fg="gold",
               width=10).grid(row=0, column=3, padx=1)

        # ================== Right Side Image ====================
        img3 = Image.open(r"C:\Users\DTech\Desktop\hotel management system\images\room.jpg")
        img3 = img3.resize((550, 300), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        lblimg = Label(self.root, image=self.photoimg3, bd=0, relief=RIDGE)
        lblimg.place(x=760, y=55, width=550, height=300)

        # ================ Table Frame ===============
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="View Details And Search System",
                                 font=("times new roman", 12, "bold"), padx=2)
        Table_Frame.place(x=435, y=280, width=860, height=260)

        Label(Table_Frame, text="Search By:", font=("arial", 12, "bold"), bg="red", fg="white").grid(row=0, column=0,
                                                                                                     sticky=W, padx=2)
        combo_Search = ttk.Combobox(Table_Frame, textvariable=self.search_var, font=("arial", 13, "bold"), width=24,
                                    state="readonly")
        combo_Search["value"] = ("Contact", "Room")
        combo_Search.current(0)
        combo_Search.grid(row=0, column=1)

        txtSearch = ttk.Entry(Table_Frame, textvariable=self.txt_search, font=("arial", 13, "bold"), width=24)
        txtSearch.grid(row=0, column=2, padx=2)

        Button(Table_Frame, text="Search", command=self.search_data, font=("arial", 11, "bold"), bg="black", fg="gold",
               width=10).grid(row=0, column=3, padx=1)
        Button(Table_Frame, text="Show All", command=self.fetch_data, font=("arial", 11, "bold"), bg="black", fg="gold",
               width=10).grid(row=0, column=4, padx=1)

        # ===================== Room Details Table =====================
        table_frame = Frame(Table_Frame, bd=2, relief=RIDGE)
        table_frame.place(x=0, y=40, width=850, height=190)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.room_table = ttk.Treeview(
            table_frame,
            columns=("contact", "checkin", "checkout", "roomtype", "roomavailable", "meal", "noOfDays", "paidTax",
                     "subTotal", "total"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading("contact", text="Contact")
        self.room_table.heading("checkin", text="Check-in")
        self.room_table.heading("checkout", text="Check-out")
        self.room_table.heading("roomtype", text="Room Type")
        self.room_table.heading("roomavailable", text="Room No")
        self.room_table.heading("meal", text="Meal")
        self.room_table.heading("noOfDays", text="No. of Days")
        self.room_table.heading("paidTax", text="Paid Tax")
        self.room_table.heading("subTotal", text="Sub Total")
        self.room_table.heading("total", text="Total")

        self.room_table["show"] = "headings"

        self.room_table.column("contact", width=100)
        self.room_table.column("checkin", width=100)
        self.room_table.column("checkout", width=100)
        self.room_table.column("roomtype", width=100)
        self.room_table.column("roomavailable", width=100)
        self.room_table.column("meal", width=100)
        self.room_table.column("noOfDays", width=100)
        self.room_table.column("paidTax", width=100)
        self.room_table.column("subTotal", width=100)
        self.room_table.column("total", width=100)

        self.room_table.pack(fill=BOTH, expand=1)
        self.room_table.bind("<ButtonRelease-1>", self.get_cursor)

        # Initialize traces for automatic updates
        self.var_checkin.trace_add("write", self.calculate_days)
        self.var_checkout.trace_add("write", self.calculate_days)
        self.var_roomtype.trace_add("write", self.update_available_rooms)

        self.fetch_data()
        self.load_booked_rooms()
        self.update_available_rooms()

    def clean_date(self, date_str):
        """Standardize date format to DD/MM/YYYY"""
        if not date_str:
            return ""

        # Remove all non-digit characters
        cleaned = re.sub(r'[^\d]', '', date_str)

        # Handle different length cases
        if len(cleaned) == 8:  # Full date without separators
            return f"{cleaned[:2]}/{cleaned[2:4]}/{cleaned[4:]}"
        elif len(cleaned) >= 6:  # At least day, month, and some year
            return f"{cleaned[:2]}/{cleaned[2:4]}/{cleaned[4:]}"
        else:
            return date_str  # Return original if can't parse

    def calculate_days(self, *args):
        try:
            in_date_str = self.clean_date(self.var_checkin.get())
            out_date_str = self.clean_date(self.var_checkout.get())

            if not in_date_str or not out_date_str:
                return

            # Try multiple date formats
            for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%m/%d/%Y", "%m-%d-%Y"):
                try:
                    in_date = datetime.strptime(in_date_str, fmt)
                    out_date = datetime.strptime(out_date_str, fmt)
                    break
                except ValueError:
                    continue
            else:
                return  # No valid format found

            days = (out_date - in_date).days
            if days > 0:
                self.var_noofdays.set(str(days))
            else:
                self.var_noofdays.set("0")
                messagebox.showerror("Error", "Check-out date must be after check-in date", parent=self.root)
        except Exception as e:
            print(f"Date calculation error: {e}")

    def load_booked_rooms(self):
        try:
            conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                   database="hotel_management_system")
            cursor = conn.cursor()
            cursor.execute("SELECT room_no FROM room")
            rows = cursor.fetchall()
            self.booked_rooms = {str(row[0]) for row in rows}
        except Exception as e:
            messagebox.showerror("Error", f"Error loading booked rooms: {str(e)}", parent=self.root)
        finally:
            if 'conn' in locals():
                conn.close()

    def update_available_rooms(self, *args):
        room_type = self.var_roomtype.get()
        if room_type:
            start, end = self.room_ranges[room_type]
            self.var_roomavailable.set(f"{room_type}: {start}-{end}")

    def get_available_room(self, room_type):
        """Find and return an available room number from the specified range"""
        start, end = self.room_ranges[room_type]
        available_rooms = []

        # Check all rooms in the range
        for room_num in range(start, end + 1):
            if str(room_num) not in self.booked_rooms:
                available_rooms.append(str(room_num))

        if not available_rooms:
            messagebox.showerror("Error", f"No available {room_type} rooms", parent=self.root)
            return None

        # Return a random available room
        return random.choice(available_rooms)

    def Fetch_contact(self):
        if self.var_conatct.get() == "":
            messagebox.showerror("Error", "Please enter Contact Number", parent=self.root)
        else:
            try:
                conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                       database="hotel_management_system")
                cursor = conn.cursor()
                query = "SELECT cust_name, gender, email, nationality, address FROM customer WHERE mobile=%s"
                value = (self.var_conatct.get(),)
                cursor.execute(query, value)
                row = cursor.fetchone()

                if not row:
                    messagebox.showerror("Error", "Customer not found", parent=self.root)
                    return

                # Display customer info
                showDataframe = Frame(self.root, bd=4, relief=RIDGE, padx=2)
                showDataframe.place(x=450, y=55, width=300, height=180)

                labels = ["Name:", "Gender:", "Email:", "Nationality:", "Address:"]
                for i, (label, value) in enumerate(zip(labels, row)):
                    Label(showDataframe, text=label, font=("arial", 12, "bold")).place(x=0, y=i * 30)
                    Label(showDataframe, text=value, font=("arial", 12, "bold")).place(x=90, y=i * 30)

            except Exception as e:
                messagebox.showerror("Error", f"Database Error: {str(e)}", parent=self.root)
            finally:
                if 'conn' in locals():
                    conn.close()

    def add_data(self):
        if self.var_conatct.get() == "" or self.var_checkin.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                # Get an available room
                room_type = self.var_roomtype.get()
                assigned_room = self.get_available_room(room_type)

                if not assigned_room:
                    return  # Error message already shown by get_available_room

                conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                       database="hotel_management_system")
                cursor = conn.cursor()

                # Check if booking exists
                cursor.execute("SELECT * FROM room WHERE contact=%s", (self.var_conatct.get(),))
                if cursor.fetchone():
                    if messagebox.askyesno("Confirm", "Customer already has booking. Update instead?",
                                           parent=self.root):
                        self.update()
                    return

                # Insert new booking
                query = """INSERT INTO room VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
                values = (
                    self.var_conatct.get(),
                    self.var_checkin.get(),
                    self.var_checkout.get(),
                    room_type,
                    assigned_room,
                    self.var_meal.get(),
                    self.var_noofdays.get(),
                    self.var_paidtax.get(),
                    self.var_actualtotal.get(),
                    self.var_total.get()
                )
                cursor.execute(query, values)
                conn.commit()
                self.booked_rooms.add(assigned_room)
                messagebox.showinfo("Success", f"Room {assigned_room} Booked", parent=self.root)
                self.fetch_data()
            except Exception as e:
                messagebox.showerror("Error", f"Database Error: {str(e)}", parent=self.root)
            finally:
                if 'conn' in locals():
                    conn.close()

    def fetch_data(self):
        try:
            conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                   database="hotel_management_system")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM room")
            rows = cursor.fetchall()

            self.room_table.delete(*self.room_table.get_children())
            for row in rows:
                self.room_table.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching data: {str(e)}", parent=self.root)
        finally:
            if 'conn' in locals():
                conn.close()

    def get_cursor(self, event):
        cursor_row = self.room_table.focus()
        content = self.room_table.item(cursor_row)
        row = content["values"]

        if row:
            self.var_conatct.set(row[0])
            self.var_checkin.set(row[1])
            self.var_checkout.set(row[2])
            self.var_roomtype.set(row[3])
            self.var_roomavailable.set(row[4])  # Shows the specific room number
            self.var_meal.set(row[5])
            self.var_noofdays.set(row[6])
            self.var_paidtax.set(row[7])
            self.var_actualtotal.set(row[8])
            self.var_total.set(row[9])

    def update(self):
        if self.var_conatct.get() == "":
            messagebox.showerror("Error", "Please select a booking to update", parent=self.root)
        else:
            try:
                conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                       database="hotel_management_system")
                cursor = conn.cursor()

                # First check if record exists
                cursor.execute("SELECT * FROM room WHERE contact=%s", (self.var_conatct.get(),))
                if not cursor.fetchone():
                    messagebox.showerror("Error", "No booking found for this contact", parent=self.root)
                    return

                # Get current room number from database before updating
                cursor.execute("SELECT room_no FROM room WHERE contact=%s", (self.var_conatct.get(),))
                old_room = cursor.fetchone()[0]

                # If room type changed, assign a new room from the new range
                if self.var_roomtype.get() != self.room_table.item(self.room_table.focus())['values'][3]:
                    new_room = self.get_available_room(self.var_roomtype.get())
                    if not new_room:
                        return
                else:
                    new_room = old_room

                query = """UPDATE room SET 
                          check_in=%s, check_out=%s, room_type=%s, room_no=%s, 
                          meal=%s, no_of_days=%s, paid_tax=%s, sub_total=%s, total_cost=%s
                          WHERE contact=%s"""
                values = (
                    self.var_checkin.get(),
                    self.var_checkout.get(),
                    self.var_roomtype.get(),
                    new_room,
                    self.var_meal.get(),
                    self.var_noofdays.get(),
                    self.var_paidtax.get(),
                    self.var_actualtotal.get(),
                    self.var_total.get(),
                    self.var_conatct.get()
                )
                cursor.execute(query, values)
                conn.commit()

                # Update booked rooms set
                if old_room != new_room:
                    self.booked_rooms.discard(str(old_room))
                    self.booked_rooms.add(str(new_room))

                messagebox.showinfo("Success", f"Booking updated to room {new_room}", parent=self.root)
                self.fetch_data()
            except Exception as e:
                messagebox.showerror("Error", f"Error updating: {str(e)}", parent=self.root)
            finally:
                if 'conn' in locals():
                    conn.close()

    def delete_data(self):
        if self.var_conatct.get() == "":
            messagebox.showerror("Error", "Please select a booking to delete", parent=self.root)
        else:
            if messagebox.askyesno("Confirm", "Delete this booking?", parent=self.root):
                try:
                    conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                           database="hotel_management_system")
                    cursor = conn.cursor()

                    # First get room number before deleting
                    cursor.execute("SELECT room_no FROM room WHERE contact=%s", (self.var_conatct.get(),))
                    room_no = cursor.fetchone()

                    if room_no:
                        room_no = str(room_no[0])
                        cursor.execute("DELETE FROM room WHERE contact=%s", (self.var_conatct.get(),))
                        conn.commit()
                        self.booked_rooms.discard(room_no)
                        messagebox.showinfo("Success", f"Booking for room {room_no} deleted", parent=self.root)
                        self.fetch_data()
                        self.reset_data()
                    else:
                        messagebox.showerror("Error", "No booking found for this contact", parent=self.root)
                except Exception as e:
                    messagebox.showerror("Error", f"Error deleting: {str(e)}", parent=self.root)
                finally:
                    if 'conn' in locals():
                        conn.close()

    def reset_data(self):
        self.var_conatct.set("")
        self.var_checkin.set("")
        self.var_checkout.set("")
        self.var_roomtype.set("Single")
        self.var_meal.set("Breakfast")
        self.var_noofdays.set("")
        self.var_paidtax.set("")
        self.var_actualtotal.set("")
        self.var_total.set("")
        self.update_available_rooms()

    def search_data(self):
        if self.txt_search.get() == "":
            messagebox.showerror("Error", "Enter search text", parent=self.root)
        else:
            try:
                conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                       database="hotel_management_system")
                cursor = conn.cursor()

                if self.search_var.get() == "Contact":
                    query = "SELECT * FROM room WHERE contact=%s"
                    value = (self.txt_search.get(),)
                else:
                    query = "SELECT * FROM room WHERE room_no LIKE %s"
                    value = ("%" + self.txt_search.get() + "%",)

                cursor.execute(query, value)
                rows = cursor.fetchall()

                self.room_table.delete(*self.room_table.get_children())
                for row in rows:
                    self.room_table.insert("", END, values=row)

                if not rows:
                    messagebox.showinfo("Info", "No records found", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Search error: {str(e)}", parent=self.root)
            finally:
                if 'conn' in locals():
                    conn.close()

    def total(self):
        try:
            in_date_str = self.clean_date(self.var_checkin.get())
            out_date_str = self.clean_date(self.var_checkout.get())

            if not in_date_str or not out_date_str:
                messagebox.showerror("Error", "Please enter both check-in and check-out dates", parent=self.root)
                return

            # Try multiple date formats
            for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%m/%d/%Y", "%m-%d-%Y"):
                try:
                    in_date = datetime.strptime(in_date_str, fmt)
                    out_date = datetime.strptime(out_date_str, fmt)
                    break
                except ValueError:
                    continue
            else:
                messagebox.showerror("Error", "Invalid date format (Use DD/MM/YYYY or DD-MM-YYYY)", parent=self.root)
                return

            if out_date <= in_date:
                messagebox.showerror("Error", "Check-out must be after Check-in", parent=self.root)
                return

            # Calculate days
            days = (out_date - in_date).days
            self.var_noofdays.set(str(days))

            # Calculate costs (in USD)
            room_rates = {
                "Single": 120,  # $120 per night
                "Double": 240,  # $240 per night
                "Luxury": 600  # $600 per night
            }

            meal_rates = {
                "Breakfast": 17,  # $17
                "Lunch": 27,  # $27
                "Dinner": 36,  # $36
                "Full Board": 75  # $75
            }

            room_cost = room_rates.get(self.var_roomtype.get(), 0)
            meal_cost = meal_rates.get(self.var_meal.get(), 0)
            subtotal = (room_cost + meal_cost) * days
            tax = subtotal * 0.10  # 10% tax
            total = subtotal + tax

            # Format with $ only
            self.var_actualtotal.set(f"${subtotal:.2f}")
            self.var_paidtax.set(f"${tax:.2f}")
            self.var_total.set(f"${total:.2f}")

        except Exception as e:
            messagebox.showerror("Error", f"Calculation error: {str(e)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Roombooking(root)
    root.mainloop()