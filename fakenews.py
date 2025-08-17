import random


subjects = [
    "Sharukh khan",
    "Virat kohli",
    "Nirmala Sitharaman",
    "A mumbai cat",
    "A group of monkeys",
    "prim minister modi",
    "auto rickshaw driver from delhi"
]


actions = [
    "lunches",
    "cancels",
    "dance with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at red fort",
    "in mumbai local train",
    "a plate of samosa",
    "inside parliament",
    "at Ganga ghat",
    "during IPL match",
    "at india gate"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing}"

    print("\n"+headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if user_input== "no":
        break

    print("\nThanks for using the Fake News Headline Generator. Have a fun day!")