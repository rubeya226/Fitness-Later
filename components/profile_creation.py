from pathlib import Path
import json

    
def create_profile(name, username, goal):
    try:
        # user folder creation
        Path(f'./data/{username}').mkdir()

        # create account object
        account = {
            'name': name,
            'username': username,
            'goal': goal
        }

        # create account file
        with open(f'./data/{username}/account.json', 'w') as f:
            json.dump(account, f, indent=2)

        # create dynamic object
        dynamic = {
            'exercises': []
        }

        # create dynamic file
        with open(f'./data/{username}/dynamic.json', 'w') as f:
            json.dump(dynamic, f, indent=2)

        # create workout object
        workouts = {
            'next_id': 1,
            'count': 0,
            'workouts': []
        }
        
        # create workout file
        with open(f'./data/{username}/workouts.json', 'w') as f:
            json.dump(workouts, f, indent=2)

        return True
    except Exception as e:
        print(e)
        return False
            
def unique_username(username):
    # get all folders
    existing = [d.name for d in Path('./data/').iterdir() if d.is_dir()]

    if username in existing:
        return False
    else:
        return True

