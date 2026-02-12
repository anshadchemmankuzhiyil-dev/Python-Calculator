import tkinter as tk

#÷,"MRC","M+","M-","√","±"

def button_click(value):
    if value == "C" or value == "CE":
        dispaly.delete(0,tk.END)
    elif value == "⌫":
        current =dispaly.get()
        dispaly.delete(0,tk.END)
        dispaly.insert(0,current[:-1])
    elif value == "√":
        import math
        sqrt = dispaly.get()
        num = float(sqrt)
        sqr = math.sqrt(num)
        dispaly.delete(0,tk.END)
        dispaly.insert(tk.END, sqr)

    elif value == "±":
        try:
            intger = float(dispaly.get())
            result = -intger
            dispaly.delete(0, tk.END)
            dispaly.insert(0,result)
        except:
            dispaly.delete(0,tk.END)
            dispaly.insert(0,"Error")

    elif value == "=":
        try:
            result = eval(dispaly.get())
            dispaly.delete(0,tk.END)
            dispaly.insert(0,result)
        except:
            dispaly.delete(0,tk.END)
            dispaly.insert(0,"Error")
    else:
        dispaly.insert(tk.END, value)





window = tk.Tk()


window.title("CALCULATOR")
window.configure(bg="Black")
window.attributes("-topmost",0)

dispaly = tk.Entry(window, font=("Arial",20),justify="right",fg="White",bg="Black")
dispaly.pack(fill=tk.X,padx=10,pady=10,ipady=15)

button_number = ["%","CE","C","⌫","√",
                 "7","8","9","÷","±",
                 "4","5","6","*","MR",
                 "1","2","3","+","M+",
                 "0",".","=","-","M-"]

btn_frame = tk.Frame(window,bg="Black")
btn_frame.pack()

i=0
for btnnmbr in button_number:
    btn_bg = "Black"
    btn_fg = "#fff"
    if i<5:
        btn_bg= "#008080"
    if i % 5 ==4:
        btn_bg = "#008080"

    button1 = tk.Button(btn_frame, text=btnnmbr, font=("Arial",18),padx=10,pady=10,bg=btn_bg,fg=btn_fg,width=3,height=1,command=lambda val=btnnmbr: button_click(val))
    button1.grid(row=i//5,column=i%5,padx=5,pady=5)
    i=i+1



window.mainloop()