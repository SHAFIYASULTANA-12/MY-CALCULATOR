from tkinter import *
root=Tk()
root.title("SHAF'S CALCI")
disp=""
label=Label(root,text="",font=("Ariel",20),width=15)
label.grid(row=0,column=0,columnspan=4,pady=10)
def press(num):
    global disp
    disp+=str(num)
    label.config(text=disp)
def clear():
    global disp
    disp=""
    label.config(text="")
def equal():
    global disp
    try:
        res=eval(disp)
        label.config(text=res)
        disp=str(res)
    except:
        label.config(text="Error")
        disp=""
buttons=[
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["0",".","=","+"]
]
for r in range(len(buttons)):
    for c in range(len(buttons[r])):
        val=buttons[r][c]
        if val=="=":
            Button(root,text=val,width=7,height=3,command=equal).grid(row=r+1,column=c)
        else:
            Button(root,text=val,width=6,height=3,command=lambda v=val:press(v)).grid(row=r+1,column=c)
Button(root,text="C",command=clear,height=7,width=4).grid(row=5,column=0,columnspan=4)
root.mainloop()