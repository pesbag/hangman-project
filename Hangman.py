# The url of my git is: https://github.com/pesbag/hangman-project
# my git is in private mode, my mail is bgdpsh@gmail.com

import random

def chose_random_word(word_lst):
    """
    Chose a random word for a list of words
    :param word_lst: The word to cover
    :return: Randomly selected word
    """
    word=random.choice(word_lst)
    return word

def print_data_to_playr(chosen_word, max_chances):
    """
    Print to the screen the word needs to be cover and the number of attempts left
    :param chosen_word:The word to be display
    :param max_chances: The number of gusses remainig:
    :return:
    """
    print(f"The word you should recover is:{"".join(chosen_word)},you You have {max_chances} attempts left")

def validate_the_player_input():
    """
    Get input from the user and check the validity of it according to the instructions
    :return: None if the input not valid, else returns the input. The input should be one character
    """
    user_input=input("Please guss a letter that should appear in the hidden world: ").lower()
    if len(user_input) != 1 or not user_input.isalpha():
        return None
    return user_input

def treatment_in_user_input(hidden_word, chosen_word, user_input, max_chances, chars_enter_lst):
    """"
    Take the user input and check if the input appear in the hidden word or not
    :param: hidden_word: The hidden word
    :param: chosen_word: The original word
    :param: user_input: The char that the user enterd
    :param: max_chances: The chances remaining to play
    :param: chars_enters_lst: list that hold the worng letters the player enterd
    :return: Nubers of chances remaining
    """
    if user_input not in chosen_word:
        max_chances-=1
        chars_enter_lst.append(user_input)
        print(f"Error: the letter you just enterd is not in the in the world, you already enterd the next characters:{", ".join(chars_enter_lst)}")
    for i in range(0, len(chosen_word)):
        if chosen_word[i]==user_input:
            hidden_word[i]=user_input
    return max_chances
def end_the_game(hidden_word, max_chances):
    """"
    Check the reason the game was ended
    :param hidden_word: The current state of the word being guessed
    :param max_chances: The chances remaining to play
    :return: None
    """
    if max_chances == 0:
        print("Error: You have completed the required number of attempts")
        exit()
    elif "*" not in hidden_word:
        print("Congratulations, you successfully guessed the word!")
    return None

def run_game(word_lst, max_chances):
    """
    Run the main logic of the game. This function is picked a random word from a list and ask the playr to guss guss
    this word until he succed or got mistake 'max_chances' times

    :param word_lst:A list of words available for the game
    :param max_chances: The total number of guessing attempts allowed
    :return: None
    """
    chars_enter_lst = []
    chosen_word=chose_random_word(word_lst)
    hidden_word=["*"]*len(chosen_word)
    while ("*" in hidden_word) and max_chances:
        print_data_to_playr(hidden_word, max_chances)
        user_input=validate_the_player_input()
        if user_input is None:
            continue
        max_chances=treatment_in_user_input(hidden_word, chosen_word, user_input, max_chances, chars_enter_lst)
    end_the_game(hidden_word, max_chances)

def main():
    print("GAME STARING")
    max_chances=5
    word_lst=["avelocitya", "abundant", "resilient", "enigma", "benevolent", "synchronize",
        "eloquent", "pragmatic", "whimsical", "luminous", "substantial", "nostalgia"
              ]
    run_game(word_lst, max_chances)

if __name__=="__main__":
    main()