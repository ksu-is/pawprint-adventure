def start_game():
    print("Welcome to PawPrint Adventure!")
    print("Help a lost pet find its way home.")

    player_name = input("What is your name? ")
    print(f"Good luck, {player_name}!")
    print("You begin at home.")
    locations = {
        "home": {
            "description": "You are at home. Paw prints lead toward the yard.",
            "connections": ["yard"],
        },
        "yard": {
            "description": "You are in the yard. A dog blocks the path to the park.",
            "connections": ["home", "park"],
        },
        "park": {
            "description": "You are at the park. A person is waiting near the path to school.",
            "connections": ["yard", "school"],
        },
        "school": {
            "description": "You are at school. A teacher is waiting near the exit to the mall.",
            "connections": ["park", "mall"],
        },
        "mall": {
            "description": "You are at the mall. A security guard points toward the outside exit.",
            "connections": ["school", "outside"],
        },
        "outside": {
            "description": "You found the lost pet! Reunited at last!",
            "connections": ["mall"],
        },
    }
    current_location = "home"
    
    inventory = []
    treat_available = True
    dog_distracted = False
    park_riddle_solved = False
    school_riddle_solved = False
    mall_riddle_solved = False

    while True:
        action = input(
            "Type look, go <place>, answer <response>, take treat, use treat, inventory, or quit: "
        ).strip().lower()
        if action.startswith("go "):
            destination = action[3:].strip()
            if destination in locations[current_location]["connections"]:
                if destination == "park" and not dog_distracted:
                    print("The dog blocks your way. Find the treat and use it first.")
                elif destination == "school" and not park_riddle_solved:
                    print("Answer the person's riddle in the park first.")
                elif destination == "mall" and not school_riddle_solved:
                    print("Answer the teacher's riddle at school first.")
                elif destination == "outside" and not mall_riddle_solved:
                    print("Answer the security guard's riddle at the mall first.")
                else:
                    current_location = destination
                    print(locations[current_location]["description"])

                    if current_location == "outside":
                        print("Thanks for helping the lost pet get home!")
                        break
            else:
                print("You can't go there from here.")
        elif action == "look":
            print(locations[current_location]["description"])

            if current_location == "home":
                print("Paw prints lead toward the yard.")
            elif current_location == "yard":
                if dog_distracted:
                    print("The dog is distracted, and the path is clear.")
                elif treat_available:
                    print("A dog blocks the path. You see a treat on the ground.")
                else:
                    print("The dog is still blocking the path.")

            elif current_location == "park":
                print("You see paw prints near a tree.")
                print("A person asks: What animal says meow?")
            elif current_location == "school":
                print("The teacher asks: What animal barks?")

            elif current_location == "mall":
                print("The security guard asks: What animal has a long neck and spots?")
        elif action.startswith("answer "):
            answer = action[7:].strip().lower()

            if current_location == "park":
                if answer == "cat":
                    park_riddle_solved = True
                    print("Correct! The person lets you go to the school.")
                else:
                    print("That's not right. Try again!")

            elif current_location == "school":
                if answer == "dog":
                    school_riddle_solved = True
                    print("Correct! The teacher lets you go to the mall.")
                else:
                    print("That's not right. Try again!")

            elif current_location == "mall":
                if answer == "giraffe":
                    mall_riddle_solved = True
                    print("Correct! The guard points you outside.")
                else:
                    print("That's not right. Try again!")

            else:
                print("There isn't a riddle to answer here.")
        elif action in ("take treat", "get treat"):
            if treat_available:
                inventory.append("treat")
                treat_available = False
                print("You picked up the treat.")
            else:
                print("You already picked up the treat.")

        elif action in ("use treat", "use the treat"):
            if dog_distracted:
                print("The dog is already distracted. The path is clear.")
            elif "treat" in inventory:
                inventory.remove("treat")
                dog_distracted = True
                print("You toss the treat to distract the dog. The path is clear!")
            else:
                print("You need to pick up the treat first.")

        elif action in ("inventory", "inv"):
            if inventory:
                print("You are carrying:", ", ".join(inventory))
            else:
                print("Your inventory is empty.")

        elif action in ("quit", "exit"):
            print(f"Thanks for playing, {player_name}!")
            break

        else:
            print("I don't recognize that action. Try look, take treat, use treat, inventory, or quit.")


start_game()

