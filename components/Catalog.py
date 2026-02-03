from components.exercise_structures import raw_exercise
from dataclasses import asdict
import json

class Catalog:
    def __init__(self):
        self.total_exercises = 0
        self.static_exercises = []
        self.static_count = 0
        self.custom_exercises = []
        self.custom_count = 0

    def load_static(self):
        try:
            with open('./static/static.json', 'r') as f:
               data = json.load(f)

               for load_exercise in data['exercises']:
                   self.static_count = self.static_count + 1
                   new_exercise = raw_exercise(
                       name = load_exercise['name'],
                       tags = load_exercise['tags'],
                       desc = load_exercise['desc'],
                       custom = load_exercise['custom']
                   )
                   self.static_exercises.append(new_exercise)
                   
            self.total_exercises += self.static_count
            return True
        except Exception as e:
            print(e)
            return False
        
    def load_custom(self, username, file_path=None):
        try:
            if file_path is None:
                self.file_path = f'./data/{username}/dynamic.json'
            else:
                self.file_path = file_path

            with open(self.file_path, 'r') as f:
                data = json.load(f)
                for load_exercise in data['exercises']:
                    self.custom_count = self.custom_count + 1
                    new_exercise = raw_exercise(
                        name = load_exercise['name'],
                        tags = load_exercise['tags'],
                        desc = load_exercise['desc'],
                        custom = load_exercise['custom']
                    )
                    self.custom_exercises.append(new_exercise)

            self.total_exercises += self.custom_count
            return True
        except Exception as e:
            return False

    def search_by_name(name):
        return
    
    def filter_by_tag(tags):
        return

    def save_custom(arr):
        return
