import customtkinter as ck 

class Home_page:
    def __init__(self,page, planner):
        self.planner = planner
        self.workouts = planner.workouts

        # home frame to split page into sections
        self.main_frame = ck.CTkFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=2, uniform='cols')
        self.main_frame.columnconfigure(1, weight=1, uniform='cols')

        # frame for all statistics 
        self.tracking_frame = ck.CTkFrame(self.main_frame)
        self.tracking_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        self.tracking_frame_label = ck.CTkLabel(self.tracking_frame, text='Statistics:', font=('Arial',24,'bold'))
        self.tracking_frame_label.pack(anchor='w', padx=20, pady=10)

        # frame for all workouts
        self.workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)

        self.workouts_frame_label = ck.CTkLabel(self.workouts_frame, text='Up Coming Workouts:', font=('Arial', 18, 'bold'))
        self.workouts_frame_label.pack(anchor='w', padx=10, pady=5)

        self.create_workout_widgets()

        
    def refresh_list(self):
        self.workouts = self.planner.workouts

    def unrender_widgets(self):
        for w in self.workouts_frame.winfo_children():
            w.destroy()

    def create_workout_widgets(self):
        self.refresh_list()
        self.unrender_widgets()
        # display workouts in order of net up
        for w in self.planner.get_workouts_in_order():
            if len(w.date_logged) == 0 or w.schedule.is_recurring:
                frame = ck.CTkFrame(self.workouts_frame)
                frame.pack(fill='x',pady=10)

                frame.grid_propagate(False)

                ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=10)

                # display all exercises
                for e in w.exercises:
                    ck.CTkLabel(frame, text=e.name).pack(anchor='w', padx=10)

                # if scheduled display it
                if w.schedule:
                   ck.CTkLabel(frame, text=w.schedule.days_of_week+', '+w.schedule.time).pack(anchor='w', padx=10)