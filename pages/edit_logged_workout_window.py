import customtkinter as ck
from components.workout_structures import planned_exercise
from CTkMessagebox import CTkMessagebox
from datetime import datetime

class Edit_Logged_Workout_Window:
    def __init__(self, workout, logged_workout, planner, page):
        self.workout = workout
        self.logged_workout = logged_workout
        self.planner = planner
        self.page = page
        
        # popup window
        self.window = ck.CTkToplevel()
        self.window.geometry('900x450')
        self.window.title('Edit Logged Workout')
        self.window.wait_visibility() 
        self.window.grab_set()

        # title
        self.name_frame = ck.CTkFrame(self.window)
        self.name_frame.pack(fill='x', padx=10, pady=10)

        date_str = datetime.strptime(logged_workout.date, "%Y-%m-%d").strftime("%b. %d, %Y")
        self.name_label = ck.CTkLabel(self.name_frame, text=f'{workout.name}: {date_str}', font=('Arial', 16, 'bold'))
        self.name_label.pack(side='left', padx=10)

        # exercises
        self.exercises_frame = ck.CTkFrame(self.window)
        self.exercises_frame.pack(fill='x', padx=10, pady=10)
        
        self.exercises_label = ck.CTkLabel(self.exercises_frame, text="Exercises:", font=('Arial', 16, 'bold'))
        self.exercises_label.pack(side='left', padx=10)

        # this will store tuples holding the modified exercise entries: (sets, reps)
        self.entries = {}

        # cycle through each exercise, display stored sets/reps, and accept new input for sets/reps
        for e in logged_workout.exercises:
            row = ck.CTkFrame(self.exercises_frame)
            row.pack(fill='x', pady=5)

            label = ck.CTkLabel(row, text=e.name, font=('Arial',14))
            label.pack(side='left', padx=10)

            # reps
            reps_entry = ck.CTkEntry(row, width=80)
            reps_entry.insert(0, e.reps_completed)
            reps_entry.pack(side='right', padx=10)

            sets_label = ck.CTkLabel(row, text='Reps:', font=('Arial', 14))
            sets_label.pack(side='right', padx=(10, 1))
            
            # sets
            sets_entry = ck.CTkEntry(row, width=80)
            sets_entry.insert(0, e.sets_completed)
            sets_entry.pack(side='right', padx=10)

            sets_label = ck.CTkLabel(row, text='Sets:', font=('Arial', 14))
            sets_label.pack(side='right', padx=(10, 1))

            # add the exercise and the tuple containing sets and reps
            self.entries[e.name] = (sets_entry, reps_entry)

        # buttons
        self.buttons_frame = ck.CTkFrame(self.window)
        self.buttons_frame.pack(fill='x', padx=10, pady=10)

        ck.CTkButton(self.buttons_frame, text='Save', command=self.save).pack(side='left')
        ck.CTkButton(self.buttons_frame, text='Cancel', command=self.window.destroy).pack(side='right')
    
    def save(self):
        for e in self.logged_workout.exercises:
            if e.name in self.entries:
                sets_entry, reps_entry = self.entries[e.name]

                # collect the sets and reps completed unless a non-number
                try:
                    sets_completed = int(sets_entry.get().strip())
                    reps_completed = int(reps_entry.get().strip())
                except ValueError:
                    CTkMessagebox(title="Invalid Input", message=f"'{e.name}' has a non number value.")
                    return

                # check that entries are positive
                if sets_completed < 0 or reps_completed < 0:
                    CTkMessagebox(title="Invalid Input", message=f"'{e.name}' has a negative value.")
                    return

                e.sets_completed = sets_completed
                e.reps_completed = reps_completed

        self.planner.save()
        self.page.remove_widgets()
        self.page.create_widgets()
        self.window.destroy()