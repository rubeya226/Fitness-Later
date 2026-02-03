import customtkinter as ck

class Catalog_Page:
    def __init__(self, page, static, custom):
        self.main_frame = ck.CTkScrollableFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.exercises = []

        for i, e in enumerate(static):
            row = i//3
            col = i%3

            frame = ck.CTkFrame(self.main_frame, height=70, fg_color='#333333')
            frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

            name = ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold'))
            name.pack(anchor='w', padx=5)

            tags = '('+','.join(e.tags)+')'
            tag = ck.CTkLabel(frame, text=tags, justify='left')
            tag.pack(anchor='w', padx=5)
                
            desc = ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc)
            desc.pack(anchor='w', padx=5)
        
        for i, e in enumerate(custom):
            row = i//3
            col = i%3

            frame = ck.CTkFrame(self.main_frame, height=70, fg_color='#333333')
            frame.grid(row=row, column=col, padx=5, pady=10, sticky='nsew')

            name = ck.CTkLabel(frame, text=e.name, font=('Arial', 16, 'bold'))
            name.pack(anchor='w', padx=5)

            tags = '('+','.join(e.tags)+')'
            tag = ck.CTkLabel(frame, text=tags, justify='left')
            tag.pack(anchor='w', padx=5)
                
            desc = ck.CTkLabel(frame, justify='left', wraplength=700, text=e.desc)
            desc.pack(anchor='w', padx=5)
