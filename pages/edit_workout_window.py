import customtkinter as ck
from components.workout_structures import planned_exercise
from CTkMessagebox import CTkMessagebox


class Edit_Workout_Window:
        def __init__(self, w, planner, page, catalog):
            self.w = w
            self.planner = planner
            self.page = page
            self.catalog = catalog
        
            # create top window
            self.window = ck.CTkToplevel()
            self.window.geometry('900x450')
            self.window.title('Edit Workout')
            self.window.grab_set()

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
                self.display_exercise(e.name, e.tags)
            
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
                                            
                if self.planner.replace_workout(name, self.w.id, exercises, days, time, recurring, self.w.logged_workouts):
                    # if saved clear window and rerender workouts
                    self.window.destroy()
                    self.page.remove_widgets()
                    self.page.create_widgets()
                else:
                    CTkMessagebox(self.window, title='Error', message='Error saving workout', icon='cancel', option_1='OK')


        def add_e(self):
            # popup window for searching and selecting an exercise from the catalog
            window = ck.CTkToplevel()
            window.geometry('400x500')
            window.title('Add Exercise')
            window.wait_visibility()
            window.grab_set()

            # search bar, tag filter, and search button
            search_frame = ck.CTkFrame(window)
            search_frame.pack(fill='x', padx=10, pady=10)

            search_entry = ck.CTkEntry(search_frame, placeholder_text='Search exercises...')
            search_entry.pack(side='left', padx=(0, 5), fill='x', expand=True)

            tag_var = ck.StringVar(value='All')
            tag_menu = ck.CTkOptionMenu(search_frame, values=['All', 'Arms', 'Chest', 'Core', 'Legs', 'Cardio'], variable=tag_var)
            tag_menu.pack(side='left', padx=(0, 5))

            search_button = ck.CTkButton(search_frame, text='Search', width=70, command=lambda: render_results())
            search_button.pack(side='left')

            # scrollable frame to display search results
            results_frame = ck.CTkScrollableFrame(window)
            results_frame.pack(fill='both', expand=True, padx=10, pady=5)

            all_exercises = self.catalog.static_exercises + self.catalog.custom_exercises

            def render_results():
                # clear previous results
                for w in results_frame.winfo_children():
                    w.destroy()
                
                # get the text from search bar and exercise tag
                search_text = search_entry.get().strip()
                selected_tag = tag_var.get()

                # filter by name and tag and display matching exercises
                for e in all_exercises:
                    name_match = search_text.lower() in e.name.lower()
                    tag_match = selected_tag == 'All' or selected_tag.lower() in [t.lower() for t in e.tags]
                    if name_match and tag_match:
                        row = ck.CTkFrame(results_frame)
                        row.pack(fill='x', pady=2)
                        ck.CTkLabel(row, text=e.name, font=('Arial', 13)).pack(side='left', padx=10)
                        tags = ', '.join(e.tags)
                        ck.CTkLabel(row, text=f'({tags})', font=('Arial', 13, 'italic')).pack(side='left')
                        ck.CTkButton(row, text='Add', width=50, command=lambda e=e: select(e, window)).pack(side='right', padx=5)

            # display the selected exercise and close the popup window
            def select(e, w):
                self.display_exercise(e.name, e.tags)
                w.destroy()

            render_results()

            # display a blank exercise and close the popup window
            def add_blank_e(w):
                self.display_exercise('', [])
                w.destroy()
            
            ck.CTkButton(window, text='Add Blank Exercise', command=lambda: add_blank_e(window)).pack(pady=5)
            ck.CTkButton(window, text='Cancel', command=window.destroy).pack(pady=5)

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

        def display_exercise(self, name, tags):
            frame = ck.CTkFrame(self.exercises_frame)
            frame.pack(fill='x', pady=3)

            e_name = ck.CTkEntry(frame)
            e_name.insert(0, name)
            e_name.pack(side='left', padx=5)

            checkbox_vars = []
            tags_frame = ck.CTkFrame(frame)
            tags_frame.pack(side='left')

            for i, option in enumerate(self.options):
                initial_value = 'on' if option.lower() in [t.lower() for t in tags] else 'off'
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
