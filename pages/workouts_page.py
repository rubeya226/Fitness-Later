import customtkinter as ck

class Workouts_Page:
    def __init__(self, page, workouts):
        self.main_frame = ck.CTkFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)

        self.unlogged_workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.unlogged_workouts_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        self.logged_workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.logged_workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)

        self.create_widgets(workouts)
    
    def create_widgets(self, list):
        for w in list:
            if w.date_logged:
                frame = ck.CTkFrame(self.logged_workouts_frame)
                frame.pack(fill='x', padx=5, pady=5)

                ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                ck.CTkButton(frame, text='Log', width=50).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Edit', width=50).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Delete', width=50).pack(side='right', padx=10, pady=5)

            if not w.date_logged:
                frame = ck.CTkFrame(self.unlogged_workouts_frame)
                frame.pack(fill='x', padx=5, pady=5)

                ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                ck.CTkButton(frame, text='Log', width=50).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Edit', width=50).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Delete', width=50).pack(side='right', padx=10, pady=5)