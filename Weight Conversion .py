import tkinter as tk
from tkinter import messagebox

def from_kg(event=None):  # event=None allows Enter key to work too
    try:
        kg = float(entry_var.get())
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a number for kilograms.")
        return

    # conversions
    gram = kg * 1000
    pound = kg * 2.20462
    ounce = kg * 35.274

    # update labels with formatted values
    gram_label.config(text=f"{gram:.2f} g")
    pound_label.config(text=f"{pound:.2f} lb")
    ounce_label.config(text=f"{ounce:.2f} oz")

# main window
root = tk.Tk()
root.title("Weight Converter")
root.resizable(False, False)

# input row
tk.Label(root, text="Enter weight in Kg:").grid(row=0, column=0, padx=6, pady=6, sticky="w")
entry_var = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_var)
entry.grid(row=0, column=1, padx=6, pady=6)
entry.bind("<Return>", from_kg)  # Press Enter to convert

# convert button
tk.Button(root, text="Convert", command=from_kg).grid(row=0, column=2, padx=6, pady=6)

# results
tk.Label(root, text="Grams:").grid(row=1, column=0, padx=6, pady=6, sticky="e")
gram_label = tk.Label(root, text="—")
gram_label.grid(row=1, column=1, padx=6, pady=6, sticky="w")

tk.Label(root, text="Pounds:").grid(row=2, column=0, padx=6, pady=6, sticky="e")
pound_label = tk.Label(root, text="—")
pound_label.grid(row=2, column=1, padx=6, pady=6, sticky="w")

tk.Label(root, text="Ounces:").grid(row=3, column=0, padx=6, pady=6, sticky="e")
ounce_label = tk.Label(root, text="—")
ounce_label.grid(row=3, column=1, padx=6, pady=6, sticky="w")

root.mainloop()
