# This will be the entry point into the app once we compile all the files into an executable
# should import from pages, components and io

import customtkinter as ck
from pathlib import Path

app = ck.CTk()
app.geometry('900x600')
app.title('MHT FitLater')

accounts = [d.name for d in Path('./data/').iterdir() if d.is_dir()]

start_frame = ck.CTkFrame(master=app, width=900, height=600)
start_frame.pack(fill='both', expand=True)

start_label = ck.CTkLabel(start_frame, text='Select User')
start_label.pack(padx=20, pady=20)

account_to_load = ''
def option_menu_callback(choice):
    account_to_load = choice
    print(account_to_load)

drop_down_menu = ck.CTkOptionMenu(start_frame, values=accounts, command=option_menu_callback)
drop_down_menu.set('default')
drop_down_menu.pack(padx=20,pady=20)

def start_load_button_event():
    start_frame.destroy()
start_load_button = ck.CTkButton(start_frame, text='Load User', command=start_load_button_event)
start_load_button.pack(padx=20, pady=20)





app.mainloop()
