#Ronit Singh TJHSST Latin 2 period 4
#Heroes Project
#Chosen Hero: Hercules (12 labors game)
#Language: Python


#intializing the values of hercules and and data for labors
hercules = {
        "health":100,
        "stamina":100,
        "strength":10
    }

labors = [
    {"name": "Nemean Lion", "difficulty": 8, "actions": [
        {"action": "Use brute force", "health_change": -15, "stamina_change": -20, "success": True},
        {"action": "Use strategy to choke the lion", "health_change": -10, "stamina_change": -10, "success": True},
        {"action": "Try to outrun the lion", "health_change": -20, "stamina_change": -30, "success": False}
    ]},
    {"name": "Lernaean Hydra", "difficulty": 10, "actions": [
        {"action": "Attack heads directly", "health_change": -25, "stamina_change": -20, "success": False},
        {"action": "Burn heads after cutting", "health_change": -15, "stamina_change": -15, "success": True},
        {"action": "Use club to smash heads", "health_change": -20, "stamina_change": -20, "success": False}
    ]},
    {"name": "Ceryneian Hind", "difficulty": 5, "actions": [
        {"action": "Chase it tirelessly", "health_change": -10, "stamina_change": -25, "success": True},
        {"action": "Use a net to trap it", "health_change": -5, "stamina_change": -10, "success": True},
        {"action": "Sneak up quietly", "health_change": -2, "stamina_change": -5, "success": False}
    ]},
    {"name": "Erymanthian Boar", "difficulty": 7, "actions": [
        {"action": "Lure it into a trap", "health_change": -10, "stamina_change": -15, "success": True},
        {"action": "Face it head-on", "health_change": -20, "stamina_change": -25, "success": True},
        {"action": "Scare it off", "health_change": -5, "stamina_change": -10, "success": False}
    ]},
    {"name": "Augean Stables", "difficulty": 6, "actions": [
        {"action": "Divert river to clean", "health_change": 0, "stamina_change": -20, "success": True},
        {"action": "Shovel manure manually", "health_change": -15, "stamina_change": -30, "success": True},
        {"action": "Attempt to negotiate with king", "health_change": 0, "stamina_change": -5, "success": False}
    ]},
    {"name": "Stymphalian Birds", "difficulty": 9, "actions": [
        {"action": "Use a bow and arrows", "health_change": -5, "stamina_change": -15, "success": True},
        {"action": "Scare them with noise", "health_change": -10, "stamina_change": -5, "success": True},
        {"action": "Chase birds away by running", "health_change": -10, "stamina_change": -20, "success": False}
    ]},
    {"name": "Cretan Bull", "difficulty": 8, "actions": [
        {"action": "Wrestle the bull to the ground", "health_change": -20, "stamina_change": -25, "success": True},
        {"action": "Lasso the bull", "health_change": -10, "stamina_change": -15, "success": True},
        {"action": "Try to scare it away", "health_change": -5, "stamina_change": -10, "success": False}
    ]},
    {"name": "Mares of Diomedes", "difficulty": 7, "actions": [
        {"action": "Tame the horses calmly", "health_change": -5, "stamina_change": -10, "success": True},
        {"action": "Fight off the stable guards", "health_change": -15, "stamina_change": -20, "success": True},
        {"action": "Try to feed the horses", "health_change": -10, "stamina_change": -15, "success": False}
    ]},
    {"name": "Belt of Hippolyta", "difficulty": 8, "actions": [
        {"action": "Negotiate with Hippolyta", "health_change": 0, "stamina_change": -10, "success": True},
        {"action": "Battle the Amazons", "health_change": -25, "stamina_change": -30, "success": True},
        {"action": "Steal it stealthily", "health_change": -10, "stamina_change": -15, "success": False}
    ]},
    {"name": "Cattle of Geryon", "difficulty": 9, "actions": [
        {"action": "Defeat Geryon in battle", "health_change": -30, "stamina_change": -30, "success": True},
        {"action": "Sneak away with the cattle", "health_change": -10, "stamina_change": -20, "success": True},
        {"action": "Try to tame the cattle", "health_change": -15, "stamina_change": -15, "success": False}
    ]},
    {"name": "Apples of Hesperides", "difficulty": 10, "actions": [
        {"action": "Ask Atlas for help", "health_change": 0, "stamina_change": -5, "success": True},
        {"action": "Find the apples alone", "health_change": -15, "stamina_change": -25, "success": True},
        {"action": "Fight the guardians", "health_change": -20, "stamina_change": -30, "success": False}
    ]},
    {"name": "Cerberus", "difficulty": 12, "actions": [
        {"action": "Battle Cerberus directly", "health_change": -30, "stamina_change": -35, "success": True},
        {"action": "Negotiate with Hades", "health_change": 0, "stamina_change": -10, "success": True},
        {"action": "Try to sneak Cerberus out", "health_change": -10, "stamina_change": -15, "success": False}
    ]}
]

