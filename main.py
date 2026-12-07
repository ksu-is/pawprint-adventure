def start_game():
    print("Welcome to PawPrint Adventure!")
    print("Help a lost pet find its way home.")

    player_name = input("What is your name? ")
    print(f"Good luck, {player_name}!")
    print("You begin at home.")

    inventory = []
    treat_available = True
    dog_distracted = False

    while True:
        action = input(
            "Type look, take treat, use treat, inventory, or quit: "
        ).strip().lower()

        if action == "look":
            if dog_distracted:
                print("The dog is distracted. The paw prints lead down the path.")
            elif treat_available:
                print("Paw prints lead outside. A dog blocks the path, and you see a treat on the floor.")
            else:
                print("Paw prints lead outside, but the dog is still blocking the path.")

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

