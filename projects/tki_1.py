from tkinter import *

new_tut = Tk()
new_tut.geometry("800x600")
new_tut.minsize(300, 100)
new_tut.title("Learning")
f1 = Frame(new_tut, bg= "grey", borderwidth= 6, relief= SUNKEN, pady= 20)
f1.pack(side= TOP, fill= BOTH)
f2 = Frame(new_tut, bg= "grey", borderwidth= 6, relief= SUNKEN, padx=20)
f2.pack(side= LEFT, fill= BOTH)

l1 = Label(f1, text="This is my first GUI with Tkinter!", bg="grey", fg="white")
l1.pack()
l2 = Label(f2, text="This is my second GUI with Tkinter!", bg="grey", fg="white")
l2.pack()

new_tut.mainloop()