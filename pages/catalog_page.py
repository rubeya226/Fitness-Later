import customtkinter as ck

class Catalog_Page:
    def __init__(self, page, static, custom):
        self.main_frame = ck.CTkScrollableFrame(page)
        self.main_frame.pack(fill='both', expand=True)

        self.main_frame.grid_columnconfigure((0,1,2), weight=1)

        self.create_exercise_widgets(static+custom)

    def create_exercise_widgets(self, list):
        for i, e in enumerate(list):
            row = i // 3
            col = i % 3

            frame = ck.CTkFrame(self.main_frame, height=70, fg_color='#333333')
            frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

            frame.grid_propagate(False)

            ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

            ck.CTkLabel(frame, text=f'('+','.join(e.tags)+')', justify='left').pack(anchor='w', padx=5)

            ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc).pack(anchor='w', padx=5)




    
