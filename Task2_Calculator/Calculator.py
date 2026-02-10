import tkinter as tk
from tkinter import messagebox

# ---------- Main Window ----------
root = tk.Tk()
root.title("Calculator")
root.geometry("650x600")
root.configure(bg="#e3f2fd")
root.resizable(False, False)

# ---------- Functions ----------
def click(event):
    text = event.widget.cget("text")

    if text == "=":
        try:
            result = eval(str(entry.get()))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif text == "AC":
        entry.delete(0, tk.END)

    elif text == "⌫":
        current_text = entry.get()
        entry.delete(0, tk.END)
        entry.insert(0, current_text[:-1])

    else:
        entry.insert(tk.END, text)

# ---------- Header ----------
tk.Label(
    root,
    text="Simple Calculator",
    bg="#1976d2",
    fg="white",
    font=("Arial", 22, "bold"),
    pady=10
).pack(fill="x")

# ---------- Main Frame ----------
main_frame = tk.Frame(
    root,
    bg="white",
    width=550,
    height=520,
    bd=2,
    relief="groove"
)
main_frame.pack(pady=20)
main_frame.pack_propagate(False)

# ---------- Entry ----------
entry = tk.Entry(
    main_frame,
    font=("Arial", 24),
    bg="#bbdefb",
    fg="black",
    justify="right",
    bd=2
)
entry.place(x=50, y=30, width=440, height=45)

# ---------- Buttons Frame ----------
button_frame = tk.Frame(main_frame, bg="white")
button_frame.place(x=50, y=90)

buttons = [
    ["AC", ".", "⌫", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["=", "0", "(", ")"]
]

# ---------- Buttons ----------
for row in buttons:
    row_frame = tk.Frame(button_frame, bg="white")
    row_frame.pack(pady=6)

    for btn_text in row:
        btn = tk.Button(
            row_frame,
            text=btn_text,
            font=("Arial", 16, "bold"),
            width=7,
            height=2,
            bg="#424242",
            fg="white",
            activebackground="#616161",
            activeforeground="white",
            bd=1,
            relief="raised",
            cursor="hand2"
        )
        btn.pack(side=tk.LEFT, padx=6)
        btn.bind("<Button-1>", click)

root.mainloop()
