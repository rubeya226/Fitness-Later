from datetime import datetime, timedelta

class Tracking:
    def __init__(self):
        # weekly stats
        self.workouts_complete_week = 0
        self.sets_completed_week = 0
        self.sets_upper_body_week = 0
        self.sets_lower_body_week = 0
        self.sets_core_week = 0
        self.sets_arms_week = 0
        self.sets_cardio_week = 0

        # all time stats
        self.workouts_complete_comp = 0
        self.sets_completed_comp = 0
        self.sets_upper_body_comp = 0
        self.sets_lower_body_comp = 0
        self.sets_core_comp = 0
        self.sets_arms_comp = 0
        self.sets_cardio_comp = 0

        # weekly stats
        self.reps_completed_week = 0
        self.reps_upper_body_week = 0
        self.reps_lower_body_week = 0
        self.reps_core_week = 0
        self.reps_arms_week = 0
        self.reps_cardio_week = 0

        # all time stats
        self.reps_completed_comp = 0
        self.reps_upper_body_comp = 0
        self.reps_lower_body_comp = 0
        self.reps_core_comp = 0
        self.reps_arms_comp = 0
        self.reps_cardio_comp = 0

    def reset_weekly_stats(self):
        self.workouts_complete_week = 0
        self.sets_completed_week = 0
        self.sets_upper_body_week = 0
        self.sets_lower_body_week = 0
        self.sets_core_week = 0
        self.sets_arms_week = 0
        self.sets_cardio_week = 0 

        self.reps_completed_week = 0
        self.reps_upper_body_week = 0
        self.reps_lower_body_week = 0
        self.reps_core_week = 0
        self.reps_arms_week = 0
        self.reps_cardio_week = 0

    
    def reset_all_time_stats(self):
        self.workouts_complete_comp = 0
        self.sets_completed_comp = 0
        self.sets_upper_body_comp = 0
        self.sets_lower_body_comp = 0
        self.sets_core_comp = 0
        self.sets_arms_comp = 0
        self.sets_cardio_comp = 0

        self.reps_completed_comp = 0
        self.reps_upper_body_comp = 0
        self.reps_lower_body_comp = 0
        self.reps_core_comp = 0
        self.reps_arms_comp = 0
        self.reps_cardio_comp = 0
    
    def calc(self, workouts):
        # Reset stats before recalculating
        self.reset_weekly_stats()
        self.reset_all_time_stats()

        # Determine cutoff date for weekly stats (last 7 days)
        one_week_ago = datetime.now() - timedelta(days=7)

        # Loop through all workouts
        for workout in workouts:

            # Skip workouts that have no completed logs
            if not workout.logged_workouts:
                continue

            # Loop through each completed workout session
            for log in workout.logged_workouts:

                # Convert log date string to datetime object
                workout_date = datetime.strptime(log["date"], "%Y-%m-%d")

                # Increment total completed workouts
                self.workouts_complete_comp += 1

                # Increment weekly workout count if within last 7 days
                if workout_date >= one_week_ago:
                    self.workouts_complete_week += 1

                # Loop through exercises completed in this session
                for logged_ex in log["exercises"]:

                    # Get number of sets completed for that exercise
                    sets = logged_ex.get("sets_completed", 0)
                    reps = logged_ex.get('reps_completed', 0)

                    # Get the name of the exercise
                    exercise_name = logged_ex.get("name")

                    # Find the original exercise definition to retrieve its tags
                    original_exercise = next(
                        (e for e in workout.exercises if e.name == exercise_name),
                        None
                    )

                    # If exercise definition not found, skip
                    if not original_exercise:
                        continue

                    # ---------------- Aggregate Total Sets ----------------
                    self.sets_completed_comp += sets
                    self.reps_completed_comp += reps

                    if workout_date >= one_week_ago:
                        self.sets_completed_week += sets
                        self.reps_completed_week += reps

                    # ---------------- Categorize by Muscle Group ----------------
                    for tag in original_exercise.tags:

                        tag_lower = tag.lower()

                        # Upper Body (Chest)
                        if "chest" in tag_lower:
                            self.sets_upper_body_comp += sets
                            self.reps_upper_body_comp += reps
                            if workout_date >= one_week_ago:
                                self.sets_upper_body_week += sets
                                self.reps_upper_body_week += reps

                        # Lower Body (Legs)
                        elif "legs" in tag_lower:
                            self.sets_lower_body_comp += sets
                            self.reps_lower_body_comp += reps
                            if workout_date >= one_week_ago:
                                self.sets_lower_body_week += sets
                                self.reps_lower_body_week += reps

                        # Arms
                        elif "arms" in tag_lower:
                            self.sets_arms_comp += sets
                            self.reps_arms_comp += reps
                            if workout_date >= one_week_ago:
                                self.sets_arms_week += sets
                                self.reps_arms_week += reps

                        # Core
                        elif "core" in tag_lower:
                            self.sets_core_comp += sets
                            self.reps_core_comp += reps
                            if workout_date >= one_week_ago:
                                self.sets_core_week += sets
                                self.reps_core_week += reps

                        # Cardio
                        elif "cardio" in tag_lower:
                            self.sets_cardio_comp += sets
                            self.reps_cardio_comp += reps
                            if workout_date >= one_week_ago:
                                self.sets_cardio_week += sets
                                self.reps_cardio_week += reps