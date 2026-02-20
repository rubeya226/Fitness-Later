import customtkinter as ck

class Account_Page:
    def __init__(self, page, name, username, goal, planner):
        # pointer to Planner class
        self.planner = planner
        self.list = planner.workouts

        # home frame with grid set up to divide page into sections
        self.main_frame = ck.CTkFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=2, uniform='cols')
        self.main_frame.columnconfigure(1, weight=1, uniform='cols')

        # frame for holding all user info
        self.info_frame = ck.CTkFrame(self.main_frame)
        self.info_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        self.name = ck.CTkLabel(self.info_frame, text=name, font=('Arial', 32, 'bold'))
        self.name.pack(anchor='w',padx=20, pady=10)

        self.username = ck.CTkLabel(self.info_frame, text=username, font=('Arial', 24))
        self.username.pack(anchor='w', padx=20, pady=10)

        self.goal_label = ck.CTkLabel(self.info_frame, text='My Goal:', font=('Arial',16,'bold'))
        self.goal_label.pack(anchor='w', padx=20, pady=10)

        self.goal = ck.CTkLabel(self.info_frame, justify='left', wraplength=300, text=goal)
        self.goal.pack(anchor='w', padx=20, pady=0)

        # frame to hold up coming workouts
        self.workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)

        self.workouts_frame_label = ck.CTkLabel(self.workouts_frame, text='Up Coming Workouts:', font=('Arial', 18, 'bold'))
        self.workouts_frame_label.pack(anchor='w', padx=10, pady=5)

        self.create_workout_widgets()

    def refresh_list(self):
        self.list = self.planner.workouts

    def unrender_widgets(self):
        for w in self.workouts_frame.winfo_children():
            w.destroy()

    def create_workout_widgets(self):
        self.refresh_list()
        self.unrender_widgets()
        # create widgets based off returned list
        for w in self.planner.get_workouts_in_order():
            if len(w.logged_workouts) == 0 or w.schedule.is_recurring:
                frame = ck.CTkFrame(self.workouts_frame)
                frame.pack(fill='x',pady=10)

                frame.grid_propagate(False)

                ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=10)

                # display name of all exercises
                for e in w.exercises:
                    ck.CTkLabel(frame, text=e.name).pack(anchor='w', padx=10)

                # display schedule if it exists
                if w.schedule:
                   ck.CTkLabel(frame, text=w.schedule.days_of_week+', '+w.schedule.time).pack(anchor='w', padx=10)