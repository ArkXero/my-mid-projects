import random

def get_game_mode():
    return input("\n"
                 "Welcome to GamblePy, the digital world's best gambling spot! Currently we have: Slot machine \n"
                 "Which gamemode would you like to play? \n"
                 "(Please put a space between all words, ex: black Jack, Slot Machine, poker. Lower and uppercase dont matter): \n").lower()

def place_bet(tokens):
    while True:
        try:
            bet = int(input("Enter your bet amount: \n"))
            if bet <= 0:
                print("Bet must be a positive integer. Please try again.")
            elif bet > tokens:
                print("You do not have enough tokens to bet that amount. Please try again.")
            else:
                return bet
        except ValueError:
            print("Invalid input. Please enter a positive integer.")

def roll_slots():
    return random.randint(1, 7), random.randint(1, 7), random.randint(1, 7)

def update_tokens(tokens, bet, roll1, roll2, roll3):
    if roll1 == roll2 == roll3:
        print(f"You won {bet * 2} tokens!")
        tokens += bet * 2
    elif roll1 == roll2 or roll1 == roll3 or roll2 == roll3:
        print(f"You won {bet} tokens!")
        tokens += bet
    else:
        print(f"You lost {bet} tokens.")
        tokens -= bet
    return tokens

def play_slot_machine():
    tokens = 100
    print("Welcome to the GamblePy Slot Machine Game! \n"
          "Here's how the game works:\n"
          "You begin by entering your bet amount in tokens. You start with 100 tokens. \n"
          "The slot machine rolls, and based on the roll, your lose or gain money. \n"
          "\"Audentes Fortuna adiuvat\" player, Fortune favors the bold!"
          "\n")
    while True:
        bet = place_bet(tokens)
        print("You have bet", bet, "tokens.")
        tokens -= bet
        print("You have", tokens, "tokens left.")
        roll1, roll2, roll3 = roll_slots()
        print("You rolled a", roll1, roll2, roll3)
        tokens = update_tokens(tokens, bet, roll1, roll2, roll3)
        print(f"You have {tokens} tokens left.")
        if tokens <= 0:
            print("You have run out of tokens. Game over!")
            break

def main():
    game_mode = get_game_mode()
    if game_mode == "slot machine":
        play_slot_machine()
    else:
        print("Invalid game mode selected. Exiting the game.")

if __name__ == "__main__":
    main()






