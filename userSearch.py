import search
#import data
import pandas as pd
import numpy as np

#(implemented 11/16)

def userInput():

    choice = ''
    confirm_quit = False
    
    while (confirm_quit != True):
        print("Welcome! Choose an option below\n-------------------------")
    
    
        choice = input("(F) How do you feel? - (H) Feeling hungry?\n Choose here (press Q to quit): ").upper()

        if (choice == 'F'):
            user_description = input(str("Describe your mood: "))
        elif (choice == 'H'):
            user_description = input(str("What ingredients do you have: "))
            userIngredients(user_description)
            

        elif (choice == 'Q'):
            choice_confirm = input("You are about to quit the program. Confirm? Y/N: ").upper()

            if (choice_confirm == 'N'):
                confirm_quit = False
                print("Returning to program...\n")
                
            elif (choice_confirm == 'Y'):
                confirm_quit = True
                print("Exiting... Goodbye!")
                


def userIngredients(ingredient_string):
    '''userIngredients converts input into a list of chars then a list of strings. if 3 are identical, give that recipe'''
        
    ingredient_lst = [item.strip()for item in ingredient_string.split(",") if item.strip()]
    print(f"You have {len(ingredient_lst)} ingredients. \n{ingredient_lst}\n")
    search(ingredient_lst)

def userMood(mood_string):
    '''userMood converts input into a list of chars then a list of strings. if word is present or any variant, return music'''
    ingredient_lst = [mood.strip()for mood in mood_string.split(",") if mood.strip()]
    search(mood_string)
    

def main():

    userInput() #activate once to prevent the user from going back in even if confirmed
    
main()
    
