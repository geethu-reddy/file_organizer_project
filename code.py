import os
import shutil
import time
import tkinter as tk
from tkinter import filedialog
import schedule

def organize_files():
    folder_path = folder_entry.get()
    if not os.path.exists(folder_path):
        print("Folder does not exist.")
        return
    
    for filename in os.listdir(folder_path):
        name, extension = os.path.splitext(filename)
        extension = extension[1:]
        if extension == "":
            continue
        new_folder = os.path.join(folder_path, extension.upper())
        if not os.path.exists(new_folder):
            os.makedirs(new_folder)
        shutil.move(os.path.join(folder_path, filename), os.path.join(new_folder, filename))
    print("Files organized successfully.")

def browse_folder():
    folder = filedialog.askdirectory()
    folder_entry.delete(0, tk.END)
    folder_entry.insert(0, folder)

def schedule_organizing():
    schedule.every(10).seconds.do(organize_files)
    run_schedule()

def run_schedule():
    schedule.run_pending()
    root.after(1000, run_schedule)

# GUI
root = tk.Tk()
root.title("Real-Time File Organizer")

tk.Label(root, text="Select Folder:").grid(row=0, column=0, padx=10, pady=10)
folder_entry = tk.Entry(root, width=50)
folder_entry.grid(row=0, column=1, padx=10, pady=10)
tk.Button(root, text="Browse", command=browse_folder).grid(row=0, column=2, padx=10, pady=10)

tk.Button(root, text="Organize Now", command=organize_files).grid(row=1, column=1, pady=10)
tk.Button(root, text="Start Auto-Organizing", command=schedule_organizing).grid(row=2, column=1, pady=10)

root.mainloop()
