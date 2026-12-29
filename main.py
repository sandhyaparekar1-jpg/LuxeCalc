import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("LuxeCalc")
root.geometry("700x800")
root.configure(bg="#0D0D0D")
root.resizable(True,True)
def keyboard_input(event):
    key = event.keysym

    if key in "0123456789.+-*/":
        button_click(key)

    elif key == "Return":
        button_click("=")

    elif key == "BackSpace":
        button_click("⌫")

    elif key == "Escape":
        button_click("C")

root.bind("<Key>", keyboard_input)

title = tk.Label(
    root,
    text="LUXECALC",
    font=("Georgia", 24, "bold"),
    fg="#D4AF37",
    bg="#0D0D0D"
)
title.pack(pady=20)

display = tk.Entry(
    root,
    font=("Arial", 30),
    bg="#1A1A1A",
    fg="#D4AF37",
    insertbackground="#D4AF37",
    justify="right",
    bd=0
)
display.pack(padx=25, pady=15, ipady=15, fill="x")

# Button Frame
button_frame = tk.Frame(root, bg="#0D0D0D")
button_frame.pack(pady=10)

# Button Layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "⌫", "0", "."],
    ["=", "+"]
]

#Calculation History
history=[]
def show_history(): 
    if history:
        messagebox.showinfo("History", "\n".join(history))
    else:
        messagebox.showinfo("History", "No calculations yet!")

# Button Function
def button_click(value):
     if value == "C":
            display.delete(0, tk.END)

     elif value == "⌫":
       current = display.get()
       display.delete(0, tk.END)
       display.insert(tk.END, current[:-1])

     elif value == "=":
        try:
            expression = display.get()
            result = eval(display.get())
            history.append(f"{expression} = {result}")
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
        except:
            display.delete(0, tk.END)
            display.insert(tk.END, "Error")

     else:
        display.insert(tk.END, value)

for row_index, row in enumerate(buttons):
    for col_index, button_text in enumerate(row):
        button = tk.Button(
            button_frame,
            text=button_text,
            font=("Arial", 18, "bold"),
            bg="#1A1A1A",
            fg="#D4AF37",
            width=5,
            height=2,
            command=lambda x=button_text: button_click(x)

        )
        button.grid(
            row=row_index,
            column=col_index+(1 if row_index == 4 else 0),
            padx=5,
            pady=5
        )
    history_button = tk.Button(
         button_frame,
         text="History",
         command= show_history,
        bg="#D4AF37",
        fg="black"
)
history_button.grid(row=5, column=0, columnspan=4, pady=5)


root.mainloop()