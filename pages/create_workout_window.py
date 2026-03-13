import customtkinter as ck
from components.workout_structures import planned_exercise
from CTkMessagebox import CTkMessagebox
from pages.generate_workout_window import Generate_Workout_Window

class Create_Workout_Window:
    def __init__(self, planner, page, catalog):
            self.planner = planner
            self.page = page
            self.catalog = catalog
        
            # create top window
            self.window = ck.CTkToplevel()
            self.window.geometry('900x450')
            self.window.title('Add Workout')
            self.window.wait_visibility()
            self.window.grab_set()

            self.name_frame = ck.CTkFrame(self.window)
            self.name_frame.pack(fill='x', padx=10, pady=10)

            self.name_label = ck.CTkLabel(self.name_frame, text='Workout Name:', font=('Arial', 16, 'bold'))
            self.name_label.pack(side='left', padx=10)

            # allow access to it when needed
            self.name = ck.CTkEntry(self.name_frame)
            self.name.pack(side='left', padx=10)

            self.exercises_frame = ck.CTkFrame(self.window)
            self.exercises_frame.pack(fill='x', padx=10, pady=5)

            self.exercises_label = ck.CTkLabel(self.exercises_frame, text="Exercises:", font=('Arial', 16, 'bold'))
            self.exercises_label.pack(side='left', padx=10)

            self.exercises_entries = [] # array of tuples with name entry and array of check boxes
            self.options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
            
            self.add_exercises_button = ck.CTkButton(self.exercises_frame, text='Add', command=self.add_e)
            self.add_exercises_button.pack(side='bottom')

            self.generate_button = ck.CTkButton(self.exercises_frame, text="Generate", command=self.generate_workout)
            self.generate_button.pack(side='bottom', pady=3)

            self.scheduling_frame = ck.CTkFrame(self.window)
            self.scheduling_frame.pack(fill='x', padx=10, pady=10)

            self.scheduling_label = ck.CTkLabel(self.scheduling_frame, text='Schedule:', font=('Arial', 16, 'bold'))
            self.scheduling_label.pack(side='left', padx=10)

            # check workout for existing scheduling and display values
            self.is_recurring = ck.StringVar(value='off')
            
            self.days_of_week_frame = None
            self.time_frame = None
            self.recurring_frame = None

            # if scheduled check box and open
            self.scheduling_var = ck.StringVar(value='off')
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

            if self.planner.add_workout(name, exercises, days, time, recurring):
                # if saved clear window and rerender workouts
                self.window.destroy()
                self.page.remove_widgets()
                self.page.create_widgets()
            else:
                CTkMessagebox(self.window, title='Error', message='Error saving workout', icon='cancel', option_1='OK')

    def add_e(self): # same as above but called by add button
            frame = ck.CTkFrame(self.exercises_frame)
            frame.pack(fill='x', pady=3)

            e_name = ck.CTkEntry(frame, placeholder_text='Exercises name...')
            e_name.pack(side='left', padx=5)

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
            remove_button.pack(side='right', pady=3)

    def render_scheduling(self):
            if self.scheduling_var.get() == 'on':
                self.days_of_week_frame = ck.CTkFrame(self.scheduling_frame)
                self.days_of_week_frame.pack(fill='x')

                self.days_of_week_label = ck.CTkLabel(self.days_of_week_frame, text='Days of Week:')
                self.days_of_week_label.pack(side='left', padx=10)

                self.days_of_week_entry = ck.CTkEntry(self.days_of_week_frame, placeholder_text="Days of week...")
                self.days_of_week_entry.pack(side='right')

                self.time_frame = ck.CTkFrame(self.scheduling_frame)
                self.time_frame.pack(fill='x')

                self.time_label = ck.CTkLabel(self.time_frame, text='Time:')
                self.time_label.pack(side='left', padx=10)

                self.time_entry = ck.CTkEntry(self.time_frame, placeholder_text="Time...")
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
    
    def generate_workout_callback(self, exercises):
        self.options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
        for e in exercises:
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


    def generate_workout(self):
        Generate_Workout_Window(self.catalog, self.generate_workout_callback) #add parameters
