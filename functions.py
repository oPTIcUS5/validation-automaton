"""
Automata finito
"""

def get_alphabet(string, id):
    """
    get the alphabet from the full name and id
    """

    string = string.lower().split()
    
    print("The string is: ", string)

    alphabet = []
    alphabet1 = []

    for word in string:
        for letter in word:
            if letter not in alphabet:
                alphabet.append(letter)
    
    for number in id:
        if number not in alphabet1:
            alphabet1.append(number)
    
    for letter in alphabet1:
        integer = int(letter)
        alphabet.append(integer)
    
    alphabet.append(".")
    
    print("the alphabet is: ")
    print(alphabet)

    return alphabet


def get_initials(string):
    """
    get the initials from the full name
    """
    
    initials = []

    string = string.lower().split()

    for word in string:
        if word[0] not in initials:
            initials.append(word[0])
    
    print(f"the initials are: {initials}")
    
    return initials


def validate_string(string, alphabet, initials, id):
    """
    validate the string based on the given conditions
    1. it has to start with a number from your id.
    2. There can be one or more dots, but NO two consecutive dots.
    3. It has to contain your initials at least once.
    4. The string to be analyzed must contain letters and numbers ONLY from your full name and id.
    5. It has to end with a dot followed by your id (without spaces between them).
    """

    if ".." not in string:

        if string[0] in alphabet and string[0].isdigit():

            digits_in_string = {int(c) for c in string if c.isdigit()}

            if digits_in_string.issubset(set(alphabet)):
                
                characters_in_string = {c for c in string if c.isalpha()}
                
                if characters_in_string.issubset(set(alphabet)):

                    init = "".join(initials)

                    if init in string:
                    
                        if string.endswith(f".{id}"):
                            print("is valid")
                        else:
                            print("is not valid")
                    else:
                        print(f"the string does not contain the initials {init}, it is not valid")
                else:
                    print("the string contains characters that are not valid in the alphabet, it is not valid")
            else:
                print("the string contains numbers that are not valid in the alphabet, it is not valid")
        else:
            print("the string does not start with a number from the id, it is not valid")
    else:
        print("the string contains two consecutive dots, it is not valid")