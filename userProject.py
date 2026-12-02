import search


def userInput():
    # This keeps the program running until the user chooses to quit
    confirm_quit = False

    while not confirm_quit:
        print("\nWelcome! Choose an option below")
        print("-------------------------")

        choice = input(
            "(F) How do you feel? - "
            "(H) Feeling hungry?\n"
            "Choose here (press Q to quit): "
        ).upper()

        if choice == "F":
            # Ask the user for a mood and search for matching songs
            user_description = input("Describe your mood: ")
            userMood(user_description)

        elif choice == "H":
            # Ask the user for ingredients and search for recipes
            user_description = input(
                "What ingredients do you have? "
            )
            userIngredients(user_description)

        elif choice == "Q":
            # Ask the user to confirm before closing the program
            choice_confirm = input(
                "You are about to quit the program. Confirm? Y/N: "
            ).upper()

            if choice_confirm == "Y":
                confirm_quit = True
                print("Exiting... Goodbye!")

            elif choice_confirm == "N":
                print("Returning to program...")

        else:
            # This lets the user know if they typed an invalid option
            print("Please choose F, H, or Q.")


def userIngredients(ingredient_string):
    # Separate the ingredients wherever the user types a comma
    ingredient_lst = [
        item.strip()
        for item in ingredient_string.split(",")
        if item.strip()
    ]
    
    if not ingredient_lst:
        print("Please enter at least one ingredient.")
        return

    print(f"\nYou have {len(ingredient_lst)} ingredients:")
    print(ingredient_lst)
    print("\nSearching for recipes...\n")

    # Send the ingredients to the recipe recommendation function
    try:
        results = search.recipe(ingredient_lst)
    except ValueError as error:
        print(error)
        return

    # Display the recipe results one at a time
    for number, result in enumerate(results, start=1):
        print(f"{number}. {result}")


def userMood(mood_string):
    # Separate the mood description into individual words or phrases
    mood_lst = [
        mood.strip()
        for mood in mood_string.split(",")
        if mood.strip()
    ]

    if not mood_lst:
        print("Please enter a mood.")
        return

    print("\nSearching for songs that fit...\n")

    # Send the mood to the song recommendation function
    results = search.songs(mood_lst)

    # Display the song results one at a time
    for number, result in enumerate(results, start=1):
        print(f"{number}. {result}")


def main():
    # Start the menu when the program is run
    userInput()


if __name__ == "__main__":
    main()