from tkinter import *


class TransitionPage(Frame):
    def __init__(self, *args, **kwargs):
        Frame.__init__(self, *args, **kwargs)
        Toplevel(Frame)
class MainForm(Frame):
    def __init__(self, parent, *args, **kwargs):
       Frame.__init__(self, parent, *args, **kwargs)
       self.parent = parent
       self.username= Label(root, text= "Username", font=("Helvetica",24))
       self.username.grid(pady=20, row= 0,column=0)
       self.username_input = Entry(root,bg="black")
       self.username_input.grid(pady=20,row=0,column=1)
       self.email= Label(root, text= "Email", font=("Helvetica",24))
       self.email.grid(pady=20, row= 1,column=0)
       self.email_input = Entry(root,bg="black")
       self.email_input.grid(pady=20,row=1,column=1)
       
       self.password= Label(root, text= "Password", font=("Helvetica",24))
       self.password.grid(pady=20, row= 2,column=0)
       self.password_input = Entry(root,bg="black")
       self.password_input.grid(pady=20,row=2,column=1)
       
       self.confirm_password= Label(root, text= "Confirm Password", font=("Helvetica",24))
       self.confirm_password.grid(pady=20, row= 3,column=0)
       self.confirm_password_input = Entry(root,bg="black")
       self.confirm_password_input.grid(pady=20,row=3,column=1)
       
       send = Button(root,text="Send", font=("Helvetica",24),bg="cyan",justify= "center", command= self.check)
       send.grid(row=4,column=0)
    #Check inputs
    def check(self):
        self.user = self.username_input.get()
        self.e = self.email_input.get()
        self.code = self.password_input.get()
        self.confirm_code = self.confirm_password_input.get()
        self.result = Label(text = f"User: {self.user}, Email : {self.e}, Password : {self.code}, Confirmed Password : {self.confirm_code}")
        self.result.grid(row=5)
        Toplevel(ConfirmationPage(self))
class ConfirmationPage(Frame):
    def __init__(self, parent, *args, **kwargs):
        Frame.__init__(self, parent, *args, **kwargs)
        self.parent = parent
        self.label = Label(self, text="Congratulations! You succesfully created an account!",bg="white", font=("Helvetica",24))
        self.label.grid(pady=20,column=0,row=0)
if __name__ == "__main__":

    root = Tk()
    root.geometry("400x500")
    root.title("Formulaire")
    root.config(bg="#f0f0f0")
    MainForm(root)
    root.mainloop()
