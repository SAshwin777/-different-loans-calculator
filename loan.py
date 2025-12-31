import tkinter as tk
from tkinter import messagebox

# -------- Functions --------

def update_entry(val):
    """Update entry box when slider moves"""
    entry_amount.delete(0, tk.END)
    entry_amount.insert(0, int(float(val)))

def update_slider(event):
    """Update slider when entry is changed"""
    try:
        value = float(entry_amount.get())
        if 10000 <= value <= 1000000:
            amount_scale.set(value)
    except ValueError:
        pass

def calculate_interest():
    try:
        principal = float(entry_amount.get())
        time = float(entry_time.get())
        loan = loan_type.get()

        if loan == "Home Loan":
            rate = 7
        elif loan == "Personal Loan":
            rate = 12
        elif loan == "Education Loan":
            rate = 8
        elif loan == "Vehicle Loan":
            rate = 9
        else:
            messagebox.showerror("Error", "Select a loan type")
            return

        interest = (principal * rate * time) / 100
        total = principal + interest

        messagebox.showinfo(
            "Result",
            f"Loan Type: {loan}\n"
            f"Interest Rate: {rate}%\n"
            f"Principal Amount: ₹{principal:,.0f}\n"
            f"Interest Amount: ₹{interest:.2f}\n"
            f"Total Amount: ₹{total:.2f}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# -------- Main Window --------

root = tk.Tk()
root.title("Interest Rate Calculator")
root.geometry("380x420")
root.resizable(True, True)

# -------- Loan Amount --------

tk.Label(root, text="Loan Amount (₹)").pack(pady=5)

entry_amount = tk.Entry(root, justify="center")
entry_amount.pack()
entry_amount.insert(0, "100000")
entry_amount.bind("<KeyRelease>", update_slider)

amount_scale = tk.Scale(
    root,
    from_=10000,
    to=1000000,
    orient="horizontal",
    length=280,
    resolution=1000,
    command=update_entry
)
amount_scale.set(100000)
amount_scale.pack(pady=5)

# -------- Time --------

tk.Label(root, text="Time (in years)").pack(pady=5)
entry_time = tk.Entry(root, justify="center")
entry_time.pack()

# -------- Loan Type --------

tk.Label(root, text="Select Loan Type").pack(pady=5)
loan_type = tk.StringVar(value="Home Loan")

tk.OptionMenu(
    root, loan_type,
    "Home Loan",
    "Personal Loan",
    "Education Loan",
    "Vehicle Loan"
).pack()

# -------- Button --------

tk.Button(
    root,
    text="Calculate Interest",
    command=calculate_interest,
    bg="black",
    fg="white",
    font=("Arial", 10, "bold")
).pack(pady=20)

root.mainloop()


