
# zeby uzywac clear screen i czyszczenie linii:
import os

def secret_auction():
    hammer = r'''
                             \---------/
                              )_______(
                              |"""""""|_.-._,.---------.,_.-._
                              |       | | |               | | ''-.
                              |       |_| |_             _| |_..-'
                              |_______| '-' `'---------'` '-'
                              )"""""""(
                             /_________\
                            /`'-------'`\
                           .-------------.
                          /_______________\
    '''

    def clear_line():
        """Clear current line, move coursor line up, clear to the end of line, do not go to next line"""
        print("\033[F\033[K", end='')

    def get_int(prompt="Podaj liczbę: "):
        """
        Gets an integer from the user with validation.
        Repeats until successful, clearing invalid entries.
        """
        while True:
            try:
                value = int(input(prompt))
                return value
            except ValueError:
                input('Input correct value...')
                print("\033[F\033[K", end='')
                print("\033[F\033[K", end='')
                
    again = 'y'
    while again == 'y' or again == 'Y':
        os.system('clear')
        user_bids_d = {}
        print('Program collects input of bids from users and then shows the highest bidder and bid.')
        print(hammer)
        more_users = 'y'

        while more_users == 'y' or more_users == 'Y':
            user = input('Username: ')
            bid = get_int('What is your bid $: ')
            clear_line()
            user_bids_d[user] = bid
            more_users = input('Is there another user? [y/N]:')
            clear_line()
        
        highest_user = ''
        highest_bid = 0

        for user in user_bids_d:
            if user_bids_d[user] > highest_bid:
                highest_bid = user_bids_d[user]
                highest_user = user

        print(f"\nThe winner is {highest_user} with a bid of ${highest_bid}")
        print(f"All bids: {user_bids_d}")  

        #print(user_bids_d)
        again = input('Run program again? [Y/n]:') or 'y'

#secret_auction()
