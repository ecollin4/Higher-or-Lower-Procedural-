import random

SUIT_TUPLE = ('Spades', 'Hearts', 'Clubs', 'Diamonds')
RANK_TUPLE = ('Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King')

NCARDS = 8

#Shuffles deck of cards
def shuffle_deck(deck_list_in):
    shuffled_deck = deck_list_in
    random.shuffle(shuffled_deck)
    return shuffled_deck

#Picks off top card from the deck
def getCard(deck_list_in):
    top_card = deck_list_in.pop()
    return top_card

#Introduction
print('Welcome to Higher and Lower\nYou have to choose whether the next card to be shown will be higher or lower than the current card.')
print('Getting it right adds 20 points while getting it wrong loses 15 points.\nYou begin with 50 points.')
print()

#Create the Deck
startingDeckList = []
for suit in SUIT_TUPLE:
    for number, rank in enumerate(RANK_TUPLE):
        card_dict = {'rank': rank, 'suit': suit, 'value': number + 1}
        startingDeckList.append(card_dict)

score = 50

game = True

while game == True:
    print()
    
    #Shuffle deck and print first card
    game_deck_list = shuffle_deck(startingDeckList)
    current_card_dictionary = getCard(game_deck_list)
    current_card_rank = current_card_dictionary['rank']
    current_card_suit = current_card_dictionary['suit']
    current_card_value = current_card_dictionary['value']
    print(f'Starting card is a {current_card_rank} of {current_card_suit}.')
    
    round = 1

    for card_number in range(0, NCARDS):
        print()
        print(f"Round {round}")
        answer = input(f"Will the next card be 'higher' or 'lower' than {current_card_rank} of {current_card_suit}? ")
        answer = answer.casefold()
        
        next_card_dict = getCard(game_deck_list)
        next_card_rank = next_card_dict['rank']
        next_card_suit = next_card_dict['suit']
        next_card_value = next_card_dict['value']
        
        print()
        print(f"Next card is a {next_card_rank} of {next_card_suit}")
        print()

        higher_lower = next_card_value > current_card_value
        if answer == 'higher' and higher_lower == True:
            score += 20
            print(f"Correct! You gain 20 points! Current Score: {score}")
        elif answer == 'lower' and higher_lower == False:
            score += 20
            print(f"Correct! You gain 20 points! Current Score: {score}")
        else:
            score -= 15
            print(f"Incorrect... You lose 15 points. Current Score: {score}")
        
        current_card_rank = next_card_rank
        current_card_value = next_card_value
        current_card_suit = next_card_suit
        
        if score <= 0:
            print()
            print("You lost this game.")
            game = False
            break
    
        if answer == "exit":
            print()
            print("Exiting")
            game = False
            break

        round += 1
    
    print()
    go_again = input("Would you like to play again? (Y/N): ")
    go_again = go_again.casefold()
    if go_again == 'n':
        break

print()
print("OK bye!!!")
print()