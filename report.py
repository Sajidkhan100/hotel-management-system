from tkinter import *
from tkinter import ttk, messagebox, filedialog
import pymysql
import csv
import os
from datetime import datetime
import tempfile
import webbrowser
import pathlib


class ReportWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Revenue Report - Hotel Management System")
        self.root.geometry("1550x800+9+150")

        self.report_data = []

        self.total_rooms = {
            "Single": 50,
            "Double": 45,
            "Luxury": 24
        }

        title = Label(self.root, text="REVENUE REPORT", font=("times new roman", 20, "bold"), bg="black", fg="gold",
                      bd=4, relief=RIDGE)
        title.pack(side=TOP, fill=X)

        # Button Frame
        btn_frame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=55, width=1260, height=60)

        Button(btn_frame, text="Generate Report", command=self.generate_report, font=("arial", 12, "bold"), bg="black",
               fg="gold", width=20).grid(row=0, column=0, padx=10, pady=10)
        Button(btn_frame, text="Export to CSV", command=self.export_csv, font=("arial", 12, "bold"), bg="black",
               fg="gold", width=20).grid(row=0, column=1, padx=10)
        Button(btn_frame, text="Print", command=self.print_report, font=("arial", 12, "bold"), bg="black", fg="gold",
               width=20).grid(row=0, column=2, padx=10)

        # Table Frame
        table_frame = Frame(self.root, bd=4, relief=RIDGE)
        table_frame.place(x=10, y=120, width=1260, height=300)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.report_table = ttk.Treeview(table_frame, columns=("contact", "room_type", "room_no", "checkin", "checkout",
                                                               "no_of_days", "paid_tax", "sub_total", "total"),
                                         xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.report_table.xview)
        scroll_y.config(command=self.report_table.yview)

        self.report_table.heading("contact", text="Contact")
        self.report_table.heading("room_type", text="Room Type")
        self.report_table.heading("room_no", text="Room No")
        self.report_table.heading("checkin", text="Check-in")
        self.report_table.heading("checkout", text="Check-out")
        self.report_table.heading("no_of_days", text="Days")
        self.report_table.heading("paid_tax", text="Tax")
        self.report_table.heading("sub_total", text="Subtotal")
        self.report_table.heading("total", text="Total")

        self.report_table["show"] = "headings"

        self.report_table.column("contact", width=120)
        self.report_table.column("room_type", width=100)
        self.report_table.column("room_no", width=80)
        self.report_table.column("checkin", width=100)
        self.report_table.column("checkout", width=100)
        self.report_table.column("no_of_days", width=60)
        self.report_table.column("paid_tax", width=80)
        self.report_table.column("sub_total", width=100)
        self.report_table.column("total", width=100)

        self.report_table.pack(fill=BOTH, expand=1)

        # Summary Frame
        summary_frame = LabelFrame(self.root, text="Summary", font=("times new roman", 12, "bold"), bd=4, relief=RIDGE,
                                   padx=2)
        summary_frame.place(x=10, y=430, width=1260, height=150)

        self.total_bookings = StringVar()
        self.total_customers = StringVar()
        self.total_tax = StringVar()
        self.total_revenue = StringVar()
        self.single_avail = StringVar()
        self.double_avail = StringVar()
        self.luxury_avail = StringVar()

        Label(summary_frame, text="Total Bookings:", font=("arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=5,
                                                                                      sticky=W)
        Label(summary_frame, textvariable=self.total_bookings, font=("arial", 12)).grid(row=0, column=1, padx=10,
                                                                                        sticky=W)

        Label(summary_frame, text="Total Customers:", font=("arial", 12, "bold")).grid(row=0, column=2, padx=10,
                                                                                       sticky=W)
        Label(summary_frame, textvariable=self.total_customers, font=("arial", 12)).grid(row=0, column=3, padx=10,
                                                                                         sticky=W)

        Label(summary_frame, text="Total Tax:", font=("arial", 12, "bold")).grid(row=1, column=0, padx=10, sticky=W)
        Label(summary_frame, textvariable=self.total_tax, font=("arial", 12)).grid(row=1, column=1, padx=10, sticky=W)

        Label(summary_frame, text="Total Revenue:", font=("arial", 12, "bold")).grid(row=1, column=2, padx=10, sticky=W)
        Label(summary_frame, textvariable=self.total_revenue, font=("arial", 12)).grid(row=1, column=3, padx=10,
                                                                                       sticky=W)

        Label(summary_frame, text="Available Single Rooms:", font=("arial", 12, "bold")).grid(row=2, column=0, padx=10,
                                                                                              sticky=W)
        Label(summary_frame, textvariable=self.single_avail, font=("arial", 12)).grid(row=2, column=1, padx=10,
                                                                                      sticky=W)

        Label(summary_frame, text="Available Double Rooms:", font=("arial", 12, "bold")).grid(row=2, column=2, padx=10,
                                                                                              sticky=W)
        Label(summary_frame, textvariable=self.double_avail, font=("arial", 12)).grid(row=2, column=3, padx=10,
                                                                                      sticky=W)

        Label(summary_frame, text="Available Luxury Rooms:", font=("arial", 12, "bold")).grid(row=3, column=0, padx=10,
                                                                                              sticky=W)
        Label(summary_frame, textvariable=self.luxury_avail, font=("arial", 12)).grid(row=3, column=1, padx=10,
                                                                                      sticky=W)

    def clean_currency_value(self, value):
        """Helper function to clean currency values and convert to float"""
        if value is None:
            return 0.0
        if isinstance(value, str):
            cleaned = ''.join(c for c in value if c.isdigit() or c == '.')
            return float(cleaned) if cleaned else 0.0
        try:
            return float(value)
        except (TypeError, ValueError):
            return 0.0

    def generate_report(self):
        try:
            conn = pymysql.connect(host="localhost", user="root", password="sajid123@",
                                   database="hotel_management_system")
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM room")
            rows = cursor.fetchall()

            self.report_data = []
            self.report_table.delete(*self.report_table.get_children())

            total_tax = 0.0
            total_revenue = 0.0
            type_counts = {"Single": 0, "Double": 0, "Luxury": 0}

            for row in rows:
                contact = str(row[0]) if row[0] else ""
                checkin = row[1].strftime("%d-%m-%Y") if isinstance(row[1], datetime) else str(row[1])
                checkout = row[2].strftime("%d-%m-%Y") if isinstance(row[2], datetime) else str(row[2])
                room_type = str(row[3]) if row[3] else ""
                room_no = str(row[4]) if row[4] else ""
                no_of_days = str(row[6]) if row[6] else "0"

                paid_tax = self.clean_currency_value(row[7])
                sub_total = self.clean_currency_value(row[8])
                total = self.clean_currency_value(row[9])

                paid_tax_str = f"${paid_tax:.2f}"
                sub_total_str = f"${sub_total:.2f}"
                total_str = f"${total:.2f}"

                formatted_row = (
                    contact, room_type, room_no, checkin, checkout,
                    no_of_days, paid_tax_str, sub_total_str, total_str
                )
                self.report_data.append(formatted_row)
                self.report_table.insert("", END, values=formatted_row)

                total_tax += paid_tax
                total_revenue += total

                if room_type in type_counts:
                    type_counts[room_type] += 1

            self.total_bookings.set(str(len(rows)))

            cursor.execute("SELECT COUNT(*) FROM customer")
            customer_count = cursor.fetchone()[0]
            self.total_customers.set(str(customer_count) if customer_count else "0")

            self.total_tax.set(f"${total_tax:.2f}")
            self.total_revenue.set(f"${total_revenue:.2f}")

            self.single_avail.set(
                f"{self.total_rooms['Single'] - type_counts['Single']} / {self.total_rooms['Single']}")
            self.double_avail.set(
                f"{self.total_rooms['Double'] - type_counts['Double']} / {self.total_rooms['Double']}")
            self.luxury_avail.set(
                f"{self.total_rooms['Luxury'] - type_counts['Luxury']} / {self.total_rooms['Luxury']}")

            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error generating report: {str(e)}", parent=self.root)

    def export_csv(self):
        if not self.report_data:
            messagebox.showerror("Error", "No data to export", parent=self.root)
            return
        try:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv")],
                title="Save report as CSV"
            )

            if file_path:
                with open(file_path, mode="w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow([
                        "Contact", "Room Type", "Room No",
                        "Check-in Date", "Check-out Date",
                        "Days", "Tax", "Subtotal", "Total"
                    ])
                    writer.writerows(self.report_data)

                messagebox.showinfo("Success", f"Report exported to:\n{file_path}", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}", parent=self.root)

    def print_report(self):
        if not self.report_data:
            messagebox.showerror("Error", "No data to print", parent=self.root)
            return

        try:
            # Create temp HTML file
            with tempfile.NamedTemporaryFile(suffix=".html", delete=False, mode='w', encoding='utf-8') as f:
                temp_path = f.name

                # Write HTML content
                f.write(f"""<!DOCTYPE html>
<html>
<head>
    <title>Hotel Revenue Report</title>
    <script>
        window.onload = function() {{
            setTimeout(function() {{
                window.print();
            }}, 500);
        }};
    </script>
    <style>
        @page {{ size: A4; margin: 1cm; }}
        body {{ font-family: Arial, sans-serif; margin: 0; padding: 20px; }}
        h1 {{ color: #333; text-align: center; margin-bottom: 20px; }}
        table {{ border-collapse: collapse; width: 100%; margin-top: 20px; font-size: 12px; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f2f2f2; font-weight: bold; }}
        .summary {{ margin-top: 30px; border-top: 2px solid #333; padding-top: 15px; }}
        .summary h2 {{ color: #333; margin-bottom: 10px; }}
        .summary-item {{ margin: 5px 0; }}
        .header {{ text-align: center; margin-bottom: 20px; }}
        .date {{ text-align: right; margin-bottom: 20px; font-size: 12px; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Hotel Revenue Report</h1>
    </div>
    <div class="date">
        <strong>Report Date:</strong> {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}
    </div>
    <table>
        <thead>
            <tr>
                <th>Contact</th>
                <th>Room Type</th>
                <th>Room No</th>
                <th>Check-in</th>
                <th>Check-out</th>
                <th>Days</th>
                <th>Tax</th>
                <th>Subtotal</th>
                <th>Total</th>
            </tr>
        </thead>
        <tbody>
""")

                # Write table data
                for row in self.report_data:
                    f.write("<tr>")
                    for item in row:
                        f.write(f"<td>{item}</td>")
                    f.write("</tr>")

                # Write summary
                f.write(f"""
        </tbody>
    </table>
    <div class="summary">
        <h2>Summary</h2>
        <div class="summary-item"><strong>Total Bookings:</strong> {self.total_bookings.get()}</div>
        <div class="summary-item"><strong>Total Customers:</strong> {self.total_customers.get()}</div>
        <div class="summary-item"><strong>Total Tax:</strong> {self.total_tax.get()}</div>
        <div class="summary-item"><strong>Total Revenue:</strong> {self.total_revenue.get()}</div>
        <div class="summary-item"><strong>Available Single Rooms:</strong> {self.single_avail.get()}</div>
        <div class="summary-item"><strong>Available Double Rooms:</strong> {self.double_avail.get()}</div>
        <div class="summary-item"><strong>Available Luxury Rooms:</strong> {self.luxury_avail.get()}</div>
    </div>
</body>
</html>
""")

            # Open in browser with proper file URI
            file_uri = pathlib.Path(temp_path).as_uri()
            webbrowser.open(file_uri)

        except Exception as e:
            messagebox.showerror("Print Error",
                                 f"Failed to generate print preview:\n{str(e)}\n"
                                 f"Temporary file: {temp_path if 'temp_path' in locals() else 'N/A'}",
                                 parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = ReportWindow(root)
    root.mainloop()