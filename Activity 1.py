import tkinter as tk

# Function to calculate product
def calculate_product():
    try:
        num1 = int(entry1.get())
        num2 = int(entry2.get())
        product = num1 * num2
        result_label.config(text=f"Product: {product}")
    except ValueError:
        result_label.config(text="Please enter valid numbers!")


# Main window
window = tk.Tk()
window.title("Product Calculator")
window.geometry("300x250")

title_label = tk.Label(window, text="Multiply Two Numbers", font=("Arial", 14))
title_label.pack(pady=10)

# First number
label1 = tk.Label(window, text="Enter first number:")
label1.pack()
entry1 = tk.Entry(window, width=20)
entry1.pack(pady=5)

# Second number
label2 = tk.Label(window, text="Enter second number:")
label2.pack()
entry2 = tk.Entry(window, width=20)
entry2.pack(pady=5)

# Button
calc_button = tk.Button(window, text="Calculate Product", command=calculate_product)
calc_button.pack(pady=10)

# Result
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

window.mainloop()
