import customtkinter as ck
from components.profile_creation import create_profile, unique_username
from CTkMessagebox import CTkMessagebox

class Profile_Creation(ck.CTkToplevel):
    def __init__(self, callback_func, destroy_frame, account):
        super().__init__()
        self.geometry('600x450')
        self.title('Profile Creation')

        self.callback = callback_func
        self.destroy_frame = destroy_frame
        self.account = account

        self.username_label = ck.CTkLabel(self, text='Enter a username:', font=('Arial', 16, 'bold'))
        self.username_label.pack()
        self.username = ck.CTkEntry(self, placeholder_text='Username...')
        self.username.pack()

        self.name_label = ck.CTkLabel(self, text='Enter your name:', font=('Arial', 16, 'bold'))
        self.name_label.pack()
        self.name = ck.CTkEntry(self, placeholder_text='Your name...')
        self.name.pack()

        self.goal_label = ck.CTkLabel(self, text='Enter your goal:', font=('Arial', 16, 'bold'))
        self.goal_label.pack()
        self.goal = ck.CTkTextbox(self)
        self.goal.pack()

        self.create_button = ck.CTkButton(self, text='Create Profile', command=self.create).pack(pady=5)
        self.cancel_button = ck.CTkButton(self, text='Cancel', command=self.close_window).pack(pady=5)

    def close_window(self):
        self.destroy()

    def create(self):
        name = self.name.get().strip()
        username = self.username.get().strip()
        goal = self.goal.get("1.0", "end-1c").rstrip() or None
        if unique_username(username):
            if create_profile(name, username, goal):
                self.account['value'] = username
                self.destroy()
                self.destroy_frame.destroy()
                self.callback()
            else:
                CTkMessagebox(master=self, title='Error', message='Error making profile', icon='cancel', option_1='OK')
        else:
            CTkMessagebox(master=self, title='Error', message='Username is taken, please try another...', icon='cancel', option_1='OK')