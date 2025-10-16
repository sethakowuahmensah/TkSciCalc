from tkinter import *
import math

root = Tk()
root.title("Scientific Calculator")
root.geometry("400x530")
root.resizable(False, False)

def Button_Click(value):
    current = area.get()
    area.delete(0, END)
    area.insert(0, current + str(value))

def show_operator(op):
    current = area.get()
    area.delete(0, END)
    area.insert(0, current + op)

def Button_Clear():
    area.delete(0, END)

def Calculate():
    try:
        expression = area.get().replace('√', 'math.sqrt')
        result = str(eval(expression))
        area.delete(0, END)
        area.insert(0, result)
    except Exception:
        area.delete(0, END)
        area.insert(0, "ABRANTIE CAN'T SOLVE")

area = Entry(root, width=23, borderwidth=8, font=("Helvetica", 18), justify=RIGHT)
area.grid(row=0, column=0, columnspan=5, padx=10, pady=15)


buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3), ("C", 1, 4),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3), ("(", 2, 4),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3), (")", 3, 4),
    ("0", 4, 0), (".", 4, 1), ("%", 4, 2), ("+", 4, 3), ("π", 4, 4),
    ("√", 5, 0), ("**", 5, 1), ("=", 5, 2, 1, 3)
]

for btn in buttons:
    text = btn[0]
    row = btn[1]
    col = btn[2]
    rowspan = btn[3] if len(btn) > 3 else 1
    colspan = btn[4] if len(btn) > 4 else 1

    if text == "C":
        cmd = Button_Clear
        bg = "red"
        fg = "white"
    elif text == "=":
        cmd = Calculate
        bg = "orange"
        fg = "white"
    elif text == "π":
        cmd = lambda: Button_Click("3.14159")
        bg = "lightgray"
        fg = "black"
    elif text == "√":
        cmd = lambda: Button_Click("√(")
        bg = "lightgray"
        fg = "black"
    elif text in "+-*/%()**.":
        cmd = lambda op=text: show_operator(op)
        bg = "#e6f0ff"
        fg = "black"
    else:
        cmd = lambda num=text: Button_Click(num)
        bg = "white"
        fg = "black"

    Button(root, text=text, command=cmd,
           font=("Helvetica", 13),
           bg=bg, fg=fg, padx=10, pady=15
    ).grid(row=row, column=col, rowspan=rowspan, columnspan=colspan, padx=2, pady=2, sticky="nsew")


for i in range(6):
    root.grid_rowconfigure(i, weight=1)
    root.grid_columnconfigure(i, weight=1)

root.mainloop()
