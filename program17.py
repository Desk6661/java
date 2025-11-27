import tkinter as tk
from tkinter import ttk

def calculate_amount(*args):
    try:
        p = float(principal_var.get())
        r = float(rate_var.get())
        y = years_combo + 1

        amount = p * ((1 + (r / 100.0)) ** y)
        amount_var.set(f"$(amount:,.2f)")
    except ValueError:
        amount_var.set("Invalid input")

root = tk.Tk()
root.title("Simple Compound Interest Calculator")

principal_var = tk.StringVar(value="1000")
rate_var = tk.StringVar(value="5")
amount_var = tk.StringVar(value="$0.00")

tk.Label(root, text="Principal $: ").grid(row=0, column=0, pady=5, sticky="w")
principal_entry = tk.Entry(root, textvariable=principal_var)
principal_entry.grid(row=0, column=1, pady=5)

tk.Label(root, text="Rate %: ").grid(row=1, column=0, pady=5, sticky="w")
rate_entry = tk.Entry(root, textvariable=rate_var)
rate_entry.grid(row=1, column=1, pady=5)

tk.Label(root, text="Years: ").grid(row=2, column=0, pady=5, sticky="w")
years_combo = ttk.Combobox(root, state="readonly")
years_combo["values"] = [f"{i} year" if i == 1 else f"{i} years" for i in range(1, 31)]
years_combo.current(0)
years_combo.grid(row=2, column=1, pady=5)

tk.Label(root, text="Amount: ").grid(row=3, column=0, pady=5, sticky="w")
tk.Label(root, textvariable=amount_var, font=("Arial", 12, "bold")).grid(row=3, column=1, pady=10)

principal_var.trace_add("write", calculate_amount)
rate_var.trace_add("write", calculate_amount)
years_combo.bind("<<ComboboxSelected>>", calculate_amount)

calculate_amount()
root.mainloop()
