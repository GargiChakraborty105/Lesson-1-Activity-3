import re, random
from colorama import Fore, init

init(autoreset=True)

destinations = {
    "beaches": [
        "Goa",
        "Puri",
        "Kovalam",
        "Andaman Islands",
        "Digha"
    ],

    "mountains": [
        "Darjeeling",
        "Manali",
        "Shimla",
        "Mussoorie",
        "Gangtok"
    ],

    "cities": [
        "Kolkata",
        "Mumbai",
        "Delhi",
        "Bengaluru",
        "Jaipur"
    ]
}

jokes = [
    "My wallet and I have a special travel relationship. I travel, and it disappears.",
    "I asked my GPS for life advice. It said, 'Recalculating...'",
    "The best souvenir from a trip is usually an empty bank account.",
    "I love traveling because it teaches me how many ways I can get lost.",
    "Vacation calories don't count—they're in a different time zone."
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "What kind of destination are you looking for: beaches, mountains, or cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"You might enjoy visiting {suggestion}.")
        print(Fore.CYAN + "Does that destination interest you? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"Great choice! Hope you have an amazing time in {suggestion}.")
        elif answer == "no":
            print(Fore.RED + "No worries, let's find another option.")
            recommend()
        else:
            print(Fore.RED + "I didn't catch that. Let's try another recommendation.")
            recommend()
    else:
        print(Fore.RED + "I can currently recommend only beaches, mountains, or cities.")
        recommend()

def packing_tips():
    print(Fore.CYAN + "Which destination are you planning to visit?")
    location = normalize_input(input(Fore.YELLOW + "You: "))

    print(Fore.CYAN + "How long will your trip be (in days)?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"Here are some packing tips for a {days}-day trip to {location}:")
    print(Fore.GREEN + "• Pack clothes that can be mixed and matched.")
    print(Fore.GREEN + "• Don't forget your chargers and travel adapters.")
    print(Fore.GREEN + "• Check the weather before you leave.")

def tell_joke():
    print(Fore.YELLOW + random.choice(jokes))

def show_help():
    print(Fore.MAGENTA + "\nHere's what I can help you with:")
    print(Fore.GREEN + "• Travel recommendations (type 'recommendation')")
    print(Fore.GREEN + "• Packing advice (type 'packing')")
    print(Fore.GREEN + "• Travel jokes (type 'joke')")
    print(Fore.CYAN + "Type 'exit' or 'bye' whenever you'd like to leave.\n")

def chat():
    print(Fore.CYAN + "Welcome to TravelBot!")
    name = input(Fore.YELLOW + "May I know your name? ")

    print(Fore.GREEN + f"Hi {name}! Let's plan your next adventure.")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name}: ")
        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke" in user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "Thanks for chatting with me. Have a wonderful journey!")
            break
        else:
            print(Fore.RED + "I'm not sure I understood that. Try asking for recommendations, packing tips, or a joke.")

if __name__ == "__main__":
    chat()