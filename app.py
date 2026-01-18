# This will be the entry point into the app once we compile all the files into an executable
# should import from pages, components and io

import customtkinter

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.geometry('1000x600')
        self.title('Workout Planner and Tracker')

       

app = App()
app.mainloop()