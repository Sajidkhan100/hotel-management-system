from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import random
import pymysql
from tkinter import messagebox


class Cust_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+9+150")

        # ================== variable ===============================
        self.var_ref = StringVar()
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x))

        self.var_cust_name = StringVar()
        self.var_mother = StringVar()
        self.var_gender = StringVar()
        self.var_post = StringVar()
        self.var_mobile = StringVar()
        self.var_email = StringVar()
        self.var_nationality = StringVar()
        self.var_address = StringVar()
        self.var_id_proof = StringVar()
        self.var_id_number = StringVar()
        self.search_var = StringVar()
        self.txt_search = StringVar()

        # ======================= Title =====================
        lbl_title = Label(self.root, text="ADD CUSTOMER DETAILS", font=("times new roman", 18, "bold"), bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1280, height=50)

        # ======================== Logo ======================
        img2 = Image.open(r"C:\Users\DTech\Desktop\hotel management system\images\hotellogo3.png")
        img2 = img2.resize((100, 45), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=45)

        # ============================label frame ====================
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Customer Details", font=("times new roman", 12, "bold"), padx=2)
        labelframeleft.place(x=5, y=50, width=425, height=490)

        # ===========================labels and entries ===========
        labels = [
            ("Customer Ref", self.var_ref, "readonly"),
            ("Customer Name:", self.var_cust_name),
            ("Mother Name:", self.var_mother),
            ("Gender:", self.var_gender, ("Male", "Female", "Other")),
            ("Post Code:", self.var_post),
            ("Mobile:", self.var_mobile),
            ("Email:", self.var_email),
            ("Nationality:", self.var_nationality, ("Pakistani", "American", "British", "Canadian", "Australian", "Chinese", "Indian", "German", "Other")),
            ("Id Proof Type:", self.var_id_proof, ("CNIC", "Passport", "Driving Licence")),
            ("Id Number:", self.var_id_number),
            ("Address:", self.var_address),
        ]

        for i, (text, var, *combo) in enumerate(labels):
            Label(labelframeleft, text=text, font=("arial", 12, "bold"), padx=2, pady=6).grid(row=i, column=0, sticky=W)
            if combo:
                cb = ttk.Combobox(labelframeleft, textvariable=var, font=("arial", 13, "bold"), width=27, state="readonly")
                cb["value"] = combo[0]
                cb.current(0)
                cb.grid(row=i, column=1)
            else:
                entry_state = "readonly" if len(combo) == 1 and combo[0] == "readonly" else "normal"
                ttk.Entry(labelframeleft, textvariable=var, font=("arial", 13, "bold"), width=29, state=entry_state).grid(row=i, column=1)

        # ======================= button ===================
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=385, width=412, height=40)

        Button(btn_frame, text="Add", command=self.add_data, font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=0, padx=1)
        Button(btn_frame, text="Update", command=self.update, font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=1, padx=1)
        Button(btn_frame, text="Delete", command=self.delete_data, font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=2, padx=1)
        Button(btn_frame, text="Reset", command=self.reset_data, font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=3, padx=1)

        # ================ table frame ===============
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="View Details And Search System", font=("times new roman", 12, "bold"), padx=2)
        Table_Frame.place(x=435, y=50, width=860, height=490)

        Label(Table_Frame, text="Search By:", font=("arial", 12, "bold"), bg="red", fg="white").grid(row=0, column=0, sticky=W, padx=2)
        combo_Search = ttk.Combobox(Table_Frame, textvariable=self.search_var, font=("arial", 13, "bold"), width=24, state="readonly")
        combo_Search["value"] = ("Mobile", "Ref")
        combo_Search.current(0)
        combo_Search.grid(row=0, column=1)

        txtSearch = ttk.Entry(Table_Frame, textvariable=self.txt_search, font=("arial", 13, "bold"), width=24)
        txtSearch.grid(row=0, column=2, padx=2)

        Button(Table_Frame, text="Search", command=self.search_data, font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=3, padx=1)
        Button(Table_Frame, text="Show All", command=self.fetch_data, font=("arial", 11, "bold"), bg="black", fg="gold", width=10).grid(row=0, column=4, padx=1)
        
        # ============= show data tables

        details_table = Frame(Table_Frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=860, height=350)

        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)
        self.Cust_Details_Table = ttk.Treeview(details_table, columns=("ref", "name", "mother", "gender", "post", "mobile", "email", "nationality", "idproof", "idnumber", "address"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.Cust_Details_Table.xview)
        scroll_y.config(command=self.Cust_Details_Table.yview)

        for col in self.Cust_Details_Table["columns"]:
            self.Cust_Details_Table.heading(col, text=col.title())
            self.Cust_Details_Table.column(col, width=100)

        self.Cust_Details_Table["show"] = "headings"
        self.Cust_Details_Table.pack(fill=BOTH, expand=1)
        self.Cust_Details_Table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    def add_data(self):
        if self.var_mobile.get() == "" or self.var_cust_name.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                conn = pymysql.connect(host="localhost", user="root", password="sajid123@", database="hotel_management_system")
                my_cursor = conn.cursor()
                my_cursor.execute("insert into customer values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (
                    self.var_ref.get(), self.var_cust_name.get(), self.var_mother.get(), self.var_gender.get(),
                    self.var_post.get(), self.var_mobile.get(), self.var_email.get(), self.var_nationality.get(),
                    self.var_id_proof.get(), self.var_id_number.get(), self.var_address.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Customer has been added", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Something went wrong: {str(es)}", parent=self.root)

    def fetch_data(self):
        try:
            conn = pymysql.connect(host="localhost", user="root", password="sajid123@", database="hotel_management_system")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from customer")
            rows = my_cursor.fetchall()
            if rows:
                self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children())
                for i in rows:
                    self.Cust_Details_Table.insert("", END, values=i)
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching data: {str(e)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.Cust_Details_Table.focus()
        content = self.Cust_Details_Table.item(cursor_row)
        row = content["values"]
        if row:
            self.var_ref.set(row[0])
            self.var_cust_name.set(row[1])
            self.var_mother.set(row[2])
            self.var_gender.set(row[3])
            self.var_post.set(row[4])
            self.var_mobile.set(row[5])
            self.var_email.set(row[6])
            self.var_nationality.set(row[7])
            self.var_id_proof.set(row[8])
            self.var_id_number.set(row[9])
            self.var_address.set(row[10])

    def update(self):
        if self.var_mobile.get() == "":
            messagebox.showerror("Error", "Please enter mobile number", parent=self.root)
        else:
            try:
                conn = pymysql.connect(host="localhost", user="root", password="sajid123@", database="hotel_management_system")
                my_cursor = conn.cursor()
                my_cursor.execute("""
                    update customer set
                        cust_name=%s, mother_name=%s, gender=%s, post_code=%s, mobile=%s,
                        email=%s, nationality=%s, id_proof=%s, id_number=%s, address=%s
                    where id=%s
                """, (
                    self.var_cust_name.get(), self.var_mother.get(), self.var_gender.get(),
                    self.var_post.get(), self.var_mobile.get(), self.var_email.get(),
                    self.var_nationality.get(), self.var_id_proof.get(), self.var_id_number.get(),
                    self.var_address.get(), self.var_ref.get()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Customer details updated successfully", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Update failed: {str(e)}", parent=self.root)

    def delete_data(self):
        if self.var_ref.get() == "":
            messagebox.showerror("Error", "Please select a customer to delete", parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Hotel Management System", "Do you really want to delete this customer?", parent=self.root)
                if delete:
                    conn = pymysql.connect(host="localhost", user="root", password="sajid123@", database="hotel_management_system")
                    my_cursor = conn.cursor()
                    query = "delete from customer where id=%s"
                    value = (self.var_ref.get(),)
                    my_cursor.execute(query, value)
                    conn.commit()
                    conn.close()
                    self.fetch_data()
                    self.reset_data()
                    messagebox.showinfo("Delete", "Customer deleted successfully", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Delete failed: {str(e)}", parent=self.root)

    def reset_data(self):
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x))
        self.var_cust_name.set("")
        self.var_mother.set("")
        self.var_gender.set("Male")
        self.var_post.set("")
        self.var_mobile.set("")
        self.var_email.set("")
        self.var_nationality.set("Pakistani")
        self.var_id_proof.set("CNIC")
        self.var_id_number.set("")
        self.var_address.set("")

    def search_data(self):
        if self.search_var.get() == "" or self.txt_search.get() == "":
            messagebox.showerror("Error", "Please select search criteria and enter search text", parent=self.root)
        else:
            try:
                conn = pymysql.connect(host="localhost", user="root", password="sajid123@", database="hotel_management_system")
                my_cursor = conn.cursor()
                column = "id" if self.search_var.get() == "Ref" else "mobile"
                query = f"select * from customer where {column} like %s"
                my_cursor.execute(query, ("%" + self.txt_search.get() + "%",))
                rows = my_cursor.fetchall()
                if rows:
                    self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children())
                    for i in rows:
                        self.Cust_Details_Table.insert("", END, values=i)
                else:
                    messagebox.showinfo("No Result", "No matching record found", parent=self.root)
                conn.close()
            except Exception as e:
                messagebox.showerror("Error", f"Search failed: {str(e)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Cust_Win(root)
    root.mainloop()
