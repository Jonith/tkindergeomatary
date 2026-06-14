from tkinter import*

root= Tk()
root.title("Login App")
root.geometry("400x400")
frame=Frame(root, height=400, width=400, bg="#f0f0f0")


l1=Label(root, text="Fullname",bg="#f0f0f0",fg="black", width=10)
l2=Label(root, text="Email",bg="#f0f0f0",fg="black", width=10)
l3=Label(root, text="Password",bg="#f0f0f0",fg="black", width=10)

e1=Entry(root, width=20)
e2=Entry(root, width=20)
e3=Entry(root, width=20, show="*")

def display():
    name=e1.get()
    greet="Welcome "+name
    message="\n Congrats! for your new account"
    t1.insert(END, greet)
    t1.insert(END, message)

t1=Text(bg="#f0f0f0", fg="black", width=50, height=5)
b1=Button(root, text="Login", bg="#f0f0f0", fg="black", width=10, command=display)
frame.place(x=0, y=0)
l1.place(x=50, y=50)
e1.place(x=150, y=50)
l2.place(x=50, y=100)
e2.place(x=150, y=100)
l3.place(x=50, y=150)
e3.place(x=150, y=150)
b1.place(x=150, y=200)
t1.place(x=50, y=250)
root.mainloop()