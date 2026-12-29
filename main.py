
from transport import LogTXTCheck, See, Send
from datetime import datetime
import questionary
from questionary import Style

Styling = Style([
    ("question", "bold"),
    ("pointer", "#0FFFFF")
])

options = [
    "1. See messages",
    "2. Send messages",
    "3. Exit"
]

while True:
    user_choice: str = questionary.select("What would you like to do: ", options, style=Styling).ask()
    
    if user_choice == "1. See messages":
        See()
    elif user_choice == "2. Send messages":
        Send()
    elif user_choice == "3. Exit":
        break
