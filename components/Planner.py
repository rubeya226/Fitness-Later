from components.workout_structures import workout, planned_exercise, scheduled, notifications, logged_exercise, logged_workout_entry
from dataclasses import asdict
import json
from datetime import datetime


class Planner:
    def __init__(self, username='default', file_path=None):
        self.workouts = []
        self.count = 0
        if file_path is None:
            self.file_path = f'./data/{username}/workouts.json'
        else:
            self.file_path = file_path
        self.next_id = 1
        self.next_logged_id = 1
        self.is_modified = False

    def load(self):
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                
                self.count = data['count']
                self.next_id = data['next_id']
                self.next_logged_id = data['next_logged_id']
                
                self.workouts = []
                for load_workout in data['workouts']:
                    new_exercises = [planned_exercise(**ex) for ex in load_workout.get('exercises', [])]

                    new_schedule = None
                    if load_workout.get('schedule'):
                        new_schedule = scheduled(**load_workout['schedule'])

                    new_notification = None
                    if load_workout.get('notification'):
                        new_notification = notifications(**load_workout['notification'])


                    new_workout = workout(
                        name = load_workout['name'],
                        id = load_workout['id'],
                        exercises = new_exercises,
                        schedule = new_schedule,
                        notification = new_notification
                    )

                    # Load the workouts from the JSON data (Aiden changed this 
                    # for the tracking class)
                    new_workout.logged_workouts = [
                        logged_workout_entry(
                            date=lw['date'],
                            exercises=[logged_exercise(
                                name=e['name'],
                                sets_completed=e['sets_completed'],
                                reps_completed=e['reps_completed']
                            ) for e in lw['exercises']],
                            logged_id=lw['logged_id']
                        )
                        for lw in load_workout.get('logged_workouts', [])
                    ]

                    self.workouts.append(new_workout)
            self.is_modified = False
            return True
        except Exception as e:
            return False

    def save(self):
        try:
            data = {
                'next_id': self.next_id,
                'next_logged_id': self.next_logged_id,
                'count': self.count,
                'workouts': [asdict(workout) for workout in self.workouts]
            }

            with open(self.file_path, 'w') as f:
                json.dump(data, f, indent=2)

            self.is_modified = False
            return True
        except Exception as e:
            return False

    # returns workouts in order from closet to current day to farthest
    def get_workouts_in_order(self):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        index = datetime.now().weekday() # current day

        # calc distance from today
        def days_until(w):
            min_dist = float('inf')

            for i, day in enumerate(days):
                if day.lower() in w.schedule.days_of_week.lower():
                    distance = (i - index) %7
                    min_dist = min(min_dist, distance)
            return min_dist if min_dist != float('inf') else 999
        
        # order list
        w_list = []
        for w in self.workouts:
            if w.schedule:
                w_list.append(w)

        return sorted(w_list, key=days_until)
    
    def add_workout(self, name, exercises, days, time, recurring):
        try:
            if name is None or name == '':
                return False
            w = None
            # if scheduling is provided add it
            if days and time and recurring is not None:
                s = scheduled(
                days_of_week=days, 
                time=time, 
                is_recurring=recurring, 
                is_active=True
                )

                w = workout(
                name=name, 
                id=self.next_id, 
                exercises=exercises, 
                schedule=s,
                logged_workouts=[]
                )

            else:
                w = workout(name=name, 
                            id=self.next_id, 
                            exercises=exercises, 
                            schedule=None, 
                            notification=None, 
                            logged_workouts=[]
                            )
                
            self.next_id += 1
            self.workouts.append(w)
            self.count += 1
            self.save()
            self.is_modified = False
            return True
        except Exception as e:
            print(e)
            return False
        
    def replace_workout(self, name, id, exercises, days, time, recurring, logged_workouts):
        try:
            if name is None or name == "":
                return False
            w = None
            # if scheduling is provided add it
            if days and time and recurring is not None:
                s = scheduled(
                days_of_week=days, 
                time=time, 
                is_recurring=recurring, 
                is_active=True
                )

                w = workout(
                name=name, 
                id=id, 
                exercises=exercises, 
                schedule=s,
                logged_workouts=logged_workouts
                )
            else: 
                w = workout(
                    name=name, 
                id=id, 
                exercises=exercises, 
                schedule=None, 
                notification=None, 
                logged_workouts=logged_workouts
                )
            
            # find and replace workout
            for i, w_c in enumerate(self.workouts):
                if w_c.id == id:
                    self.workouts[i] = w

            self.save()
            self.is_modified = False
            return True
        except Exception as e:
            return False
    
    def log_workout(self, id, logged_w):
        try:
            for w in self.workouts: 
                if w.id == id: 
                    # assign logged_id and increment next_logged_id
                    logged_w.logged_id = self.next_logged_id 
                    self.next_logged_id += 1

                    #append to list of logged workouts
                    w.logged_workouts.append(logged_w)
                    break
            self.save()
            return True
        except Exception as e: 
            return False
        
    def delete_logged_workout(self, w, logged_id):
        try: 
            for i, l in enumerate(w.logged_workouts):
                if l.logged_id == logged_id: 
                    w.logged_workouts.pop(i)
                    break
            self.save()
            return True
        except Exception as e: 
            return False
        
    def delete_workout(self, id):
        try:
            # find and delete workout
            for i,w in enumerate(self.workouts):
                if w.id == id:
                    self.workouts.pop(i)
                    break
            self.save()
            self.is_modified = False
            return True
        except Exception as e:  
            return False
