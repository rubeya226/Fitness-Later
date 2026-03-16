import customtkinter as ck 
import math 
from datetime import date, datetime

class Home_page:
    def __init__(self,page, planner, tracker):
        self.planner = planner
        self.tracker = tracker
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

        self.tracking_subframe = ck.CTkFrame(self.tracking_frame)
        self.tracking_subframe.pack(fill='both', expand=True)

        self.tracking_subframe.rowconfigure(0, weight=1)
        self.tracking_subframe.rowconfigure(1, weight=1)
        self.tracking_subframe.columnconfigure(0, weight=1)
        self.tracking_subframe.columnconfigure(1, weight=1)

        self.all_times_reps = ck.CTkFrame(self.tracking_subframe)
        self.all_times_reps.grid(row=0, column=0, sticky='nsew', padx=3, pady=3)

        self.all_times_sets = ck.CTkFrame(self.tracking_subframe)
        self.all_times_sets.grid(row=1, column=0, sticky='nsew', padx=3, pady=3)

        self.week_times_reps = ck.CTkFrame(self.tracking_subframe)
        self.week_times_reps.grid(row=0, column=1, sticky='nsew', padx=3, pady=3)

        self.week_times_sets = ck.CTkFrame(self.tracking_subframe)
        self.week_times_sets.grid(row=1, column=1, sticky='nsew', padx=3, pady=3)

        # frame for all workouts
        self.workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)

        self.workouts_frame_label = ck.CTkLabel(self.workouts_frame, text='Upcoming Workouts:', font=('Arial', 18, 'bold'))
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

        ck.CTkLabel(self.workouts_frame, text='Upcoming Workouts:', font=('Arial', 18, 'bold')).pack(anchor='w', padx=10, pady=5)

        # get todays date and weekday
        today = date.today().isoformat()
        today_day = date.today().strftime('%A')

        # display workouts in order of next up
        for w in self.planner.get_workouts_in_order():
            if len(w.logged_workouts) == 0 or w.schedule.is_recurring:
                # check if workout w was scheduled for today and has been logged today
                is_today = w.schedule and today_day.lower() in w.schedule.days_of_week.lower()
                logged_today = any(lw.date == today for lw in w.logged_workouts)

                outer_frame = ck.CTkFrame(self.workouts_frame)
                outer_frame.pack(fill='x',pady=5)
                outer_frame.grid_propagate(False)
                
                ck.CTkLabel(outer_frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=(15, 10), pady=(5,2))

                # if a workout hasn't been logged today, display the exercises to be completed
                if not logged_today: 
                    exercises_frame = ck.CTkFrame(outer_frame, fg_color=('#e0e0e0', '#444444'))
                    exercises_frame.pack(fill='x', padx=10, pady=(0, 5))
                    # display all exercises
                    for e in w.exercises:
                        ck.CTkLabel(exercises_frame, text=e.name).pack(anchor='w', padx=10)

                date_frame = ck.CTkFrame(outer_frame, fg_color=('#b0b0b0', '#222222'))
                date_frame.pack(fill='x', padx=10, pady=(0, 10))

                # will be displayed if the workout was scheduled for today
                date_text = ""
                if is_today: date_text += "TODAY: "
                
                # if scheduled display it
                if w.schedule:
                    ck.CTkLabel(date_frame, text=date_text+w.schedule.days_of_week+', '+w.schedule.time).pack(side='left', padx=(10,0))
                    # if scheduled today, display that it has been completed 
                    if logged_today:
                        ck.CTkLabel(date_frame, text=' --  (Completed)', font=('Arial', 14, 'italic')).pack(side='left', padx=(0,10))
        
        # clear previous charts
        for frame in [self.week_times_reps, self.all_times_reps, self.week_times_sets, self.all_times_sets]:
            for widget in frame.winfo_children():
                widget.destroy()

        self.tracker.calc(self.planner.workouts)

        # Weekly Pie
        self.draw_pie_chart(
            self.week_times_sets,
            {
                "Upper Body": self.tracker.sets_upper_body_week,
                "Lower Body": self.tracker.sets_lower_body_week,
                "Core": self.tracker.sets_core_week,
                "Arms": self.tracker.sets_arms_week,
                "Cardio": self.tracker.sets_cardio_week
            },
            "Weekly Sets"
        )

        # All Time Pie
        self.draw_pie_chart(
            self.all_times_sets,
            {
                "Upper Body": self.tracker.sets_upper_body_comp,
                "Lower Body": self.tracker.sets_lower_body_comp,
                "Core": self.tracker.sets_core_comp,
                "Arms": self.tracker.sets_arms_comp,
                "Cardio": self.tracker.sets_cardio_comp
            },
            "All-Time Sets"
            )
        
        self.draw_pie_chart(
            self.week_times_reps,
            {
                "Upper Body": self.tracker.reps_upper_body_week,
                "Lower Body": self.tracker.reps_lower_body_week,
                "Core": self.tracker.reps_core_week,
                "Arms": self.tracker.reps_arms_week,
                "Cardio": self.tracker.reps_cardio_week
            },
            "Weekly Reps"
        )

        self.draw_pie_chart(
        self.all_times_reps,
        {
            "Upper Body": self.tracker.reps_upper_body_comp,
            "Lower Body": self.tracker.reps_lower_body_comp,
            "Core": self.tracker.reps_core_comp,
            "Arms": self.tracker.reps_arms_comp,
            "Cardio": self.tracker.reps_cardio_comp
        },
        "All-Time reps"
        )

    def draw_pie_chart(self, parent_frame, stats_dict, title):
        """
        Draw a pie chart using Tkinter Canvas (no external dependencies).

        Parameters:
            parent_frame (CTkFrame): Where the chart will be placed
            stats_dict (dict): Category name → value mapping
            title (str): Chart title
        """

        chart_frame = ck.CTkFrame(parent_frame)
        chart_frame.pack(pady=5)

        ck.CTkLabel(
            chart_frame,
            text=title,
            font=("Arial", 16, "bold")
        ).pack(pady=5)

        # Canvas dimensions
        canvas_width = 400
        canvas_height = 300

        canvas = ck.CTkCanvas(
            chart_frame,
            width=canvas_width,
            height=canvas_height,
            bg="#2b2b2b",
            highlightthickness=0
        )
        canvas.pack()

        total = sum(stats_dict.values())

        # If no data exists, display placeholder message
        if total == 0:
            canvas.create_text(
                canvas_width / 2,
                canvas_height / 2,
                text="No Data",
                fill="white",
                font=("Arial", 14)
            )
            return

        # Pie positioning
        center_x = 140
        center_y = canvas_height / 2
        radius = 100

        start_angle = 0

        # Color palette for slices
        colors = [
            "#FF6B6B",
            "#4ECDC4",
            "#FFD93D",
            "#1A535C",
            "#6A4C93",
            "#F25F5C",
            "#247BA0"
        ]

        # -------- Draw Pie Slices --------
        for i, (label, value) in enumerate(stats_dict.items()):

            if value == 0:
                continue

            extent = (value / total) * 360
            color = colors[i % len(colors)]

            canvas.create_arc(
                center_x - radius,
                center_y - radius,
                center_x + radius,
                center_y + radius,
                start=start_angle,
                extent=extent,
                fill=color,
                outline="white"
            )

            # Calculate label position using trigonometry
            mid_angle = start_angle + extent / 2
            radians = math.radians(mid_angle)

            label_radius = radius * 0.6

            x = center_x + label_radius * math.cos(radians)
            y = center_y - label_radius * math.sin(radians)

            percentage = round((value / total) * 100)

            # Draw percentage text
            canvas.create_text(
                x,
                y,
                text=f"{percentage}%",
                fill="white",
                font=("Arial", 10, "bold")
            )

            start_angle += extent

        # -------- Draw Legend --------
        legend_y = 20

        for i, (label, value) in enumerate(stats_dict.items()):

            if value == 0:
                continue

            color = colors[i % len(colors)]

            canvas.create_rectangle(
                canvas_width - 150,
                legend_y,
                canvas_width - 135,
                legend_y + 15,
                fill=color,
                outline=""
            )

            canvas.create_text(
                canvas_width - 130,
                legend_y + 7,
                anchor="w",
                text=f"{label} ({value})",
                fill="white",
                font=("Arial", 10)
            )

            legend_y += 25