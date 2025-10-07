import datetime
import tkinter as tk
from tkinter import ttk
from tkinter import font as tkfont
import random

# --- Fun Facts Data ---
# This list holds 366 facts, indexed by the day of the year (0 to 365).
# Day 1 (Jan 1) is index 0. Day 366 (Dec 31 in a leap year) is index 365.
# Feel free to replace the placeholder facts with your own!

DAILY_FACTS = [
    # Jan 1 (Day 1, Index 0)
    "A typical cloud weighs over 1 million pounds.",
    # Jan 2 (Day 2, Index 1)
    "The shortest war in history was between Britain and Zanzibar on August 27, 1896, lasting only 38 to 45 minutes.",
    # Jan 3 (Day 3, Index 2)
    "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still edible.",
    # Jan 4 (Day 4, Index 3)
    "It is impossible for most people to lick their own elbow.",
    # Jan 5 (Day 5, Index 4)
    "The total weight of all the ants on Earth is estimated to be about the same as the total weight of all humans.",
    # Jan 6 (Day 6, Index 5)
    "Octopuses have three hearts: two pump blood through the gills, and one circulates blood to the rest of the body.",
    # Jan 7 (Day 7, Index 6)
    "A day on Venus is longer than a year on Venus. It takes 243 Earth days to rotate and 225 Earth days to orbit the sun.",
    # Jan 8 (Day 8, Index 7)
    "There are more fake flamingos in the world than real flamingos.",
    # Jan 9 (Day 9, Index 8)
    "The smell of rain is called 'petrichor'.",
    # Jan 10 (Day 10, Index 9)
    "Chewing gum while peeling onions can prevent you from crying.",
    # Placeholder facts for the rest of the year (366 facts total)
    *[f"Placeholder fact for the {i+1}th day of the year. Replace me with a real fact!" for i in range(10, 366)]
]

def get_fact_of_the_day():
    """
    Retrieves the fun fact corresponding to the current day of the year.
    """
    
    # Get the current date
    today = datetime.date.today()
    
    # tm_yday returns the day of the year (1 for Jan 1, up to 365/366)
    day_of_year = today.timetuple().tm_yday
    
    # Since Python lists are 0-indexed, we subtract 1
    fact_index = day_of_year - 1

    # Ensure the list contains enough facts for the current day
    if fact_index >= len(DAILY_FACTS):
        # Fallback fact if the date is beyond the list size
        return f"Fact list only contains {len(DAILY_FACTS)} facts. Please add more facts for day {day_of_year}."

    return DAILY_FACTS[fact_index]

def create_gui():
    """
    Creates and runs the Tkinter GUI application.
    """
    root = tk.Tk()
    root.title("Daily Fun Fact")
    
    # --- Get Today's Info ---
    today = datetime.date.today()
    full_date_str = today.strftime('%A, %B %d, %Y')
    day_of_year = today.timetuple().tm_yday
    fun_fact = get_fact_of_the_day()

    # --- Configuration ---
    root.geometry("600x350")
    root.resizable(False, False)
    
    # Define custom fonts
    header_font = tkfont.Font(family="Arial", size=16, weight="bold")
    date_font = tkfont.Font(family="Arial", size=12)
    fact_font = tkfont.Font(family="Arial", size=14)

    # Apply a minimal style theme
    style = ttk.Style(root)
    # This theme looks clean and modern on Windows 11
    style.theme_use('winnative') 

    # --- Main Frame (Padding and Centering) ---
    main_frame = ttk.Frame(root, padding="20 20 20 20")
    main_frame.pack(fill='both', expand=True)

    # --- Title ---
    title_label = ttk.Label(main_frame, text="🧠 Today's Fun Fact", font=header_font)
    title_label.pack(pady=(0, 15))

    # --- Date & Day of Year ---
    date_text = f"📅 Date: {full_date_str}\n🗓️ Day of Year: {day_of_year}"
    date_label = ttk.Label(main_frame, text=date_text, font=date_font)
    date_label.pack(pady=(0, 20))

    # --- Fact Content Frame (for background/border) ---
    fact_frame = ttk.Frame(main_frame, relief="groove", borderwidth=2, padding="15 15 15 15")
    fact_frame.pack(fill='x', padx=10, pady=(0, 20))
    
    # --- Fun Fact Text (using a label that wraps) ---
    fact_label = ttk.Label(
        fact_frame,
        text=fun_fact,
        font=fact_font,
        wraplength=500, # Wraps text to fit the width
        justify=tk.CENTER
    )
    fact_label.pack(fill='both', expand=True)
    
    # Start the Tkinter event loop
    root.mainloop()

def main():
    """
    Replaced the command-line output with the GUI function call.
    """
    create_gui()

# Execute the main function when the script is run
if __name__ == "__main__":
    main()
