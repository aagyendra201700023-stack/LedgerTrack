import csv
import os
import tkinter as tk
from tkinter import messagebox, scrolledtext

FILE_NAME = "data.csv"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Customer Name", "Amount Paid", "Company Cost", "Profit/Loss"])

# Functions
def add_record():
    name = name_entry.get()
    paid = paid_entry.get()
    cost = cost_entry.get()

    if not name or not paid or not cost:
        messagebox.showwarning("Input Error", "All fields are required")
        return

    try:
        paid = float(paid)
        cost = float(cost)
    except ValueError:
        messagebox.showerror("Input Error", "Amounts must be numbers")
        return

    profit_loss = paid - cost

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, paid, cost, profit_loss])

    messagebox.showinfo("Success", "Record added successfully")

    name_entry.delete(0, tk.END)
    paid_entry.delete(0, tk.END)
    cost_entry.delete(0, tk.END)

def view_records():
    output.delete(1.0, tk.END)
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            output.insert(tk.END, f"{row}\n")

def total_profit_loss():
    total = 0
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total += float(row["Profit/Loss"])

    messagebox.showinfo("Total Profit/Loss", f"Total: {total}")

# GUI Window
root = tk.Tk()
root.title("LedgerTrack")
root.geometry("500x500")
root.resizable(False, False)

# Labels & Entries
tk.Label(root, text="LedgerTrack", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(root, text="Customer Name").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Amount Paid").pack()
paid_entry = tk.Entry(root, width=40)
paid_entry.pack()

tk.Label(root, text="Company Cost").pack()
cost_entry = tk.Entry(root, width=40)
cost_entry.pack()

# Buttons
tk.Button(root, text="Add Record", width=20, command=add_record).pack(pady=5)
tk.Button(root, text="View Records", width=20, command=view_records).pack(pady=5)
tk.Button(root, text="Total Profit/Loss", width=20, command=total_profit_loss).pack(pady=5)

# Output Area
output = scrolledtext.ScrolledText(root, width=55, height=10)
output.pack(pady=10)

# Run App
root.mainloop()
