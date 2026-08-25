from tkinter import *



def getvals():
    print("Username:", namevalue.get())
    print("Password:", phonevalue.get())
    print("gender:", gendervalue.get())
    print("Payment:", paymentvalue.get())
    with open("records.txt", "r") as f:
        f.write(f"Username: {namevalue.get()}\n")
        f.write(f"Phone Number: {phonevalue.get()}\n")
        f.write(f"gender: {gendervalue.get()}\n")
        f.write(f"Payment: {paymentvalue.get()}\n")


root = Tk()
root.geometry("700x500")

Label(root, text="Welcome to my travels", font="comicsansms 13 bold").grid(row=0, column=3)
name = Label(root, text="Username")
phone = Label(root, text="Phone Number")
Gender = Label(root, text= "Gender")
payment = Label(root, text= "Payment mode")
name.grid(row=1, column=1)
phone.grid(row=2, column=1)
Gender.grid(row=3, column=1)
payment.grid(row=4, column=1)

namevalue = StringVar()
phonevalue = StringVar()
gendervalue = StringVar()
paymentvalue = StringVar()
foodservicevalue = IntVar()

nameentry = Entry(root, textvariable=namevalue)
phoneentry = Entry(root, textvariable=phonevalue)
genderentry = Entry(root, textvariable=gendervalue)
paymententry = Entry(root, textvariable=paymentvalue)

nameentry.grid(row=1, column=3)
phoneentry.grid(row=2, column=3)
genderentry.grid(row=3, column=3)
paymententry.grid(row=4, column=3)

foodservice = Checkbutton(text="Want to prebook food service?", variable=foodservicevalue)
foodservice.grid(row=6, column=3)

Button(root, command= getvals, text="Submit").grid(row=8, column=3)


root.mainloop()
