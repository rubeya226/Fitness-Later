from pathlib import Path
import json

    
def create_profile(name, username, goal):
    try:
        Path(f'./data/{username}').mkdir()

        account = {
            'name': name,
            'username': username,
            'goal': goal
        }

        with open(f'./data/{username}/account.json', 'w') as f:
            json.dump(account, f, indent=2)

        dynamic = {
            'exercises': []
        }

        with open(f'./data/{username}/dynamic.json', 'w') as f:
            json.dump(dynamic, f, indent=2)

        workouts = {
            'next_id': 1,
            'count': 0,
            'workouts': []
        }

        with open(f'./data/{username}/workouts.json', 'w') as f:
            json.dump(workouts, f, indent=2)

        return True
    except Exception as e:
        print(e)
        return False
            
def unique_username(username):
    existing = [d.name for d in Path('./data/').iterdir() if d.is_dir()]

    if username in existing:
        return False
    else:
        return True

