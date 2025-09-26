"""
main
"""

import functions
import sys

def main():

    print("welcome to the finite automaton program")
    print("please enter your full name and id")
    print("enter in lowercase and without accents")

    name = str(input("NAME: "))
    id = int(input("ID: "))
    alphabet = functions.get_alphabet(name, str(id))
    initials = functions.get_initials(name)

    print("""
          ===================================================================================
          these are the conditions:
          1. it has to start with a number from your id.
          2. There can be one or more dots, but NO two consecutive dots.
          3. It has to contain your initials at least once.
          4. The string to be analyzed must contain letters and numbers ONLY from your full name and id.
          5. It has to end with a dot followed by your id (without spaces between them).
          ===================================================================================
          """)
    print("WARNING: if you do not follow the conditions, the program will terminate immediately and you will have to start over.")
    print("you have been warned...")
    print("you can enter as many strings as you want to analyze, just type 'no' when you want to stop.")

    contin = str(input("Contine (yes/no)?: ").lower())
    
    while contin == "yes":

        string = str(input("enter the string to analyze: "))

        functions.validate_string(string, alphabet, initials, id)

        while True:
            contin = str(input("Repeat (yes/no)?: ")).lower()

            if contin != "no" and contin != "yes":
                print("just type 'yes' or 'no'")
            elif contin == "yes":
                break
            elif contin == "no":
                break

    exit()
        
main()


if __name__ == "__main__":
    main()
