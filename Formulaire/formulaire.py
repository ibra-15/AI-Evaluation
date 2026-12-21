from tkinter import *


class TransitionPage(Frame):
    def __init__(self, parent, *args, **kwargs):
        Frame.__init__(self, parent, *args, **kwargs)
        global root
        self.parent = parent
        for widget in root.winfo_children():
            widget.destroy()
        ConfirmationPage(self.parent)
        
         
class MainForm(Frame):
    def __init__(self, parent, *args, **kwargs):
       Frame.__init__(self, parent, *args, **kwargs)
    
       self.parent = parent
       self.username= Label(self, text= "Username", font=("Helvetica",24))
       self.username.grid(pady=20, row= 0,column=0)
       self.username_input = Entry(self,bg="black",fg="white")
       self.username_input.grid(pady=20,row=0,column=1)
       self.email= Label(self, text= "Email", font=("Helvetica",24))
       self.email.grid(pady=20, row= 1,column=0)
       self.email_input = Entry(self,bg="black",fg="white")
       self.email_input.grid(pady=20,row=1,column=1)
       
       self.password= Label(self, text= "Password", font=("Helvetica",24))
       self.password.grid(pady=20, row= 2,column=0)
       self.password_input = Entry(self,bg="black",fg="white")
       self.password_input.grid(pady=20,row=2,column=1)
       
       self.confirm_password= Label(self, text= "Confirm Password", font=("Helvetica",24))
       self.confirm_password.grid(pady=20, row= 3,column=0)
       self.confirm_password_input = Entry(self,bg="black",fg="white")
       self.confirm_password_input.grid(pady=20,row=3,column=1)
       
       send = Button(self,text="Send", font=("Helvetica",24),bg="cyan",justify= "center", command= self.check)
       send.grid(row=4,column=0)
    #Check inputs
    def check(self):
        self.user = self.username_input.get()
        self.e = self.email_input.get()
        self.code = self.password_input.get()
        self.confirm_code = self.confirm_password_input.get()
        self.result = Label(text = f"User: {self.user}, Email : {self.e}, Password : {self.code}, Confirmed Password : {self.confirm_code}")
        self.result.grid(row=5)
        TransitionPage(self.parent)
class ConfirmationPage(Frame):
    def __init__(self, parent, *args, **kwargs):
        Frame.__init__(self, parent, *args, **kwargs)
        
        self.parent = parent
        self.test = Label(self.parent,text = "Congratulation! You successfully connected!", font=("Helvetica",24))
        self.test.grid(row=5)

 

if __name__ == "__main__":

    root = Tk()
    root.geometry("400x500")
    root.title("Formulaire")
    root.config(bg="#f0f0f0")
    MainForm(root).grid()
    root.mainloop()
