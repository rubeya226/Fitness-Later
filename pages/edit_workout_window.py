import customtkinter as ck
from components.workout_structures import planned_exercise
from CTkMessagebox import CTkMessagebox


class Edit_Workout_Window:
        def __init__(self, w, planner, page):
            self.w = w
            self.planner = planner
            self.page = page
        
            # create top window
            self.window = ck.CTkToplevel()
            self.window.geometry('900x450')
            self.window.title('Edit Workout')
            self.window.wait_visibility() 
            self.window.grab_set()

            # self.tabview = ck.CTkTabview(self.window)
            # self.tabview.pack(fill='both', expand=True)

            # self.workout_tab = self.tabview.add("Workout")
            # self.logged_tab = self.tabview.add('Logged')

            # Workout Tab
            self.name_frame = ck.CTkFrame(self.window)
            self.name_frame.pack(fill='x', padx=10, pady=10)

            self.name_label = ck.CTkLabel(self.name_frame, text='Workout Name:', font=('Arial', 16, 'bold'))
            self.name_label.pack(side='left', padx=10)

            # allow access to it when needed
            self.name = ck.CTkEntry(self.name_frame)
            self.name.insert(0, w.name)
            self.name.pack(side='left', padx=10)

            self.exercises_frame = ck.CTkFrame(self.window)
            self.exercises_frame.pack(fill='x', padx=10, pady=10)

            self.exercises_label = ck.CTkLabel(self.exercises_frame, text="Exercises:", font=('Arial', 16, 'bold'))
            self.exercises_label.pack(side='left', padx=10, pady=10)

            self.exercises_entries = [] # array of tuples with name entry and array of check boxes
            self.options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
            for e in w.exercises:
                frame = ck.CTkFrame(self.exercises_frame)
                frame.pack(fill='x')

                e_name = ck.CTkEntry(frame)
                e_name.insert(0,e.name)
                e_name.pack(side='left')

                checkbox_vars = []

                tags_frame = ck.CTkFrame(frame)
                tags_frame.pack(side='left')

                # display all check boxes
                for i, option in enumerate(self.options):
                    # if the exercises all ready has tags set them
                    initial_value = 'on' if option.lower() in [t.lower() for t in e.tags] else 'off'
                    var = ck.StringVar(value=initial_value)
                    checkbox = ck.CTkCheckBox(tags_frame, text=option, variable=var, onvalue='on', offvalue='off')
                    checkbox.pack(side='left')
                    checkbox_vars.append(var)

                self.exercises_entries.append((e_name, checkbox_vars))

                def make_remove_command(f, entry):
                    def remove():
                        f.destroy()
                        if entry in self.exercises_entries:
                            self.exercises_entries.remove(entry)
                    return remove

                remove_button = ck.CTkButton(frame, text='Remove', command=make_remove_command(frame, (e_name, checkbox_vars)))
                remove_button.pack(side='right')

            
            self.add_exercises_button = ck.CTkButton(self.exercises_frame, text='Add', command=self.add_e)
            self.add_exercises_button.pack(side='bottom')

            self.scheduling_frame = ck.CTkFrame(self.window)
            self.scheduling_frame.pack(fill='x', padx=10, pady=10)

            self.scheduling_label = ck.CTkLabel(self.scheduling_frame, text='Schedule:', font=('Arial', 16, 'bold'))
            self.scheduling_label.pack(side='left', padx=10)

            # check workout for existing scheduling and display values
            self.is_recurring = ck.StringVar(value='on' if w.schedule and w.schedule.is_recurring else 'off')
            
            self.days_of_week_frame = None
            self.time_frame = None
            self.recurring_frame = None

            # if scheduled check box and open
            self.scheduling_var = ck.StringVar(value='on' if w.schedule else 'off')
            self.scheduling_checkbox = ck.CTkCheckBox(self.scheduling_frame, text="Scheduling Toggle", command=self.render_scheduling, variable=self.scheduling_var, onvalue='on', offvalue='off')
            self.scheduling_checkbox.pack(side='right', padx=10)
            self.render_scheduling()


            self.buttons_frame = ck.CTkFrame(self.window)
            self.buttons_frame.pack(fill='x', padx=10, pady=10)

            self.save_button = ck.CTkButton(self.buttons_frame, text='Save', command=self.save)
            self.save_button.pack(side='left')

            self.cancel_button = ck.CTkButton(self.buttons_frame, text='Cancel', command=self.window.destroy)
            self.cancel_button.pack(side='right')


            # Logged Tab

            # options = [f'{i+1}: {log.date}' for i, log in enumerate(w.logged_workouts)] if not len(w.logged_workouts) == 0 else ["No Logged Workouts"]
            # self.menu_frame = ck.CTkFrame(self.logged_tab)
            # self.menu_frame.pack(fill='x')

            # self.entries = {}

            # self.logged_menu = ck.CTkOptionMenu(self.menu_frame, values=options, command=self.render_logged)
            # self.logged_menu.pack()

            # self.logged_exercises_frame = ck.CTkFrame(self.logged_tab)
            # self.logged_exercises_frame.pack(fill='x')


        def save(self):
                # get all values
                # self.flush_entries()
                name = self.name.get().strip()
                days = None
                time = None
                recurring = None
                exercises = []

                # set scheduling if on
                if self.scheduling_var.get() == 'on':
                    days = self.days_of_week_entry.get().strip()
                    time = self.time_entry.get().strip()
                    if self.is_recurring.get() == 'on':
                        recurring = True
                    else:
                        recurring = False
                
                # get all selected check boxes for a given exercises
                def get_checkboxes(vars):
                    selected = []
                    for i, var in enumerate(vars):
                        if var.get() == 'on':
                            selected.append(self.options[i])
                    return selected

                # unpack exercise name and checkboxes and create exercises object
                for n, v in self.exercises_entries:
                    if n.get().strip():
                        p = planned_exercise(
                            name=n.get().strip(),
                            tags=get_checkboxes(v),
                            sets=None,
                            reps=None
                        )
                        exercises.append(p)
                
                # for index, exercise_entries in self.entries.items():
                #     workout_entry = self.w.logged_workouts[index]
                #     for e in workout_entry.exercises:
                #         if e.name in exercise_entries:
                #             sets_value, reps_value = exercise_entries[e.name]

                #             try:
                #                 sets_completed = int(sets_value)
                #                 reps_completed = int(reps_value)
                #             except ValueError:
                #                 CTkMessagebox(title="Invalid Input", message=f"'{e.name}' has a non number value.")
                #                 return

                #             # check that entries are positive
                #             if sets_completed < 0 or reps_completed < 0:
                #                 CTkMessagebox(title="Invalid Input", message=f"'{e.name}' has a negative value.")
                #                 return

                #             e.sets_completed = sets_completed
                #             e.reps_completed = reps_completed
                            
                if self.planner.replace_workout(name, self.w.id, exercises, days, time, recurring, self.w.logged_workouts):
                    # if saved clear window and rerender workouts
                    self.window.destroy()
                    self.page.remove_widgets()
                    self.page.create_widgets()
                else:
                    CTkMessagebox(self.window, title='Error', message='Error saving workout', icon='cancel', option_1='OK')

        def add_e(self): # same as above but called by add button
                frame = ck.CTkFrame(self.exercises_frame)
                frame.pack(fill='x')

                e_name = ck.CTkEntry(frame, placeholder_text='Exercises name...')
                e_name.pack(side='left')

                options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
                checkbox_vars = []

                tags_frame = ck.CTkFrame(frame)
                tags_frame.pack(side='left')

                for i, option in enumerate(options):
                    var = ck.StringVar(value='off')
                    checkbox = ck.CTkCheckBox(tags_frame, text=option, variable=var, onvalue='on', offvalue='off')
                    checkbox.pack(side='left')
                    checkbox_vars.append(var)
                
                self.exercises_entries.append((e_name, checkbox_vars))

                remove_button = ck.CTkButton(frame, text='Remove', command=frame.destroy)
                remove_button.pack(side='right')

        def render_scheduling(self):
                if self.scheduling_var.get() == 'on':
                    self.days_of_week_frame = ck.CTkFrame(self.scheduling_frame)
                    self.days_of_week_frame.pack(fill='x')

                    self.days_of_week_label = ck.CTkLabel(self.days_of_week_frame, text='Days of Week:')
                    self.days_of_week_label.pack(side='left', padx=10)

                    self.days_of_week_entry = ck.CTkEntry(self.days_of_week_frame, placeholder_text="Days of week...")
                    if self.w.schedule: self.days_of_week_entry.insert(0,self.w.schedule.days_of_week)
                    self.days_of_week_entry.pack(side='right')

                    self.time_frame = ck.CTkFrame(self.scheduling_frame)
                    self.time_frame.pack(fill='x')

                    self.time_label = ck.CTkLabel(self.time_frame, text='Time:')
                    self.time_label.pack(side='left', padx=10)

                    self.time_entry = ck.CTkEntry(self.time_frame, placeholder_text="Time...")
                    if self.w.schedule: self.time_entry.insert(0,self.w.schedule.time)
                    self.time_entry.pack(side='right')

                    self.recurring_frame = ck.CTkFrame(self.scheduling_frame)
                    self.recurring_frame.pack(fill='x')

                    self.recurring_label = ck.CTkLabel(self.recurring_frame, text='Recurring:')
                    self.recurring_label.pack(side='left', padx=10)

                    self.recurring_entry = ck.CTkCheckBox(self.recurring_frame, text='', variable=self.is_recurring, onvalue='on', offvalue='off')
                    self.recurring_entry.pack(side='right')
                else:
                    if self.days_of_week_frame:
                        self.days_of_week_frame.destroy()
                        self.days_of_week_frame = None

                    if self.time_frame:
                        self.time_frame.destroy()
                        self.time_frame = None

                    if self.recurring_frame:
                        self.recurring_frame.destroy()
                        self.recurring_frame = None

        # def clear_logged_workout_section(self):
        #      for w in self.logged_exercises_frame.winfo_children():
        #           w.destroy()

        # def flush_entries(self):
        #     for index, exercise_entries in self.entries.items():
        #         for e_name, entry in exercise_entries.items():
        #             if not isinstance(entry[0], str):  # only flush live widgets
        #                 sets_entry, reps_entry = entry
        #                 try:
        #                     self.entries[index][e_name] = (sets_entry.get().strip(), reps_entry.get().strip())
        #                 except Exception:
        #                     pass

        # def render_logged(self, date):
        #     if date == 'No Logged Workouts':
        #         return
        #     else:
        #         self.flush_entries()
        #         self.clear_logged_workout_section()
        #         index = int(date.split(':')[0]) - 1
        #         workout_entry = self.w.logged_workouts[index]
        #         exercises = workout_entry.exercises

        #         name = ck.CTkLabel(self.logged_exercises_frame, text=f'{self.w.name}: {workout_entry.date}', font=('Arial', 16, 'bold'))
        #         name.pack(anchor='w')

        #         exercises_frame = ck.CTkFrame(self.logged_exercises_frame)
        #         exercises_frame.pack(fill='x', padx=10, pady=10)

        #         exercises_label = ck.CTkLabel(exercises_frame, text="Exercises:", font=('Arial', 16, 'bold'))
        #         exercises_label.pack(side='left', padx=10)

        #         for e in exercises:
        #             row = ck.CTkFrame(exercises_frame)
        #             row.pack(fill='x', pady=5)

        #             label = ck.CTkLabel(row, text=e.name, font=('Arial',14))
        #             label.pack(side='left', padx=10)

        #             reps_entry = ck.CTkEntry(row, width=80)
        #             reps_entry.insert(0, e.reps_completed)
        #             reps_entry.pack(side='right', padx=10)

        #             reps_label = ck.CTkLabel(row, text='Reps:', font=('Arial', 14))
        #             reps_label.pack(side='right', padx=(10, 1))
                    
        #             sets_entry = ck.CTkEntry(row, width=80)
        #             sets_entry.insert(0, e.sets_completed)
        #             sets_entry.pack(side='right', padx=10)

        #             sets_label = ck.CTkLabel(row, text='Sets:', font=('Arial', 14))
        #             sets_label.pack(side='right', padx=(10, 1))

        #             if index not in self.entries:
        #                 self.entries[index] = {}
        #             self.entries[index][e.name] = (sets_entry, reps_entry)
                   


