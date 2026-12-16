# ==========================================
# PROJECT 01: PERSONAL ASSISTANT AGENT
# Language: Python
# ==========================================

from datetime import datetime
from pathlib import Path


# ------------------------------------------
# 1. PROJECT CONFIGURATION
# ------------------------------------------

NOTES_FILE = Path(__file__).parent / "notes.txt"

user_name = None


# ------------------------------------------
# 2. GREETING FUNCTION
# ------------------------------------------

def greet_user():

    print("\n================================")
    print("       PERSONAL ASSISTANT")
    print("================================")

    print("Hello! I am your Personal Assistant.")

    name = input("\nWhat is your name? ").strip()

    if name:
        global user_name
        user_name = name
        print(f"\nNice to meet you, {user_name}!")

    else:
        print("\nNice to meet you!")


# ------------------------------------------
# 3. HELP FUNCTION
# ------------------------------------------

def show_help():

    print("\nHere are the commands you can use:")

    print("""
    hello          - Greet the assistant
    my name is ... - Tell the assistant your name
    my name        - Display your name
    time           - Show current time
    date           - Show current date
    note ...       - Save a personal note
    show notes     - Display saved notes
    help           - Show available commands
    exit           - Close the assistant
    """)


# ------------------------------------------
# 4. TIME FUNCTION
# ------------------------------------------

def show_time():

    current_time = datetime.now().strftime("%I:%M:%S %p")

    print(f"\nCurrent time: {current_time}")


# ------------------------------------------
# 5. DATE FUNCTION
# ------------------------------------------

def show_date():

    current_date = datetime.now().strftime("%A, %d %B %Y")

    print(f"\nToday's date: {current_date}")


# ------------------------------------------
# 6. SAVE USER NAME
# ------------------------------------------

def remember_name(command):

    global user_name

    name = command[11:].strip()

    if name:

        user_name = name

        print(f"\nNice to meet you, {user_name}!")

    else:

        print("\nPlease tell me your name.")


# ------------------------------------------
# 7. DISPLAY USER NAME
# ------------------------------------------

def show_name():

    if user_name:

        print(f"\nYour name is {user_name}.")

    else:

        print("\nI don't know your name yet.")

        print("Tell me by typing: my name is [your name]")


# ------------------------------------------
# 8. SAVE NOTES
# ------------------------------------------

def save_note(command):

    note = command[5:].strip()

    if not note:

        print("\nPlease write something after 'note'.")

        return

    with open(NOTES_FILE, "a", encoding="utf-8") as file:

        file.write(note + "\n")

    print("\nYour note has been saved successfully!")


# ------------------------------------------
# 9. SHOW SAVED NOTES
# ------------------------------------------

def show_notes():

    if not NOTES_FILE.exists():

        print("\nYou haven't saved any notes yet.")

        return

    with open(NOTES_FILE, "r", encoding="utf-8") as file:

        notes = file.readlines()

    if not notes:

        print("\nYour notes list is empty.")

    else:

        print("\n========== YOUR NOTES ==========")

        for number, note in enumerate(notes, start=1):

            print(f"{number}. {note.strip()}")


# ------------------------------------------
# 10. COMMAND PROCESSING
# ------------------------------------------

def process_command(command):

    command = command.strip()

    lower_command = command.lower()

    if lower_command in ["hello", "hi", "hey"]:

        print("\nHello! How can I help you?")

    elif lower_command.startswith("my name is "):

        remember_name(command)

    elif lower_command in ["my name", "what is my name"]:

        show_name()

    elif lower_command == "time":

        show_time()

    elif lower_command == "date":

        show_date()

    elif lower_command.startswith("note "):

        save_note(command)

    elif lower_command == "show notes":

        show_notes()

    elif lower_command == "help":

        show_help()

    elif lower_command in ["exit", "quit", "bye"]:

        print("\nGoodbye! Have a wonderful day.")

        return False

    else:

        print("\nSorry, I don't understand that command.")

        print("Type 'help' to see available commands.")

    return True


# ------------------------------------------
# 11. MAIN AGENT LOOP
# ------------------------------------------

def run_agent():

    greet_user()

    show_help()

    running = True

    while running:

        command = input("\nYou: ")

        running = process_command(command)


# ------------------------------------------
# 12. START THE AGENT
# ------------------------------------------

if __name__ == "__main__":

    run_agent()