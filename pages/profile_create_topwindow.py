import customtkinter as ck
from components.profile_creation import create_profile, unique_username
from CTkMessagebox import CTkMessagebox

class Profile_Creation(ck.CTkToplevel): # sub class of the ctk top level (top window)
    def __init__(self, callback_func, destroy_frame, account):
        super().__init__()
        # set size and title
        self.geometry('600x450')
        self.title('Profile Creation')

        # set pointers to functions and data
        self.callback = callback_func
        self.destroy_frame = destroy_frame
        self.account = account

        self.username_label = ck.CTkLabel(self, text='Enter a username:', font=('Arial', 16, 'bold'))
        self.username_label.pack()

        # input for username
        self.username = ck.CTkEntry(self, placeholder_text='Username...')
        self.username.pack()

        self.name_label = ck.CTkLabel(self, text='Enter your name:', font=('Arial', 16, 'bold'))
        self.name_label.pack()

        # input for name
        self.name = ck.CTkEntry(self, placeholder_text='Your name...')
        self.name.pack()

        self.goal_label = ck.CTkLabel(self, text='Enter your goal:', font=('Arial', 16, 'bold'))
        self.goal_label.pack()

        # input for goal
        self.goal = ck.CTkTextbox(self)
        self.goal.pack()

        self.create_button = ck.CTkButton(self, text='Create Profile', command=self.create).pack(pady=5)
        self.cancel_button = ck.CTkButton(self, text='Cancel', command=self.close_window).pack(pady=5)

    def close_window(self):
        self.destroy()

    def create(self):
        # get data from entries
        name = self.name.get().strip()
        username = self.username.get().strip()
        goal = self.goal.get("1.0", "end-1c").rstrip() or None

        # check if name if good
        if unique_username(username):
            if create_profile(name, username, goal):
                # set the account to load to the new one
                self.account['value'] = username

                # remove window
                self.destroy()

                # remove profile select frame
                self.destroy_frame.destroy()
                self.callback()
            else:
                CTkMessagebox(master=self, title='Error', message='Error making profile', icon='cancel', option_1='OK')
        else:
            CTkMessagebox(master=self, title='Error', message='Username is taken, please try another...', icon='cancel', option_1='OK')