from tkinter import Tk, Button, Entry

win = Tk()
win.geometry("600x600")
win.resizable(False, False)

display = Entry(win, state="readonly", font=("Arial", 20), justify="right")
display.pack(ipady=10, pady=10, padx=10, fill="both")

def update_box(value):
    display.config(state="normal")
    display.delete(0, 'end')
    display.insert(0, value)
    display.config(state="readonly")

def add_char(ch):
    display.config(state="normal")
    current = display.get()
    display.delete(0, 'end')
    display.insert(0, current + ch)
    display.config(state="readonly")

def calculate():
    try:
        expr = display.get()
        result = str(eval(expr))
        update_box(result)
    except:
        update_box("Error")

def clear():
    update_box("")

buttons = [
    ("7", lambda: add_char("7")),
    ("8", lambda: add_char("8")),
    ("9", lambda: add_char("9")),
    ("/", lambda: add_char("/")),

    ("4", lambda: add_char("4")),
    ("5", lambda: add_char("5")),
    ("6", lambda: add_char("6")),
    ("*", lambda: add_char("*")),

    ("1", lambda: add_char("1")),
    ("2", lambda: add_char("2")),
    ("3", lambda: add_char("3")),
    ("-", lambda: add_char("-")),

    ("0", lambda: add_char("0")),
    (".", lambda: add_char(".")),
    ("=", calculate),
    ("+", lambda: add_char("+")),
]

for text, cmd in buttons:
    b = Button(win, text=text, command=cmd, font=("Arial", 16))
    b.pack(fill="both", expand=True, padx=10, pady=2)

# CLEAR BUTTON
Button(win, text="Clear", command=clear, font=("Arial", 16)).pack(fill="both", padx=10, pady=5)


win.mainloop()
