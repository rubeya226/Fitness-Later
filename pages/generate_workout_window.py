import customtkinter as ck
from CTkMessagebox import CTkMessagebox


class Generate_Workout_Window:
    def __init__(self, catalog, callback):
        self.catalog = catalog
        self.callback = callback

        self.window = ck.CTkToplevel()
        self.window.geometry('500x400')
        self.window.title("Generate Workout")
        self.window.wait_visibility()
        self.window.grab_set()

        self.length_label = ck.CTkLabel(self.window, text='Enter Length of Workout to Generate:', font=("Arial", 16, 'bold'))
        self.length_label.pack()

        self.length = ck.CTkEntry(self.window, placeholder_text='Enter Number...')
        self.length.pack()

        self.tags_label = ck.CTkLabel(self.window, text='Selects Tags to Include in Workout', font=('Arial', 16, 'bold'))
        self.tags_label.pack(pady=10)

        self.tags_frame = ck.CTkFrame(self.window)
        self.tags_frame.pack()

        options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
        self.checkbox_vars = []
        for i, option in enumerate(options):
            var = ck.StringVar(value='off')
            checkbox = ck.CTkCheckBox(self.tags_frame, text=option, variable=var, onvalue='on', offvalue='off')
            checkbox.pack()
            self.checkbox_vars.append(var)

        self.generate_button = ck.CTkButton(self.window, text="Generate", command=self.submit)
        self.generate_button.pack(pady=10)
        
        self.cancel_button = ck.CTkButton(self.window, text="Cancel", command=self.window.destroy)
        self.cancel_button.pack()


    def submit(self):
        options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
        def get_checkboxes(vars):
                selected = []
                for i, var in enumerate(vars):
                    if var.get() == 'on':
                        selected.append(options[i])
                return selected
    
        try:
            tags = get_checkboxes(self.checkbox_vars)
            length = int(self.length.get())

            exercises = self.catalog.generate_workout(tags, length)
            self.callback(exercises)
            self.window.destroy()

        except ValueError:
            CTkMessagebox(self.window, title='Error', message='Enter A Valid Number', icon='cancel', option_1='OK')

