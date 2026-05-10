from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import pymysql
from datetime import datetime
import re

class DetailsRoom:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+9+150")

        # Database connection
        self.conn = pymysql.connect(
            host="localhost",
            user="root",
            password="sajid123@",
            database="hotel_management_system"
        )
        self.cursor = self.conn.cursor()

        # Room number validation patterns
        self.room_patterns = {
            "Single": r'^10[1-9]$|^1[1-4][0-9]$|^150$',  # 101-150
            "Double": r'^20[1-9]$|^2[1-3][0-9]$|^24[0-5]$',  # 201-245
            "Luxury": r'^30[1-9]$|^3[1-2][0-9]$|^324$'  # 301-324
        }

        # Create table if not exists
        self.create_table()

        # GUI Setup
        self.setup_gui()
        self.fetch_data()

    def create_table(self):
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS room_details (
                    Floor VARCHAR(10) NOT NULL,
                    RoomNo VARCHAR(10) NOT NULL PRIMARY KEY,
                    RoomType VARCHAR(20) NOT NULL
                )
            """)
            self.conn.commit()
        except Exception as e:
            messagebox.showerror("Error", f"Error creating table: {str(e)}", parent=self.root)

    def setup_gui(self):
        # ======================= Title =====================
        lbl_title = Label(self.root, text="ROOM MANAGEMENT", font=("times new roman", 18, "bold"), 
                         bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1280, height=50)

        # ======================== Logo ======================
        img2 = Image.open(r"C:\Users\DTech\Desktop\hotel management system\images\hotellogo3.png")
        img2 = img2.resize((100, 45), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=45)

        # =================== Label Frame ====================
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Room Details", 
                                  font=("times new roman", 12, "bold"), padx=2)
        labelframeleft.place(x=5, y=50, width=540, height=350)

        # Variables
        self.var_floor = StringVar()
        self.var_roomno = StringVar()
        self.var_roomtype = StringVar(value="Single")
        self.search_var = StringVar(value="Room No")
        self.txt_search = StringVar()

        # Floor
        lbl_floor = Label(labelframeleft, text="Floor", font=("arial", 12, "bold"), 
                         padx=2, pady=6, width=8)
        lbl_floor.grid(row=0, column=0, sticky=W)
        ent_floor = ttk.Entry(labelframeleft, textvariable=self.var_floor, 
                             font=("arial", 13, "bold"), width=20)
        ent_floor.grid(row=0, column=1, sticky=W)

        # Room No
        lbl_RoomNo = Label(labelframeleft, text="Room No", font=("arial", 12, "bold"), 
                          padx=2, pady=6)
        lbl_RoomNo.grid(row=1, column=0, sticky=W, padx=20)
        enty_RoomNo = ttk.Entry(labelframeleft, textvariable=self.var_roomno, 
                               font=("arial", 13, "bold"), width=20)
        enty_RoomNo.grid(row=1, column=1, sticky=W)

        # Room Type Combobox with trace
        combo_RoomType = ttk.Combobox(labelframeleft, textvariable=self.var_roomtype, 
                                    font=("arial", 13, "bold"), width=18, state="readonly")
        combo_RoomType["values"] = ("Single", "Double", "Luxury")
        combo_RoomType.grid(row=2, column=1, sticky=W)
        self.var_roomtype.trace_add("write", self.validate_room_number)

        # Buttons Frame
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=200, width=412, height=40)
        
        Button(btn_frame, text="Add", command=self.add_data, font=("arial", 11, "bold"), 
               bg="black", fg="gold", width=10).grid(row=0, column=0, padx=1)
        Button(btn_frame, text="Update", command=self.update_data, font=("arial", 11, "bold"), 
               bg="black", fg="gold", width=10).grid(row=0, column=1, padx=1)
        Button(btn_frame, text="Delete", command=self.delete_data, font=("arial", 11, "bold"), 
               bg="black", fg="gold", width=10).grid(row=0, column=2, padx=1)
        Button(btn_frame, text="Reset", command=self.reset_data, font=("arial", 11, "bold"), 
               bg="black", fg="gold", width=10).grid(row=0, column=3, padx=1)

        # Table Frame
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="Room Details", 
                                font=("times new roman", 12, "bold"), padx=2)
        Table_Frame.place(x=600, y=55, width=600, height=350)

        # Search Frame
        search_frame = Frame(Table_Frame, bd=2, relief=RIDGE)
        search_frame.pack(side=TOP, fill=X)
        
        lbl_search = Label(search_frame, text="Search By:", font=("arial", 12, "bold"), 
                          bg="red", fg="white")
        lbl_search.grid(row=0, column=0, padx=2)
        
        combo_search = ttk.Combobox(search_frame, textvariable=self.search_var, 
                                   font=("arial", 12, "bold"), width=15, state="readonly")
        combo_search["values"] = ("Room No", "Floor", "Room Type")
        combo_search.grid(row=0, column=1, padx=2)
        
        txt_search = ttk.Entry(search_frame, textvariable=self.txt_search, 
                              font=("arial", 13, "bold"), width=15)
        txt_search.grid(row=0, column=2, padx=2)
        
        btn_search = Button(search_frame, text="Search", command=self.search_data, 
                           font=("arial", 11, "bold"), bg="black", fg="gold", width=8)
        btn_search.grid(row=0, column=3, padx=2)
        
        btn_showall = Button(search_frame, text="Show All", command=self.fetch_data, 
                            font=("arial", 11, "bold"), bg="black", fg="gold", width=8)
        btn_showall.grid(row=0, column=4, padx=2)

        # Table with Scrollbars
        table_frame = Frame(Table_Frame, bd=2, relief=RIDGE)
        table_frame.pack(fill=BOTH, expand=1)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.room_table = ttk.Treeview(
            table_frame,
            columns=("floor", "roomno", "roomtype"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        # Configure columns with proper alignment
        self.room_table.heading("floor", text="Floor", anchor=CENTER)
        self.room_table.heading("roomno", text="Room No", anchor=CENTER)
        self.room_table.heading("roomtype", text="Room Type", anchor=CENTER)

        self.room_table.column("floor", width=100, anchor=CENTER)
        self.room_table.column("roomno", width=100, anchor=CENTER)
        self.room_table.column("roomtype", width=100, anchor=CENTER)

        self.room_table["show"] = "headings"
        self.room_table.pack(fill=BOTH, expand=1)
        self.room_table.bind("<ButtonRelease-1>", self.get_cursor)

    def validate_room_number(self, *args):
        room_no = self.var_roomno.get()
        room_type = self.var_roomtype.get()
        
        if not room_no:  # Skip if room number is empty
            return
            
        pattern = self.room_patterns.get(room_type, '')
        if not re.match(pattern, room_no):
            messagebox.showerror("Invalid Room", 
                               f"{room_type} rooms must be:\n"
                               f"Single: 101-150\n"
                               f"Double: 201-245\n"
                               f"Luxury: 301-324", 
                               parent=self.root)
            self.var_roomno.set("")  # Clear invalid entry
            return False
        return True

    def validate_before_submit(self):
        # Check all fields are filled
        if not all([self.var_floor.get(), self.var_roomno.get(), self.var_roomtype.get()]):
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return False
            
        # Validate room number format
        return self.validate_room_number()

    def add_data(self):
        if not self.validate_before_submit():
            return

        try:
            query = """INSERT INTO room_details (Floor, RoomNo, RoomType) 
                      VALUES (%s, %s, %s)"""
            values = (
                self.var_floor.get().strip(),
                self.var_roomno.get().strip(),
                self.var_roomtype.get().strip()
            )
            
            self.cursor.execute(query, values)
            self.conn.commit()
            messagebox.showinfo("Success", "Room added successfully", parent=self.root)
            self.fetch_data()
            self.reset_data()
            
        except pymysql.IntegrityError:
            messagebox.showerror("Error", "Room number already exists", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {str(e)}", parent=self.root)

    def update_data(self):
        if not self.validate_before_submit():
            return

        try:
            # Check if room exists before updating
            self.cursor.execute("SELECT * FROM room_details WHERE RoomNo=%s", 
                              (self.var_roomno.get().strip(),))
            if not self.cursor.fetchone():
                messagebox.showerror("Error", "Room not found", parent=self.root)
                return

            query = """UPDATE room_details 
                      SET Floor=%s, RoomType=%s 
                      WHERE RoomNo=%s"""
            values = (
                self.var_floor.get().strip(),
                self.var_roomtype.get().strip(),
                self.var_roomno.get().strip()
            )
            
            self.cursor.execute(query, values)
            self.conn.commit()
            messagebox.showinfo("Success", "Room updated successfully", parent=self.root)
            self.fetch_data()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error updating room: {str(e)}", parent=self.root)

    def delete_data(self):
        if not self.var_roomno.get():
            messagebox.showerror("Error", "Please select a room to delete", parent=self.root)
            return

        if messagebox.askyesno("Confirm", "Delete this room?", parent=self.root):
            try:
                query = "DELETE FROM room_details WHERE RoomNo=%s"
                self.cursor.execute(query, (self.var_roomno.get().strip(),))
                self.conn.commit()
                messagebox.showinfo("Success", "Room deleted successfully", parent=self.root)
                self.fetch_data()
                self.reset_data()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error deleting room: {str(e)}", parent=self.root)

    def fetch_data(self):
        try:
            self.cursor.execute("""SELECT Floor, RoomNo, RoomType 
                                 FROM room_details 
                                 ORDER BY Floor, RoomNo""")
            rows = self.cursor.fetchall()
            
            self.room_table.delete(*self.room_table.get_children())
            for row in rows:
                self.room_table.insert("", END, values=row)
                
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching data: {str(e)}", parent=self.root)

    def search_data(self):
        if not self.txt_search.get():
            messagebox.showerror("Error", "Please enter search text", parent=self.root)
            return

        try:
            search_by = self.search_var.get()
            search_text = self.txt_search.get().strip().lower()  # Case-insensitive search
            
            if search_by == "Room No":
                query = "SELECT Floor, RoomNo, RoomType FROM room_details WHERE RoomNo LIKE %s"
                param = f"%{search_text}%"
            elif search_by == "Floor":
                query = "SELECT Floor, RoomNo, RoomType FROM room_details WHERE Floor LIKE %s"
                param = f"%{search_text}%"
            else:  # Room Type
                # Handle case-insensitive search for room type
                query = "SELECT Floor, RoomNo, RoomType FROM room_details WHERE LOWER(RoomType) LIKE %s"
                param = f"%{search_text}%"
            
            self.cursor.execute(query, (param,))
            rows = self.cursor.fetchall()
            
            self.room_table.delete(*self.room_table.get_children())
            for row in rows:
                self.room_table.insert("", END, values=row)
                
            if not rows:
                messagebox.showinfo("Info", "No matching rooms found", parent=self.root)
                
        except Exception as e:
            messagebox.showerror("Error", f"Search error: {str(e)}", parent=self.root)

    def get_cursor(self, event):
        cursor_row = self.room_table.focus()
        content = self.room_table.item(cursor_row)
        row = content["values"]
        
        if row:
            self.var_floor.set(row[0])
            self.var_roomno.set(row[1])
            self.var_roomtype.set(row[2])

    def reset_data(self):
        self.var_floor.set("")
        self.var_roomno.set("")
        self.var_roomtype.set("Single")

    def __del__(self):
        if hasattr(self, 'conn'):
            self.conn.close()

if __name__ == "__main__":
    root = Tk()
    obj = DetailsRoom(root)
    root.mainloop()