#uses play_labor function to loop through the data listed abovve and uses it for the game.

def play_labor(labors, game_running):
    for labor in labors:
        print(f"\n"
            f"Your current labor is: {labor['name']}\n")
        for i, action in enumerate(labor["actions"]):
            print(f"{i + 1}. {action['action']}. (Health: {action['health_change']} Stamina: {action['stamina_change']})")

        # Take user input
        choice = int(input("Enter the number of your chosen action: ")) - 1
        selected_action = labor["actions"][choice]

        # Update Hercules' health and stamina
        hercules['health'] += selected_action['health_change']
        hercules['stamina'] += selected_action['stamina_change']

        # Check success of the labor based on action and stamina level
        if selected_action["success"] and hercules['stamina'] >= labor["difficulty"]:
            print(f"Success! You completed the {labor['name']}.")
            completed_labors.append(labor["name"])
        else:
            if hercules['stamina'] < labor["difficulty"]:
                    print(f"Failed! You ran out of stamina and were unable to complete the {labor['name']}.")
            elif hercules['health'] <= 0:
                print(f"Failed! Hercules' health reached 0 and he fell in battle during the {labor['name']}.")
            else:
                print(f"Failed! The {labor['name']} proved too challenging this time.")
            game_running = False
            break

        # Check if Hercules is still alive
        if hercules['health'] <= 0:
            print("Hercules has fallen! Game Over.")
            game_running = False
            break

                  
#intro "screen"
completed_labors = []
game_running = True
Name = input("\n"
    "Enter your name: ")

input_intro = input(f"\n"
    f"Salve {Name}! Welcome to PyHeroes! Here you get take on Hercules' labors in your own way! \n"
    "Type 'start' to begin. \n"
    "Type 'help' for directions on how to play. \n"
    "Type 'quit' to exit. \n")

if input_intro.lower() == "start":
    play_labor(labors, True)
elif input_intro.lower() == "help":
    help_input = input("\n"
          "This is how the game works: \n"
          "You go in chronological order of the labors happened in the life of Hercules\n"
          "You will have to choose one of the actions given\n"
          "Each action has it's own stamina and health cost\n"
          "If you choose the right action and you have any health or stamina left,\n"
          "You will win the labor and move on to the next one\n"
          "Complete all 12 labors to win the game!\n"
          "Type 'start' to begin. \n"
          "Type 'quit' to exit. \n")
    if help_input.lower() == "start":
        play_labor(labors, True)
    elif help_input.lower() == "quit":
        game_running = False
    else:
        input_intro = input(f"\n"
        "Error! You did not choose any of the options below, please do so. \n"
        "Type 'start' to begin. \n"
        "Type 'quit' to exit. \n")
elif input_intro .lower == "quit":
     game_running = False
else:
    input_intro = input(f"\n"
    "Error! You did not choose any of the options below, please do so. \n"
    "Type 'start' to begin. \n"
    "Type 'help' for directions on how to play\n"
    "Type 'quit' to exit. \n")
