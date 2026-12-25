from tkinter import *


global task_list
task_list = []

#Main page         
class Menu(Frame):
    def __init__(self, parent, *args, **kwargs):
       Frame.__init__(self, parent, *args, **kwargs)
       
       self.grid()
       self.parent = parent
       self.parent.title("Menu")

       self.options = ["Ajouter","Afficher","Quitter"]
       self.row =0
       self.column = 0
       for index in range(len(self.options)):
           self.option = Button(self,text= self.options[index],font=("Helvetica",24),bg="white",fg="gray20", command= lambda i=index: self.callAddPage(self.options[i]))
           self.option.grid(row=self.row,column=self.column)
           self.row+=1
    def callAddPage(self,action):
        global task_list
        
        if action == "Ajouter":
            print("Yo")
            
            for widget in root.winfo_children():
                widget.destroy()
            AddTaskPage(self.parent)
        elif action == "Afficher":
            print("Caca")
            if not task_list:
                print("No task have been created yet!")
                return
            for widget in root.winfo_children():
                            widget.destroy()
            ListTaskPage(self.parent)
        elif action == "Quitter":
            print("Left the program!")
            root.destroy()
    
#Add task Page
class AddTaskPage(Frame):
    def __init__(self, parent, *args, **kwargs):
        Frame.__init__(self, parent, *args, **kwargs)
        self.grid()
        self.parent = parent
        self.parent.title("+ Tasks")
        self.description = Label(self,text = "Add a new task",font=("Helvetica",24))
        self.description.grid(row=0,column=0)
        self.task = Entry(self, bg= "gray25",fg="white")
        self.task.grid(row=1,column=0)
        self.validate = Button(self,text="Create", font=("Helvetica",24), bg= "green yellow", command= lambda : self.create(self.task.get()))
        self.validate.grid(row=2,column=0)

        self.menu = Button(self,text="Return to menu",font=("Helvetica",24), bg= "green yellow", command= self.returnMenu)
        self.menu.grid(row=3,column=1)
    #task creation
    def create(self,task):
        global task_list

        if task in task_list:
            print("You already have this task in the list")

        elif all(x.isalpha() or x.isspace() or x.isdigit()for x in task)and task.strip():
            task_list.append(task)
            print(task_list)
            print("Successfully created the task")
        else:
            print("Fill it out with appropriate tasks")
            
    #Return to menu
    def returnMenu(self):
        for widget in root.winfo_children():
            widget.destroy()
        Menu(self.parent)

#Tasks Page
class ListTaskPage(Frame):
    def __init__(self, parent, *args, **kwargs):
        Frame.__init__(self, parent, *args, **kwargs)

        self.grid()
        self.parent = parent
        self.parent.title("Tasks")
        self.row =0
        self.menubtn = Button(self,text="Menu",font = ("Helvetica",24), bg= "green yellow", command= self.returnMenu )
        for tasks_index in range(len(task_list)):
            self.task= Label(self,text = task_list[tasks_index],font=("Helvetica",18), fg = "white")
            self.task.grid(row=self.row,column=0)
            self.updatebtn = Button(self,text= "Update", font = ("Helvetica",24), bg= "green yellow", command= lambda i=tasks_index : self.update(task_list[i]),)
            self.updatebtn.grid(row=self.row,column=1)
            self.deletebtn = Button(self,text= "Delete", font = ("Helvetica",24), bg= "green yellow", command= lambda i=tasks_index : self.delete(task_list[i]))
            self.deletebtn.grid(row=self.row,column=2)
            self.menubtn.grid(row= self.row + 1, column=1)
            self.row +=1
            
    #Update task
    def update(self,task):
        
        
        if task not in task_list:
            print("Task is not registered!")
        for widget in root.winfo_children():
            widget.destroy()
        UpdatePage(self.parent,task)
    #delete task
    def delete(self,task):
        
        if not task_list:
            print("No tasks to delete!")
            return
        for widget in root.winfo_children():
            widget.destroy()
        DeletePage(self.parent,task)

    #Return to menu
    def returnMenu(self):
        for widget in root.winfo_children():
            widget.destroy()
        Menu(self.parent)
#Update Page
class UpdatePage(Frame):
    def __init__(self, parent,task ,*args, **kwargs):
        Frame.__init__(self, parent, *args, **kwargs)
        
        self.grid()
        self.parent = parent
        self.parent.title("Update Task")
        self.description = Label(self,text = f"Update task {task}",font=("Helvetica",24))
        self.description.grid(row=0,column=0)
        self.task = Entry(self, bg= "gray25",fg="white")
        self.task.insert(0,task)
        self.task.grid(row=1,column=0)
        self.validate = Button(self,text="Update", font=("Helvetica",24), bg= "green yellow", command=  lambda : self.TaskList(self.task.get(),task))
        self.validate.grid(row=2,column=0)

        self.menu = Button(self,text="Return to menu",font=("Helvetica",24), bg= "green yellow", command=   self.returnMenu)
        self.menu.grid(row=3,column=1)

    def TaskList(self,newtask,oldtask):
        global task_list
        for widget in root.winfo_children():
            widget.destroy()
        if newtask in task_list and newtask.strip() != oldtask.strip():
            print("You already have this task in the list")
        
        elif all(x.isalpha() or x.isspace() or x.isdigit()for x in newtask)and newtask.strip():
            task_list = [newtask if x == oldtask else x for x in task_list]
            print(task_list)
            print("Successfully created the task")
        else:
            print("Fill it out with appropriate tasks")
        ListTaskPage(self.parent)

    #Return to menu
    def returnMenu(self):
        for widget in root.winfo_children():
            widget.destroy()
        Menu(self.parent)

#Delete Page
class DeletePage(Frame):
    def __init__(self, parent, task, *args, **kwargs):
        Frame.__init__(self,parent, *args, **kwargs)
        global task_list
        self.grid()
        self.parent = parent
        self.parent.title("Delete Task")
        task_list.remove(task)
        if task not in task_list:
            self.info = Label(self,text="Successfully deleted task!",font=("Helvetica",24), bg= "green yellow")
            
            self.info.grid(row=1,column=1)
            self.menu = Button(self,text="Return to menu",font=("Helvetica",24), bg= "green yellow", command= self.TaskList)
            self.menu.grid(row=3,column=1)
            
    def TaskList(self):
    
        for widget in root.winfo_children():
            widget.destroy()
        if not task_list:
            Menu(self.parent)
            return
        ListTaskPage(self.parent)
if __name__ == "__main__":

    root = Tk()
    root.geometry("400x500")
    root.title("Formulaire")
    root.config(bg="#f0f0f0")
    Menu(root)
    root.mainloop()
