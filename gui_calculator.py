import tkinter as tk

def click(event):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(event.widget.cget("text")))

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root, width=20, font=("Arial", 18))
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]

row = 1
col = 0

for button in buttons:
    b = tk.Button(root, text=button, width=5, height=2)
    b.grid(row=row, column=col)
    if button == "=":
        b.bind("<Button-1>", lambda e: equal())
    else:
        b.bind("<Button-1>", click)
    col += 1
    if col > 3:
        col = 0
        row += 1

clear_btn = tk.Button(root, text="C", width=20, height=2, command=clear)
clear_btn.grid(row=row, column=0, columnspan=4)

root.mainloop()