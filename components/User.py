import json

class User:
    def __init__(self, name=None, username='default', goal=None, file_path=None):
        self.name = name
        self.username = username or 'default'
        self.goal = goal
        if file_path is None:
            self.file_path = f'./data/{username}/account.json'
        else:
            self.file_path = file_path

    def load(self):
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)

                self.name = data['name']
                self.username = data['username']
                self.goal = data['goal']
                self.file_path = f'../data/{self.username}/account.json'

                return True
        except Exception as e:
            return False

    def save(self):
        try:
            data = {
                'name': self.name,
                'username': self.username,
                'goal': self.goal
            }
            with open(self.file_path, 'w') as f:
                json.dump(data, f, indent=2)

            return True
        except Exception as e:
            return False
