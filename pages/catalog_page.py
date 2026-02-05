import customtkinter as ck

class Catalog_Page:
    def __init__(self, page, static, custom):
        self.list = static + custom
        self.parent = page
        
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

        self.main_frame = ck.CTkScrollableFrame(page)
        self.main_frame.pack(fill='both', expand=True)

        self.main_frame.grid_columnconfigure((0,1,2), weight=1)

        self.create_exercise_widgets()

    def create_exercise_widgets(self):
        for i, e in enumerate(self.list):
            row = i // 3
            col = i % 3

            frame = ck.CTkFrame(self.main_frame, height=70, fg_color='#333333')
            frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

            frame.grid_propagate(False)

            ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

            ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

            ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)

    def unrender_list(self):
        for w in self.main_frame.winfo_children():
            w.destroy()


    def filter_search(self, tag):
        if tag == 'All':
            self.unrender_list()
            self.create_exercise_widgets()
        elif tag == 'Custom':
            self.unrender_list()
            i = 0
            for e in self.list:
                if e.custom:
                    row = i // 3
                    col = i % 3
                    frame = ck.CTkFrame(self.main_frame, height=70, fg_color='#333333')
                    frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

                    frame.grid_propagate(False)

                    ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)
                    i += 1
        else:
            self.unrender_list()
            i = 0
            for e in self.list:
                if tag.lower() in e.tags:
                    row = i // 3
                    col = i % 3
                    frame = ck.CTkFrame(self.main_frame, height=70, fg_color='#333333')
                    frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

                    frame.grid_propagate(False)

                    ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

                    ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)
                    i += 1
    
    def search(self):
        self.unrender_list()
        string = self.search_box.get().strip()
        i = 0
        for e in self.list:
            if string.lower() in e.name.lower():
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
        pass

    
