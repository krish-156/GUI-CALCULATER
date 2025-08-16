import tkinter as tk

def click(event):
    global expression
    expression+=event.widget.cget("text")
    input_text.set(expression)
def clear():
    global expression
    expression=""
    input_text.set("")
def calculate():
    global expression
    try:
        result=str(eval(expression))
        input_text.set(result)
        expression=result
    except:
        input_text.set("Error")
        expression=""
root=tk.Tk()
root.title("Calculater")
root.geometry("300x400")
expression=""
input_text=tk.StringVar()
entry=tk.Entry(root,textvar=input_text,font=('Arial',20),bd=10,relief='ridge',justify="right")
entry.pack(fill="both",ipadx=8,pady=10)

btns_frame=tk.Frame(root)
btns_frame.pack()
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]
for row in buttons:
    frame = tk.Frame(btns_frame)
    frame.pack(expand=True, fill="both")
    for btn in row:
        b = tk.Button(frame, text=btn, font=('Arial', 18), width=5, height=2)
        b.pack(side="left", expand=True, fill="both")
        if btn == "=":
            b.config(command=calculate)
        else:
            b.bind("<Button-1>", click)

# Clear Button
clear_btn = tk.Button(root, text="C", font=('Arial', 18), width=5, height=2, command=clear)
clear_btn.pack(fill="both")

root.mainloop()