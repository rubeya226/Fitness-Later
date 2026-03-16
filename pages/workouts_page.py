import customtkinter as ck
from components.workout_structures import planned_exercise
from CTkMessagebox import CTkMessagebox
from pages.edit_workout_window import Edit_Workout_Window
from pages.edit_logged_workout_window import Edit_Logged_Workout_Window
from pages.create_workout_window import Create_Workout_Window
from pages.log_workout_window import Log_Workout_Window
from datetime import datetime

class Workouts_Page:
    def __init__(self, page, planner, catalog):
        # pointer to planner 
        self.planner = planner
        self.catalog = catalog
        
        # top frame holds the button and main_frame
        self.top_frame = ck.CTkFrame(page)
        self.top_frame.pack(fill='both', expand=True)

        self.button_frame = ck.CTkFrame(self.top_frame)
        self.button_frame.pack(fill="x")

        # divide page into two sections
        self.main_frame = ck.CTkFrame(self.top_frame)
        self.main_frame.pack(fill='both', pady=10, expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)

        self.add_button = ck.CTkButton(self.button_frame, text="Add Workout", command=self.add_workout)
        self.add_button.pack(side="left", padx=10, pady=10)

        self.unlogged_workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.unlogged_workouts_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        self.logged_workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.logged_workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)

        self.create_widgets()
    
    def remove_widgets(self):
        for w in self.unlogged_workouts_frame.winfo_children():
            w.destroy()
        for w in self.logged_workouts_frame.winfo_children():
            w.destroy()
    
    def create_widgets(self):
        self.remove_widgets()

        logged_workouts_label = ck.CTkLabel(self.logged_workouts_frame, text='Logged Workouts', font=('Arial', 16, 'bold'))
        logged_workouts_label.pack()

        unlogged_workouts_label = ck.CTkLabel(self.unlogged_workouts_frame, text='Workouts', font=('Arial', 16, 'bold'))
        unlogged_workouts_label.pack()
        for w in self.planner.workouts:
            # each workout, show on "Workouts" side
            frame = ck.CTkFrame(self.unlogged_workouts_frame, fg_color=('#cfcfcf','#333333'))
            frame.pack(fill='x', padx=5, pady=5)

            ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(side='left', padx=10)  

            # lambda functions to pass the given workout object to the functions
            ck.CTkButton(frame, text='Log', width=50, command=lambda w=w: self.log_workout(w)).pack(side='right', padx=10, pady=5)
            ck.CTkButton(frame, text='Edit', width=50, command=lambda w=w: self.edit_workout(w)).pack(side='right', padx=10, pady=5)
            ck.CTkButton(frame, text='Delete', width=50, command=lambda w=w: self.delete_workout(w)).pack(side='right', padx=10, pady=5)

            # if there are any logged workouts, show on "Logged Workouts" side (with date logged)
            if w.logged_workouts:
                outer_frame = ck.CTkFrame(self.logged_workouts_frame, fg_color=('#cfcfcf','#333333'))
                outer_frame.pack(fill='x', padx=5, pady=5)
                ck.CTkLabel(outer_frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=10, pady=5)

                for logged_w in w.logged_workouts:
                    entry_frame = ck.CTkFrame(outer_frame, fg_color=('#b0b0b0', '#444444'))
                    entry_frame.pack(fill='x', padx=10, pady=(0,5))

                    header = ck.CTkFrame(entry_frame, fg_color='transparent')
                    header.pack(fill='x', padx=2, pady=2)

                    def make_toggle(parent, btn, exercises):
                        is_open = False
                        details_frame = None

                        def toggle():
                            nonlocal is_open, details_frame
                            if is_open:
                                details_frame.destroy()
                                details_frame = None
                                is_open = False
                                btn.configure(text='▼')                            
                            else:
                                details_frame = ck.CTkFrame(parent, fg_color=('#a0a0a0', '#555555'))
                                details_frame.pack(fill='x', padx=(40,5), pady=5)

                                exercise_text = ""
                                for e in exercises:
                                    exercise_text += f"{e.name}: {e.sets_completed} sets x {e.reps_completed} reps\n"
                                
                                ck.CTkLabel(details_frame, text=exercise_text.strip(), font=('Arial', 11, 'italic'), justify='left').pack(anchor='w', padx=10, pady=5)

                                is_open = True
                                btn.configure(text='▲')

                        return toggle

                    toggle_btn = ck.CTkButton(header, text='▼', width=30, fg_color=('#a0a0a0', '#555555'))
                    toggle_btn.configure(command=make_toggle(entry_frame, toggle_btn, logged_w.exercises))
                    toggle_btn.pack(side='left', padx=5)

                    date_str = datetime.strptime(logged_w.date, "%Y-%m-%d").strftime("%b. %d, %Y")
                    ck.CTkLabel(header, text=f"Logged: {date_str}", font=('Arial', 12, 'bold')).pack(side='left', padx=10)  

                    ck.CTkButton(header, text='Edit', width=50, command=lambda w=w, logged_w=logged_w: self.edit_logged_workout(w, logged_w)).pack(side='right', padx=5, pady=5)
                    ck.CTkButton(header, text='Delete', width=50, command=lambda w=w, logged_w=logged_w: self.delete_logged_workout(w, logged_w)).pack(side='right', padx=5, pady=5)
            
    def edit_workout(self, w): 
        Edit_Workout_Window(w, self.planner, self, self.catalog)
    
    def edit_logged_workout(self, w, logged_w):
        Edit_Logged_Workout_Window(w, logged_w, self.planner, self)

    def log_workout(self, w):
        Log_Workout_Window(w, self.planner, self)

    def delete_workout(self, w):
        if self.planner.delete_workout(w.id):
            # if deleted update current list
            self.remove_widgets()
            self.create_widgets()
        else:
            CTkMessagebox(self.main_frame, title='Error', message='Error deleting workout', icon='cancel', option_1='OK')

    def delete_logged_workout(self, w, logged_w):

        if self.planner.delete_logged_workout(w, logged_w.logged_id):
            self.remove_widgets()
            self.create_widgets()
        else:
            CTkMessagebox(self.main_frame, title='Error', message='Error deleting logged workout', icon='cancel', option_1='OK')

    def add_workout(self):
        Create_Workout_Window(self.planner, self, self.catalog)