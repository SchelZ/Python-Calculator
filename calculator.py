from tkinter import Tk, Button, Entry

win = Tk()
win.geometry("600x600")
win.resizable(False, False)

rezultat = Entry(win, state="readonly")
rezultat.pack(ipady=5, pady=5, padx=5, fill="both")

def update_box(value):
    rezultat.config(state="normal")
    rezultat.insert(0, value)
    rezultat.config(state="readonly")

for i in range(5):
    button = Button(win, text='Stop', width=25, command=lambda:update_box("value"))
    button.pack(fill="both")

win.mainloop()