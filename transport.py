from pathlib import Path
from datetime import datetime

file_path = Path(__file__).resolve().with_name("Log.txt")

def LogTXTCheck():
    if file_path.is_file():
        print("File exists, continuing!")
        return True
    else:
        now = datetime.now()
        current_date = now.date()
        current_time = now.time()
        print("File does not exist, creating file and continuing onwards.")
        with open(file_path, "a", encoding="utf-8") as file:
            file.write(f"New file succesfully created at {current_time} on {current_date}.\n")
        return True

def Send():
    if LogTXTCheck() is True:
        now = datetime.now()
        current_date = now.date()
        current_time = now.time()
        print("File found, continuing...")
        print("Enter your message below: ")
        User_entered_message = input("> ")
        with open(file_path, "a", encoding="utf-8") as file:
            file.write(f"UM|{current_date}|{current_time}| {User_entered_message}\n")
    else:
        LogTXTCheck()

def See():
    if LogTXTCheck() is True:
        print("Reading message history: ")
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                if line.startswith("UM|"):
                    print(line.removeprefix("UM|"))
    else:
        print("File does not exist, continuing...")
        LogTXTCheck()