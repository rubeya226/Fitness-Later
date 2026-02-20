from pathlib import Path
import customtkinter as ck
import json
import shutil
import time
import os
import stat

class Account_Page:
    def __init__(self, page, name, username, goal, planner, user, recreate_start_screen_func=None):
        # pointer to Planner class
        self.planner = planner
        self.list = planner.workouts
        self.user = user
        self.recreate_start_screen_func = recreate_start_screen_func

        # home frame with grid set up to divide page into sections
        self.main_frame = ck.CTkFrame(page)
        self.main_frame.pack(fill='both', expand=True)
        self.main_frame.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(0, weight=2, uniform='cols')
        self.main_frame.columnconfigure(1, weight=1, uniform='cols')

        # frame for holding all user info
        self.info_frame = ck.CTkFrame(self.main_frame)
        self.info_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        self.edit_button = ck.CTkButton(self.info_frame, text='Edit Account', command=self.edit_account)
        self.edit_button.pack(side='bottom',anchor='w', padx=20, pady=20)

        self.name = ck.CTkLabel(self.info_frame, text=name, font=('Arial', 32, 'bold'))
        self.name.pack(anchor='w',padx=20, pady=10)

        self.username = ck.CTkLabel(self.info_frame, text=username, font=('Arial', 24))
        self.username.pack(anchor='w', padx=20, pady=10)

        self.goal_label = ck.CTkLabel(self.info_frame, text='My Goal:', font=('Arial',16,'bold'))
        self.goal_label.pack(anchor='w', padx=20, pady=10)

        self.goal = ck.CTkLabel(self.info_frame, justify='left', wraplength=300, text=goal)
        self.goal.pack(anchor='w', padx=20, pady=0)
        
        # frame to hold up coming workouts
        self.workouts_frame = ck.CTkScrollableFrame(self.main_frame)
        self.workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)

        self.workouts_frame_label = ck.CTkLabel(self.workouts_frame, text='Up Coming Workouts:', font=('Arial', 18, 'bold'))
        self.workouts_frame_label.pack(anchor='w', padx=10, pady=5)

        self.create_workout_widgets() 

    def refresh_list(self):
        self.list = self.planner.workouts

    def unrender_widgets(self):
        for w in self.workouts_frame.winfo_children():
            w.destroy()

    def create_workout_widgets(self):
        self.refresh_list()
        self.unrender_widgets()
        # create widgets based off returned list
        for w in self.planner.get_workouts_in_order():
            if len(w.logged_workouts) == 0 or w.schedule.is_recurring:
                frame = ck.CTkFrame(self.workouts_frame)
                frame.pack(fill='x',pady=10)

                frame.grid_propagate(False)

                ck.CTkLabel(frame, text=w.name, font=('Arial', 16, 'bold')).pack(anchor='w', padx=10)

                # display name of all exercises
                for e in w.exercises:
                    ck.CTkLabel(frame, text=e.name).pack(anchor='w', padx=10)

                # display schedule if it exists
                if w.schedule:
                   ck.CTkLabel(frame, text=w.schedule.days_of_week+', '+w.schedule.time).pack(anchor='w', padx=10)
    
    # Edit and Delete Account            
    def edit_account(self):
        # Popup window
        dialog = ck.CTkToplevel(self.main_frame)
        dialog.title("Edit Account")
        dialog.geometry("400x450")
        dialog.grab_set()
        ck.CTkLabel(dialog, text="Edit Account", font=('Arial', 20, 'bold')).pack(pady=20)
        
        # Name field
        ck.CTkLabel(dialog, text="Name:", font=('Arial', 14)).pack(anchor='w', padx=20, pady=(10,0))
        name_entry = ck.CTkEntry(dialog, width=350)
        name_entry.pack(padx=20, pady=5)
        name_entry.insert(0, self.name.cget("text"))
        
        # Username field
        ck.CTkLabel(dialog, text="Username:", font=('Arial', 14)).pack(anchor='w', padx=20, pady=(10,0))
        username_entry = ck.CTkEntry(dialog, width=350)
        username_entry.pack(padx=20, pady=5)
        username_entry.insert(0, self.username.cget("text"))
        
        # Goal field
        ck.CTkLabel(dialog, text="Goal:", font=('Arial', 14)).pack(anchor='w', padx=20, pady=(10,0))
        goal_entry = ck.CTkTextbox(dialog, width=350, height=100)
        goal_entry.pack(padx=20, pady=5)
        goal_entry.insert("1.0", self.goal.cget("text"))
        
        def save_changes():
            new_name = name_entry.get()
            new_username = username_entry.get()
            new_goal = goal_entry.get("1.0", "end-1c")
              
            old_username = self.user.username
            old_folder = Path(f'./data/{old_username}')
            new_folder = Path(f'./data/{new_username}')
            
            if old_username != new_username:
                if old_folder.exists():
                    try:
                        old_folder.rename(new_folder)
                        print(f"Username changed. Directory renamed to '{new_folder}'")
                    except OSError as e:
                        print(f"Error renaming directory: {e}")
            
            self.name.configure(text=new_name)
            self.username.configure(text=new_username)
            self.goal.configure(text=new_goal)
            
            self.user.name = new_name
            self.user.username = new_username
            self.user.goal = new_goal
            
            user_file_path = Path(f'./data/{self.user.username}/account.json')
            user_data = {
                'name': new_name,
                'username': new_username,
                'goal': new_goal
            }
            
            with open(user_file_path, 'w') as f:
                json.dump(user_data, f, indent=2)
            
            dialog.destroy()
        
        def delete_account():
            confirm = ck.CTkToplevel(dialog)
            confirm.title("Confirm Delete")
            confirm.geometry("350x200")
            confirm.grab_set()
            
            ck.CTkLabel(confirm, text="Are you sure you want to\ndelete your account?", 
                        font=('Arial', 16, 'bold'), text_color="red").pack(pady=30)
            ck.CTkLabel(confirm, text="This action cannot be undone.").pack(pady=5)
            
            button_frame = ck.CTkFrame(confirm, fg_color="transparent")
            button_frame.pack(pady=20)

            def confirm_delete():
                from __main__ import catalog
                
                username_to_delete = self.user.username
                user_folder = Path(f'./data/{username_to_delete}')
                
            
                catalog.clear_custom()

                # CLEAR OTHER POINTERS
                self.planner.workouts = []
                self.planner.file_path = ""
                self.user.file_path = ""
                
                confirm.destroy()
                dialog.destroy()
               
                # Give the OS a tiny heartbeat to release file locks
                time.sleep(0.3) 
                
                def remove_readonly(func, path, excinfo):
                    os.chmod(path, stat.S_IWRITE)
                    func(path)
                            
                if user_folder.exists():
                    try:
                        shutil.rmtree(user_folder, onexc=remove_readonly)
                        print(f"Account {username_to_delete} deleted.")
                    except PermissionError:
                        print("Still locked. Ensure all File objects are closed in Planner/User classes.")
                    except Exception as e:
                        print(f"Delete failed: {e}")
                
            
                if self.recreate_start_screen_func:
                    self.recreate_start_screen_func()
                        
            ck.CTkButton(button_frame, text="Cancel", command=confirm.destroy,
                        fg_color="gray").pack(side='left', padx=10)
            ck.CTkButton(button_frame, text="Delete Account", command=confirm_delete,
                        fg_color="red", hover_color="darkred").pack(side='left', padx=10)
            
        # Buttons at bottom of dialog
        button_frame = ck.CTkFrame(dialog, fg_color="transparent")
        button_frame.pack(pady=20)
        
        ck.CTkButton(button_frame, text="Save Changes", command=save_changes,
                     width=150).pack(side='left', padx=10)
        ck.CTkButton(button_frame, text="Delete Account", command=delete_account,
                     fg_color="red", hover_color="darkred", width=150).pack(side='left', padx=10)

            
        
        
         # username_to_delete = self.user.username
                # user_folder = Path(f'./data/{username_to_delete}')
                # file_path1 = Path(f'./data/{username_to_delete}/account.json')
                # file_path2 = Path(f'./data/{username_to_delete}/dynamic.json')
                # file_path3 = Path(f'./data/{username_to_delete}/workouts.json')
                
                # self.planner.workouts.clear()
                # self.planner.workouts = []
                
                # confirm.destroy()
                # dialog.destroy()
                
                # for filepath in [file_path1, file_path2, file_path3]:
                #     if filepath.exists():
                #         try:
                #             os.remove(filepath)
                #             print(f"File '{filepath}' has been deleted successfully.")
                #         except FileNotFoundError:
                #             print(f"File '{filepath}' not found.")
                #         except PermissionError:
                #             print(f"Permission denied to delete the file '{filepath}'.")
                #         except Exception as e:
                #             print(f"Error occurred while deleting the file: {e}")
                #     else:
                #         print(f"File '{filepath}' does not exist.")
              
                # # try:
                # #     shutil.rmtree(user_folder)
                # #     print(f"Directory '{user_folder}' and its contents have been deleted successfully.")
                # # except FileNotFoundError:
                # #     print(f"Directory '{user_folder}' not found.")
                # # except PermissionError:
                # #     print(f"Permission denied to delete the directory '{user_folder}'.")
                # # except Exception as e:
                # #     print(f"Error occurred while deleting the directory: {e}")
                # try:
                #     os.rmdir(user_folder)
                #     print(f"Directory '{user_folder}' removed successfully.")
                # except FileNotFoundError:
                #     print(f"Directory '{user_folder}' not found.")
                # except PermissionError:
                #     print(f"Permission denied to delete the directory '{user_folder}'.")
                # except OSError as e:
                #     print(f"Error occurred while deleting the directory: {e}")
            