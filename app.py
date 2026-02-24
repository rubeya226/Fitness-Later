# This will be the entry point into the app once we compile all the files into an executable
# should import from pages, components and io

import customtkinter as ck
from pathlib import Path
from components.Planner import Planner
from components.Catalog import Catalog
from components.Tracking import Tracking
from pages.home_page import Home_page
from pages.account_page import Account_Page
from pages.catalog_page import Catalog_Page
from pages.workouts_page import Workouts_Page
from components.User import User
from pages.profile_create_topwindow import Profile_Creation

app = ck.CTk()
app.geometry('1600x800')
app.title('MHT FitLater')
# string of account to load (dict so that it can be passed as a reference)
account_to_load = {'value': "default"}

tabview = None

# preload catalog
catalog = Catalog()
catalog.load_static()

def recreate_start_screen():
    
    global account_to_load # get value in scope
    
    if 'tabview' in globals():
        try:
            tabview.destroy() # destroy main container if it exists
        except:
            pass
        
    # get all current accounts in folder
    accounts = [d.name for d in Path('./data/').iterdir() if d.is_dir()] + ['Create New Profile']

    # create frame for profile selection
    start_frame = ck.CTkFrame(master=app, width=900, height=600)
    start_frame.pack(fill='both', expand=True)

    start_label = ck.CTkLabel(start_frame, text='Select User')
    start_label.pack(padx=20, pady=20)

    # function to set variable to selected choice
    def option_menu_callback(choice):
        global account_to_load 
        account_to_load['value'] = choice

    # drop down menu with all accounts
    drop_down_menu = ck.CTkOptionMenu(start_frame, values=accounts, command=option_menu_callback)
    drop_down_menu.set('default')
    drop_down_menu.pack(padx=20,pady=20)

    def start_load_button_event():
        global account_to_load # get main variable
        if account_to_load['value'] == 'Create New Profile': # if create account render window
            top_window = Profile_Creation(callback_func=main, destroy_frame=start_frame, account=account_to_load)
            top_window.grab_set()

        else: # clear start page and start main function
            start_frame.destroy()
            main()
    start_load_button = ck.CTkButton(start_frame, text='Load User', command=start_load_button_event)
    start_load_button.pack(padx=20, pady=20)

def main():
    
    global tabview # get main container
    
    global catalog # get preloaded
    global account_to_load # get existing value

    planner = Planner(username=account_to_load['value'])
    planner.load()

    catalog.load_custom(username=account_to_load['value'])

    user = User(username=account_to_load['value'])
    user.load()


    # Create tracker class
    tracking = Tracking()
    
    # create tabs
    tabview = ck.CTkTabview(app)
    tabview.pack(fill='both', expand=True)

    home_page_tab = tabview.add("Home")
    account_page_tab = tabview.add("Account")
    workouts_page_tab = tabview.add("Workouts")
    catalog_page_tab = tabview.add("Catalog")

    # load each page from classes
    home_page = Home_page(home_page_tab, planner, tracking)
    workouts_page = Workouts_Page(workouts_page_tab, planner, catalog)
    catalog_page = Catalog_Page(catalog_page_tab, catalog)
    account_page = Account_Page(account_page_tab, user.name, user.username, user.goal, planner, user, recreate_start_screen_func=recreate_start_screen)
    
    def refresh_on_tab_change():
        current_tab = tabview.get()

        if current_tab == 'Home':
            home_page.create_workout_widgets()
        elif current_tab == 'Account':
            account_page.create_workout_widgets()
            
    tabview.configure(command=refresh_on_tab_change)
            

#start screen to select account to load or create new account
recreate_start_screen()

# load app
app.mainloop()
