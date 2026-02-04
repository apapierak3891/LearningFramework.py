
import os
import random

def black_jack():
    

    again = 'y'
    while again == 'y':
        broker_cards_l = []
        broker_sum = 0
        player_cards_l = []
        player_sum = 0
        figure_set_l = [] #dane z range dla for podczas tworzenia talii
        colour_set_l = ['hearts', 'diamonds', 'clubs', 'spades']
        card_deck_l = []

        os.system('clear')
        print('Welcome in Black Jack game')
        
         # Create deck of cards: list of tuples (figure, colour)
        for figure in range(1, 14):
            for colour in colour_set_l:
                card_deck_l.append((figure, colour))
        
        # Deal 2 cards to broker
        for _ in range(2):
            card = random.choice(card_deck_l)
            broker_cards_l.append(card)
            card_deck_l.remove(card)  # Remove the drawn card from deck
        
        # Deal 2 cards to player
        for _ in range(2):
            card = random.choice(card_deck_l)
            player_cards_l.append(card)
            card_deck_l.remove(card)  # Remove the drawn card from deck
        
        # Display initial cards
        print(f"\nBroker's first card: {broker_cards_l[0]}")
        print(f"Your cards: {player_cards_l}")

        # Calculate initial sums
        for card in broker_cards_l:
            figure = card[0]
            broker_sum += figure
        
        for card in player_cards_l:
            figure = card[0]
            player_sum += figure
        
        print(f"Your current sum: {player_sum}")

        # Player's turn
        while player_sum < 21:
            action = input("\nDo you want to (h)it or (s)tand? ").lower()
            if action == 'h':
                card = random.choice(card_deck_l)
                player_cards_l.append(card)
                card_deck_l.remove(card)
                
                figure = card[0]
                player_sum += figure
                
                print(f"You drew: {card}")
                print(f"Your cards: {player_cards_l}")
                print(f"Your total: {player_sum}")
                
                if player_sum > 21:
                    print("Bust! You lose!")
                    break
            else:
                break

        if player_sum <= 21:
            print(f"\nBroker's cards: {broker_cards_l}")
            print(f"Broker's total: {broker_sum}")
            
            while broker_sum < 17 and player_sum <= 21:
                card = random.choice(card_deck_l)
                broker_cards_l.append(card)
                card_deck_l.remove(card)
                
                figure = card[0]
                if figure > 10:
                    broker_sum += 10
                else:
                    broker_sum += figure
                
                print(f"\nBroker draws: {card}")
                print(f"Broker's cards: {broker_cards_l}")
                print(f"Broker's total: {broker_sum}")
            
            # Determine winner
            if broker_sum > 21:
                print("Broker busts! You win!")
            elif broker_sum > player_sum:
                print("Broker wins!")
            elif player_sum > broker_sum:
                print("You win!")
            else:
                print("It's a tie!")
        
        again = input('\nOne more game? [Y/n]: ').lower() or 'y'


#black_jack()
    