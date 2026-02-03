import customtkinter as ck
from components.User import User


class Account_Page:
    def __init__(self, page, name, username, goal):
        self.main_frame = ck.CTkFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=2)
        self.main_frame.columnconfigure(1, weight=1)

        self.info_frame = ck.CTkFrame(self.main_frame)
        self.info_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        self.name = ck.CTkLabel(self.info_frame, text=name, justify='left', font=('Arial', 32, 'bold'))
        self.name.pack(anchor='w',padx=20, pady=10)

        self.username = ck.CTkLabel(self.info_frame, text=username, justify='left', font=('Arial', 24))
        self.username.pack(anchor='w', padx=20, pady=10)

        self.goal_label = ck.CTkLabel(self.info_frame, text='My Goal:', justify='left', font=('Arial',16,'bold'))
        self.goal_label.pack(anchor='w', padx=20, pady=10)

        self.goal = ck.CTkLabel(self.info_frame, justify='left', wraplength=400, text=goal)
        self.goal.pack(anchor='w', padx=20, pady=0)

        self.workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)
