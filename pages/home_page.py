import customtkinter as ck

class Home_page:
    def __init__(self,page):
        main_frame = ck.CTkFrame(page)
        main_frame.pack(fill='both', expand=True)
        main_frame.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=2)
        main_frame.columnconfigure(1, weight=1)

        tracking_frame = ck.CTkFrame(main_frame)
        tracking_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

        workouts_frame = ck.CTkScrollableFrame(main_frame)
        workouts_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)