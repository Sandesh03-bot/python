from tkinter import *
from PIL import Image, ImageTk

imaginary_tech_root = Tk()
imaginary_tech_root.geometry("800x600")
imaginary_tech_root.minsize(700, 500)
imaginary_tech_root.title("Learning")

new_var = Label(text = "This is my first GUI with Tkinter!")
new_var.pack()
photo = PhotoImage(file = r"C:\Users\user\OneDrive\Desktop\python\projects\sandesh_insta.png")

image_label = Label(image = photo)
image_label.pack()

title_label = Label(text = '''Lorem ipsum, dolor sit amet consectetur adipisicing elit. Possimus illo iste soluta.''', bg = "blue", fg = "white", padx = 20 , pady = 50, borderwidth= 5, relief=SUNKEN)
title_label.pack(anchor= "nw")

#gui logic here

imaginary_tech_root.mainloop()



#important label options
#text - adds the text to the label
#bd - background
#fg - foreground
#font - sets of the font
#padx - x padding
#pady - y padding
#relief - border styling - sunken, raised, groove, ridge

#important pack options
#anchor - sets the position of the widget