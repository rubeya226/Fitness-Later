import customtkinter as ck
from components.Catalog import Catalog
from CTkMessagebox import CTkMessagebox

class Catalog_Page:
    def __init__(self, page, catalog):
        # pointers to objects
        self.list = catalog.static_exercises + catalog.custom_exercises
        self.parent = page
        self.catalog = catalog
        
        # bar for search and filtering actions
        self.filter_bar = ck.CTkFrame(page, height=100)
        self.filter_bar.pack(fill='x')

        self.search_box = ck.CTkEntry(self.filter_bar, placeholder_text='Search...')
        self.search_box.pack(side='left', padx=10)
        self.search_button = ck.CTkButton(self.filter_bar, text="Search", command=self.search)
        self.search_button.pack(side='left', padx=10)

        values = ['All','Arms', 'Chest', 'Core', 'Legs', 'Cardio', 'Custom']
        self.filer_tags = ck.CTkOptionMenu(self.filter_bar, values=values, command=self.filter_search)
        self.filer_tags.pack(side='left', padx=10)
        self.filer_tags.set('All')

        self.custom_button = ck.CTkButton(self.filter_bar, text='Add Exercise', command=self.create_custom)
        self.custom_button.pack(side='right', padx=10)

        # frame for all exercises to render in
        self.main_frame = ck.CTkScrollableFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        
        # set to 3 columns of even size
        self.main_frame.grid_columnconfigure((0,1,2), weight=1)

        self.create_exercise_widgets()

    def refresh_list(self):
        self.list = self.catalog.static_exercises + self.catalog.custom_exercises

    def create_exercise_widgets(self):
        self.refresh_list() # update list for changes
        self.unrender_list() # remove current rendering
        for i, e in enumerate(self.list):
            # place in grid 
            row = i // 3
            col = i % 3

            frame = ck.CTkFrame(self.main_frame, height=70, fg_color=('#cfcfcf','#333333'))
            frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

            # allow it to grow with window
            frame.grid_propagate(False)

            ck.CTkLabel(frame, text=e.name, wraplength=200, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

            ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

            ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)

    def unrender_list(self):
        for w in self.main_frame.winfo_children():
            w.destroy()


    def filter_search(self, tag):
        self.refresh_list() # update list for changes
        self.unrender_list() # clear current array
        if tag == 'All': # render all
            self.create_exercise_widgets()
        elif tag == 'Custom': # render custom
            i = 0
            for e in self.list:
                if e.custom:
                    row = i // 3
                    col = i % 3
                    frame = ck.CTkFrame(self.main_frame, height=70, fg_color=('#cfcfcf','#333333'))
                    frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

                    frame.grid_propagate(False)

                    ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)
                    i += 1
        else: # render by tag
            i = 0
            for e in self.list:
                if tag.lower() in [ t.lower() for t in e.tags]:
                    row = i // 3
                    col = i % 3
                    frame = ck.CTkFrame(self.main_frame, height=70, fg_color=('#cfcfcf','#333333'))
                    frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

                    frame.grid_propagate(False)

                    ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)
                    i += 1
    
    def search(self):
        self.refresh_list()
        self.unrender_list()
        string = self.search_box.get().strip() # search query
        i = 0
        for e in self.list:
            if string.lower() in e.name.lower(): # if string matches part of name
                row = i // 3
                col = i % 3
                frame = ck.CTkFrame(self.main_frame, height=70, fg_color='#333333')
                frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

                frame.grid_propagate(False)

                ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

                ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)
                i += 1


    def create_custom(self):
        def submit(): # function for saving exercise
            if name.get() is None: # error is no name is provided
                CTkMessagebox(window, title='Error', message='Please Enter A Title...', icon='cancel', option_1='OK')
            else:
               if self.catalog.create_custom_exercise(name.get().strip(), get_checkboxes(), desc.get("1.0", "end-1c").strip()):
                   # close window
                   window.destroy()
                   # update list and rerender 
                   self.list = self.catalog.static_exercises + self.catalog.custom_exercises
                   self.create_exercise_widgets()
                   return True
               else:
                   CTkMessagebox(window, title='Error', message='Name already used.', icon='cancel', option_1='OK')
        
        # returns all checkboxes selected for tags
        def get_checkboxes():
            selected = []
            for i, var in enumerate(checkbox_vars):
                if var.get() == 'on':
                    selected.append(options[i])
            return selected
        
        # window creation, sizing, title and bring it to foreground
        window = ck.CTkToplevel()
        window.geometry('600x450')
        window.title('Create Exercise')
        window.wait_visibility()
        window.grab_set()

        name_label = ck.CTkLabel(window, text='Enter a Title:', font=('Arial', 16, 'bold'))
        name_label.pack()
        name = ck.CTkEntry(window, placeholder_text='Title...')
        name.pack()

        options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
        checkbox_vars = []
        tag_label = ck.CTkLabel(window, text="Select Tags for Exercise:", font=('Arial', 16, 'bold'))
        tag_label.pack()

        tags_frame = ck.CTkFrame(window)
        tags_frame.pack()

        # display all tags
        for i, option in enumerate(options):
            var = ck.StringVar(value='off')
            checkbox = ck.CTkCheckBox(tags_frame, text=option, variable=var, onvalue='on', offvalue='off')
            checkbox.pack(side='left', padx=5)
            checkbox_vars.append(var)


        desc_label = ck.CTkLabel(window, text='Enter description:', font=('Arial', 16, 'bold'))
        desc_label.pack()
        desc = ck.CTkTextbox(window)
        desc.pack()

        create_button = ck.CTkButton(window, text='Create Exercise', command=submit).pack(pady=5)
        cancel_button = ck.CTkButton(window, text='Cancel', command=window.destroy).pack(pady=5)


    
