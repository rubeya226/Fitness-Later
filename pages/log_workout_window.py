import customtkinter as ck
from components.workout_structures import logged_exercise, logged_workout_entry
from CTkMessagebox import CTkMessagebox
from datetime import date


class Log_Workout_Window:
        def __init__(self, workout, planner, page):
            self.workout = workout
            self.planner = planner
            self.page = page
       
            # popup window
            self.window = ck.CTkToplevel()
            self.window.geometry('900x450')
            self.window.title('Log Workout')
            self.window.wait_visibility() 
            self.window.grab_set()

            self.name_frame = ck.CTkFrame(self.window)
            self.name_frame.pack(fill='x', padx=10, pady=10)

            self.name_label = ck.CTkLabel(self.name_frame, text=f'{workout.name}', font=('Arial', 16, 'bold'))
            self.name_label.pack(side='left', padx=10)

            # frame for exercises
            self.exercises_frame = ck.CTkFrame(self.window)
            self.exercises_frame.pack(fill='x', padx=10, pady=10)

            self.exercises_label = ck.CTkLabel(self.exercises_frame, text="Exercises:", font=('Arial', 16, 'bold'))
            self.exercises_label.pack(side='left', padx=10)

            # store entries
            self.entries = {}

            for exercise in workout.exercises:
                row = ck.CTkFrame(self.exercises_frame)
                row.pack(fill='x', pady=5)

                label = ck.CTkLabel(row, text=exercise.name, font=('Arial',14))
                label.pack(side='left', padx=10)

                reps_entry = ck.CTkEntry(row, width=80)
                reps_entry.insert(0, '0')
                reps_entry.pack(side='right', padx=10)

                reps_label = ck.CTkLabel(row, text='Reps:', font=('Arial', 14))
                reps_label.pack(side='right', padx=(10, 1))
                
                sets_entry = ck.CTkEntry(row, width=80)
                sets_entry.insert(0, '0')
                sets_entry.pack(side='right', padx=10)

                sets_label = ck.CTkLabel(row, text='Sets:', font=('Arial', 14))
                sets_label.pack(side='right', padx=(10, 1))


                self.entries[exercise.name] = (sets_entry, reps_entry)


            self.buttons_frame = ck.CTkFrame(self.window)
            self.buttons_frame.pack(fill='x', padx=10, pady=10)

            self.save_button = ck.CTkButton(self.buttons_frame, text='Save', command=self.save)
            self.save_button.pack(side='left')

            self.cancel_button = ck.CTkButton(self.buttons_frame, text='Cancel', command=self.window.destroy)
            self.cancel_button.pack(side='right')



        def save(self):
            today = date.today().isoformat()

            logged_exercises = []

            for name, entries in self.entries.items():
                sets, reps = entries
                sets_value = sets.get().strip()
                reps_value = reps.get().strip()
                sets_completed = 0

                # check that entry was an integer
                if not sets_value.isdigit() or not reps_value.isdigit():
                     CTkMessagebox(title="Invalid Input", message=f"'{name}' has a non-integer value.")
                     logged_exercises.clear()
                     return
            
                sets_completed = int(sets_value)
                reps_completed = int(reps_value)

                # check that entry is positive
                if sets_completed < 0 or reps_completed < 0:
                     CTkMessagebox(title="Invalid Input", message=f"'{name}' has a negative value.")
                     logged_exercises.clear()
                     return
                
                # create and add each logged exercise with the inputted information
                logged_exercises.append(
                    logged_exercise(
                        name = name,
                        sets_completed = sets_completed,
                        reps_completed = reps_completed
                    )
                )

            l = logged_workout_entry(
                 date = today,
                 exercises = logged_exercises
            )
            self.planner.log_workout(self.workout.id, l)
           
            self.page.remove_widgets()
            self.page.create_widgets()

            self.window.destroy()

