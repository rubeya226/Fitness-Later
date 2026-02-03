import customtkinter as ck

class Home_page:
    def __init__(self,page, workouts):
        self.main_frame = ck.CTkFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=2)
        self.main_frame.columnconfigure(1, weight=1)

        self.tracking_frame = ck.CTkFrame(self.main_frame)
        self.tracking_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        self.tracking_frame_label = ck.CTkLabel(self.tracking_frame, text='Statistics:', font=('Arial',24,'bold'))
        self.tracking_frame_label.pack(anchor='w', padx=20, pady=10)

        self.workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)

        self.workout_widgets = []
        for w in workouts:
            widget = ck.CTkFrame(self.workouts_frame)