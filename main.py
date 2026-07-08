import tkinter as tk
from tkinter import ttk, messagebox
import csv

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 200
}

total_value = 0

def add_stock():
    global total_value

    stock = stock_var.get()

    try:
        quantity = int(quantity_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid quantity")
        return

    price = stocks[stock]
    investment = price * quantity
    total_value += investment

    table.insert("", "end", values=(stock, quantity, price, investment))
    total_label.config(text=f"Total Investment: ${total_value}")

    quantity_entry.delete(0, tk.END)

def save_data():
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Investment"])

        for row in table.get_children():
            writer.writerow(table.item(row)["values"])

    messagebox.showinfo("Saved", "Portfolio saved successfully!")

root = tk.Tk()
root.title("Stock Portfolio Tracker")
root.geometry("850x600")
root.configure(bg="#1e1e2f")

title = tk.Label(
    root,
    text="STOCK PORTFOLIO TRACKER",
    font=("Arial", 22, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=20)

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

tk.Label(frame, text="Select Stock:", bg="#1e1e2f", fg="white").grid(row=0, column=0, padx=10)
stock_var = tk.StringVar()
stock_dropdown = ttk.Combobox(
    frame,
    textvariable=stock_var,
    values=list(stocks.keys()),
    state="readonly"
)
stock_dropdown.grid(row=0, column=1)
stock_dropdown.current(0)

tk.Label(frame, text="Quantity:", bg="#1e1e2f", fg="white").grid(row=1, column=0, padx=10, pady=10)
quantity_entry = tk.Entry(frame)
quantity_entry.grid(row=1, column=1)

tk.Button(
    frame,
    text="Add Stock",
    command=add_stock
).grid(row=2, column=0, columnspan=2, pady=10)

columns = ("Stock", "Quantity", "Price", "Investment")

table = ttk.Treeview(root, columns=columns, show="headings", height=10)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=150)

table.pack(pady=20)

total_label = tk.Label(
    root,
    text="Total Investment: $0",
    font=("Arial", 16, "bold"),
    bg="#1e1e2f",
    fg="yellow"
)
total_label.pack()

tk.Button(
    root,
    text="Save Portfolio",
    command=save_data
).pack(pady=20)

root.mainloop()