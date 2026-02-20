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
            self.window.grab_set()

            self.name_frame = ck.CTkFrame(self.window)
            self.name_frame.pack(fill='x', padx=10, pady=10)

            self.name_label = ck.CTkLabel(self.name_frame, text=f'Workout Name: {workout.name}', font=('Arial', 16, 'bold'))
            self.name_label.pack(side='left', padx=10)

            # # allow access to it when needed
            # self.name = ck.CTkEntry(self.name_frame)
            # self.name.insert(0, workout.name)
            # salf.name.configure(state='disabled')
            # self.name.pack(side='left', padx=10)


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

                 entry = ck.CTkEntry(row, width=80)
                 entry.insert(0, '0')
                 entry.pack(side='right', padx=10)

                 sets_label = ck.CTkLabel(row, text='Sets:', font=('Arial', 14))
                 sets_label.pack(side='right', padx=(10, 1))

                 self.entries[exercise.name] = entry


            self.buttons_frame = ck.CTkFrame(self.window)
            self.buttons_frame.pack(fill='x', padx=10, pady=10)

            self.save_button = ck.CTkButton(self.buttons_frame, text='Save', command=self.save)
            self.save_button.pack(side='left')

            self.cancel_button = ck.CTkButton(self.buttons_frame, text='Cancel', command=self.window.destroy)
            self.cancel_button.pack(side='right')




        def save(self):
            today = date.today().isoformat()

            logged_exercises = []

            for name, entry in self.entries.items():
                value = entry.get().strip()
                sets_completed = 0

                # check that entry was an integer
                if not value.isdigit():
                     CTkMessagebox(title="Invalid Input", message=f"'{name}' has a non-integer value.")
                     logged_exercises.clear()
                     return
            
                sets_completed = int(value)

                # check that entry is positive
                if sets_completed < 0:
                     CTkMessagebox(title="Invalid Input", message=f"'{name}' has a negative value.")
                     logged_exercises.clear()
                     return
                
                # create and add each logged exercise with the inputted information
                logged_exercises.append(
                    logged_exercise(
                        name = name,
                        sets_completed = sets_completed
                    )
                )

            # create logged_workout_entry object and append to workout's logged_workout list
            # self.workout.logged_workouts.append(
            #      logged_workout_entry(
            #           date = today,
            #           exercises = logged_exercises
            #      )
            # )

            l = logged_workout_entry(
                 date = today,
                 exercises = logged_exercises
            )
            self.planner.log_workout(self.workout.id, l)
           
            self.page.remove_widgets()
            self.page.create_widgets()

            self.window.destroy()

