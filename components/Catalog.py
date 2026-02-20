from components.exercise_structures import raw_exercise
from dataclasses import asdict
import json
import random

class Catalog:
    def __init__(self):
        self.total_exercises = 0
        self.static_exercises = []
        self.static_count = 0
        self.custom_exercises = []
        self.custom_count = 0
        self.file_path = './data/default/dynamic.json'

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

    def create_custom_exercise(self, name, tags, desc):
        # ensure that name is not currently being used
        for e in self.custom_exercises:
            if (e.name.lower() ==  name.lower()):
                return False
        
        e = raw_exercise(
            name=name, 
            tags=tags, 
            desc=desc, 
            custom=True)

        # add and save, passing error from save if needed
        self.custom_exercises.append(e)
        return self.save_custom()

    def save_custom(self):
        try:
            # put list into json format
            e = {
                'exercises': [asdict(e) for e in self.custom_exercises]
            }

            with open(self.file_path, 'w') as f:
                json.dump(e, f, indent=2)
            return True
        except Exception as e:
            print(e)
            return False


    # FUNCTION: edit_custom_exercise will edit a premade exercise
    # PARAMETER: takes the catalog object, exercise struct, along with the new name, tags, & desc
    def edit_custom_exercise(self, exercise, name, tags, desc):
        # ensure that exercise has custom tag, return false if not custom
        if (exercise.custom == False):
            return False
        
        # open json file with saved exercise
        with open(self.file_path, 'w') as f:
            data = json.load(f)
        
        # find exercise in file
        for e in data['exercises']:
            if (e.name == exercise.name):
                # update values
                e.name = name,
                e.tags = tags,
                e.desc = desc
    
        # save, passing error from save if needed
        return self.save_custom()
    
    # FUNCTION: delete_custom_exercise will edit a premade exercise
    # PARAMETER: takes the catalog object, exercise struct
    def delete_custom_exercise(self, exercise):
        # ensure that exercise has custom tag, return false if not custom
        if (exercise.custom == False):
            return False
        
        # open json file with saved exercise
        with open(self.file_path, 'w') as f:
            data = json.load(f)
        
        # copy all but the specified one
        data["exercises"] = [
            e for e in data["exercises"]
            if e["name"] != exercise.name
        ]
    
        # save, passing error from save if needed
        return self.save_custom()
    
    def generate_workout(self, tags, length):
        possible_exercises = []
        for e in self.custom_exercises + self.static_exercises:
            if any(t in e.tags for t in tags):
                possible_exercises.append(e)
        
        gen_workout = []
        while len(gen_workout) < length:
            if not possible_exercises:
                break
            rand = random.randrange(len(possible_exercises))
            gen_workout.append(possible_exercises[rand])
            possible_exercises.pop(rand)

        return gen_workout
    def clear_custom(self):
        self.custom_exercises = []
        self.custom_count = 0
        self.file_path = './data/default/dynamic.json'
