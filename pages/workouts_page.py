import customtkinter as ck
from components.workout_structures import planned_exercise
from CTkMessagebox import CTkMessagebox

class Workouts_Page:
    def __init__(self, page, planner):
        # pointer to planner 
        self.planner = planner
        
        # divide page into two sections
        self.main_frame = ck.CTkFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)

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
        for w in self.planner.workouts:
            if w.date_logged:
                frame = ck.CTkFrame(self.logged_workouts_frame)
                frame.pack(fill='x', padx=5, pady=5)

                ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)

                # lambda functions to pass the given workout object to the functions
                ck.CTkButton(frame, text='Log', width=50, command=lambda w=w: self.log_workout(w)).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Edit', width=50, command=lambda w=w: self.edit_workout(w)).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Delete', width=50, command=lambda w=w: self.delete_workout(w)).pack(side='right', padx=10, pady=5)

            if not w.date_logged:
                frame = ck.CTkFrame(self.unlogged_workouts_frame)
                frame.pack(fill='x', padx=5, pady=5)

                ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=5)
                # lambda functions to pass the given workout object to the functions
                ck.CTkButton(frame, text='Log', width=50, command=lambda w=w: self.log_workout(w)).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Edit', width=50, command=lambda w=w: self.edit_workout(w)).pack(side='right', padx=10, pady=5)
                ck.CTkButton(frame, text='Delete', width=50, command=lambda w=w: self.delete_workout(w)).pack(side='right', padx=10, pady=5)

    def edit_workout(self, w): # WILL BECOME OWN CLASS AT SOME POINT
        # create top window
        window = ck.CTkToplevel()
        window.geometry('900x450')
        window.title('Edit Workout')
        window.grab_set()

        name_frame = ck.CTkFrame(window)
        name_frame.pack(fill='x', padx=10, pady=10)

        name_label = ck.CTkLabel(name_frame, text='Workout Name:', font=('Arial', 16, 'bold'))
        name_label.pack(side='left', padx=10)

        # allow access to it when needed
        self.name = ck.CTkEntry(name_frame)
        self.name.insert(0, w.name)
        self.name.pack(side='left', padx=10)

        exercises_frame = ck.CTkFrame(window)
        exercises_frame.pack(fill='x', padx=10, pady=10)

        exercises_label = ck.CTkLabel(exercises_frame, text="Exercises:", font=('Arial', 16, 'bold'))
        exercises_label.pack(side='left', padx=10)

        exercises_entries = [] # array of tuples with name entry and array of check boxes
        for e in w.exercises:
            frame = ck.CTkFrame(exercises_frame)
            frame.pack(fill='x')

            e_name = ck.CTkEntry(frame)
            e_name.insert(0,e.name)
            e_name.pack(side='left')

            options = ['Arms', 'Chest', 'Core', 'Legs', 'Cardio']
            checkbox_vars = []

            tags_frame = ck.CTkFrame(frame)
            tags_frame.pack(side='left')

            # display all check boxes
            for i, option in enumerate(options):
                # if the exercises all ready has tags set them
                initial_value = 'on' if option.lower() in [t.lower() for t in e.tags] else 'off'
                var = ck.StringVar(value=initial_value)
                checkbox = ck.CTkCheckBox(tags_frame, text=option, variable=var, onvalue='on', offvalue='off')
                checkbox.pack(side='left')
                checkbox_vars.append(var)

            exercises_entries.append((e_name, checkbox_vars))

            remove_button = ck.CTkButton(frame, text='Remove', command=frame.destroy)
            remove_button.pack(side='right')

        def add_e(): # same as above but called by add button
            frame = ck.CTkFrame(exercises_frame)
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
            
            exercises_entries.append((e_name, checkbox_vars))

            remove_button = ck.CTkButton(frame, text='Remove', command=frame.destroy)
            remove_button.pack(side='right')

        add_exercises_button = ck.CTkButton(exercises_frame, text='Add', command=add_e)
        add_exercises_button.pack(side='bottom')

        scheduling_frame = ck.CTkFrame(window)
        scheduling_frame.pack(fill='x', padx=10, pady=10)

        scheduling_label = ck.CTkLabel(scheduling_frame, text='Schedule:', font=('Arial', 16, 'bold'))
        scheduling_label.pack(side='left', padx=10)

        # check workout for existing scheduling and display values
        is_recurring = ck.StringVar(value='on' if w.schedule and w.schedule.is_recurring else 'off')
        def render_scheduling():
            if scheduling_var.get() == 'on':
                self.days_of_week_frame = ck.CTkFrame(scheduling_frame)
                self.days_of_week_frame.pack(fill='x')

                days_of_week_label = ck.CTkLabel(self.days_of_week_frame, text='Days of Week:')
                days_of_week_label.pack(side='left', padx=10)

                self.days_of_week_entry = ck.CTkEntry(self.days_of_week_frame, placeholder_text="Days of week...")
                if w.schedule: self.days_of_week_entry.insert(0,w.schedule.days_of_week)
                self.days_of_week_entry.pack(side='right')

                self.time_frame = ck.CTkFrame(scheduling_frame)
                self.time_frame.pack(fill='x')

                time_label = ck.CTkLabel(self.time_frame, text='Time:')
                time_label.pack(side='left', padx=10)

                self.time_entry = ck.CTkEntry(self.time_frame, placeholder_text="Time...")
                if w.schedule: self.time_entry.insert(0,w.schedule.time)
                self.time_entry.pack(side='right')

                self.recurring_frame = ck.CTkFrame(scheduling_frame)
                self.recurring_frame.pack(fill='x')

                recurring_label = ck.CTkLabel(self.recurring_frame, text='Recurring:')
                recurring_label.pack(side='left', padx=10)

                self.recurring_entry = ck.CTkCheckBox(self.recurring_frame, text='', variable=is_recurring, onvalue='on', offvalue='off')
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

        # TODO: need to check value of current workout
        scheduling_var = ck.StringVar(value='off')
        scheduling_checkbox = ck.CTkCheckBox(scheduling_frame, text="Scheduling Toggle", command=render_scheduling, variable=scheduling_var, onvalue='on', offvalue='off')
        scheduling_checkbox.pack(side='right', padx=10)


        buttons_frame = ck.CTkFrame(window)
        buttons_frame.pack(fill='x', padx=10, pady=10)

        def save():
            # get all values
            name = self.name.get().strip()
            days = None
            time = None
            recurring = None
            exercises = []

            # set scheduling if on
            if scheduling_var.get() == 'on':
                days = self.days_of_week_entry.get().strip()
                time = self.time_entry.get().strip()
                if is_recurring.get() == 'on':
                    recurring = True
                else:
                    recurring = False
            
            # get all selected check boxes for a given exercises
            def get_checkboxes(vars):
                selected = []
                for i, var in enumerate(vars):
                    if var.get() == 'on':
                        selected.append(options[i])
                return selected

            # unpack exercise name and checkboxes and create exercises object
            for n, v in exercises_entries:
                if n.get().strip():
                    p = planned_exercise(
                        name=n.get().strip(),
                        tags=get_checkboxes(v),
                        sets=None,
                        reps=None
                    )
                    exercises.append(p)

            if self.planner.replace_workout(name, w.id, exercises, days, time, recurring):
                # if saved clear window and rerender workouts
                window.destroy()
                self.remove_widgets()
                self.create_widgets()
            else:
                CTkMessagebox(window, title='Error', message='Error saving workout', icon='cancel', option_1='OK')

        save_button = ck.CTkButton(buttons_frame, text='Save', command=save)
        save_button.pack(side='left')

        cancel_button = ck.CTkButton(buttons_frame, text='Cancel', command=window.destroy)
        cancel_button.pack(side='right')


    def log_workout(self, w):
        window = ck.CTkToplevel()
        window.geometry('900x450')
        window.title('Log Workout')
        window.grab_set()


    def delete_workout(self, w):
        if self.planner.delete_workout(w.id):
            # if deleted update current list
            self.remove_widgets()
            self.create_widgets()
        else:
            CTkMessagebox(self.main_frame, title='Error', message='Error deleting workout', icon='cancel', option_1='OK')