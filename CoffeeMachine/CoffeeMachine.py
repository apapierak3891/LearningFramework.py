import os
import time
from datetime import datetime

def coffee_machine():
    print('coffee machine')
    
    resources = {
    'water' : 300,
    'milk' : 200,
    'sugar' : 10,
    'coffee' : 100
    }
    coins = {
        '10 cent' : 5,
        '25 cent' : 5,
        '50 cent' : 5
    }

    os.system('clear')
    print('===== Welcome to CoffeMachine =====')
    print('[1] Espresso   1$   (100ml water, 20g coffee)')
    print('[2] Capuchino  2$   (200ml water, 10g coffee, 100ml milk, 4 sugar cubes)')
    print('[3] Americano  1,5$ (250ml water, 20g coffee, 50ml milk)')
    print('report, refill, coins, off')
    print()
    
    while True:
        user_coin_pool = 0
        user_coin_pool_pieces = []
        user_coin_entry = ''
        option = input('What do you want? :')
        match option:
            case '1':
                print('espresso')
                if resources['water'] >= 100 and resources['coffee'] >= 20:
                    print('resources ok, now give me your money...')
                    print('machine accepts: [1]-10cents, [2]-25cents, and [3]-50cents coins' )
                    print('press "z" to abort and get back your money"')
                    
                    while user_coin_pool < 100:
                        print(f'your current credit: {user_coin_pool}')
                        user_coin_entry = input('one coin at a time, and press "Enter" : ')
                        match user_coin_entry:
                            case '1':
                                user_coin_pool += 10
                                user_coin_pool_pieces.append('10 cent')
                                coins['10 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca                                

                            case '2':
                                user_coin_pool += 25
                                user_coin_pool_pieces.append('25 cent')                               
                                coins['25 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca


                            case '3':
                                user_coin_pool += 50
                                user_coin_pool_pieces.append('50 cent')
                                coins['50 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                            case 'z':
                                print('here is your money:')                                
                                user_coin_pool = 0
                                for coin in user_coin_pool_pieces:
                                    print(f'- {coin}', end='')
                                print()
                                for coin in user_coin_pool_pieces:
                                    coins[coin] -= 1
                                
                                user_coin_pool = 0
                                user_coin_pool_pieces = []
                                input('Press "Enter" to continue ...')
                                for i in range(1, 11):
                                    print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                break

                            case _:
                                input('incorrect value, try again. Enter to continue...')
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                    if user_coin_pool >= 100:
                        resources['water'] -= 100
                        resources['coffee'] -= 20
                        user_change = user_coin_pool - 100
                        user_change_coins = []
                        print('making espresso')
                        for i in range(1, 10):
                            print(f'|', end='', flush=True)
                            time.sleep(1)
                        print()
                        input('be carefull its hot!, Enter to continue...')
                        for i in range(1, 9):
                                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                        # wydac reszte
                        while user_change >= 10:
                            if user_change >= 50 and coins['50 cent'] >= 1:
                                user_change_coins.append('50 cent')
                                user_change -= 50
                                coins['50 cent'] -= 1
                            elif user_change >= 25 and coins['25 cent'] >= 1:
                                user_change_coins.append('25 cent')
                                user_change -= 25
                                coins['25 cent'] -= 1
                            elif user_change >= 10 and coins['10 cent'] >=1:
                                user_change_coins.append('10 cent')
                                user_change -= 10
                                coins['10 cent'] -=1
                        print('here is your change: ')
                        print(user_change_coins)
                        input('have a nice day, Enter to continue...')
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        
                elif resources['water'] < 100 or resources['coffee'] < 20:
                    print('not enough resources in the machine call for service 800 123 456')
                    input('Enter to continue...')
                    for i in range(1, 5):
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

            case '2':
                print('cappuccino')
                if resources['water'] >= 200 and resources['coffee'] >= 10 and resources['milk'] >= 100 and resources['sugar'] >=4:
                    print('resources ok, now give me your money...')
                    print('machine accepts: [1]-10cents, [2]-25cents, and [3]-50cents coins' )
                    print('press "z" to abort and get back your money"')
                    
                    while user_coin_pool < 200:
                        print(f'your current credit: {user_coin_pool}')
                        user_coin_entry = input('one coin at a time, and press "Enter" : ')
                        match user_coin_entry:
                            case '1':
                                user_coin_pool += 10
                                user_coin_pool_pieces.append('10 cent')
                                coins['10 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                
                            case '2':
                                user_coin_pool += 25
                                user_coin_pool_pieces.append('25 cent')                               
                                coins['25 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                            case '3':
                                user_coin_pool += 50
                                user_coin_pool_pieces.append('50 cent')
                                coins['50 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                            case 'z':
                                print('here is your money:')                                
                                user_coin_pool = 0
                                for coin in user_coin_pool_pieces:
                                    print(f'- {coin}', end='')
                                print()
                                for coin in user_coin_pool_pieces:
                                    coins[coin] -= 1
                                
                                user_coin_pool = 0
                                user_coin_pool_pieces = []
                                input('Press "Enter" to continue ...')
                                for i in range(1, 11):
                                    print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                break

                            case _:
                                input('incorrect value, try again. Enter to continue...')
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                    if user_coin_pool >= 200:
                        resources['water'] -= 200
                        resources['coffee'] -= 10
                        resources['milk'] -= 100
                        resources['sugar'] -= 4

                        user_change = user_coin_pool - 200
                        user_change_coins = []
                        print('making capuccino')
                        for i in range(1, 10):
                            print(f'|', end='', flush=True)
                            time.sleep(1)
                        print()
                        input('be carefull its hot!, Enter to continue...')
                        for i in range(1, 9):
                                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                        # wydac reszte
                        while user_change >= 10:
                            if user_change >= 50 and coins['50 cent'] >= 1:
                                user_change_coins.append('50 cent')
                                user_change -= 50
                                coins['50 cent'] -= 1
                            elif user_change >= 25 and coins['25 cent'] >= 1:
                                user_change_coins.append('25 cent')
                                user_change -= 25
                                coins['25 cent'] -= 1
                            elif user_change >= 10 and coins['10 cent'] >=1:
                                user_change_coins.append('10 cent')
                                user_change -= 10
                                coins['10 cent'] -=1
                        print('here is your change: ')
                        print(user_change_coins)
                        input('have a nice day, Enter to continue...')
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        
                elif resources['water'] < 200 or resources['coffee'] < 10 or resources['milk'] < 100 or resources['sugar'] < 4:
                    print('not enough resources in the machine call for service 800 123 456')
                    input('Enter to continue...')
                    for i in range(1, 5):
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

            case '3':
                print('americano')
                if resources['water'] >= 250 and resources['coffee'] >= 20 and resources['milk'] >= 50:
                    print('resources ok, now give me your money...')
                    print('machine accepts: [1]-10cents, [2]-25cents, and [3]-50cents coins' )
                    print('press "z" to abort and get back your money"')
                    
                    while user_coin_pool < 150:
                        print(f'your current credit: {user_coin_pool}')
                        user_coin_entry = input('one coin at a time, and press "Enter" : ')
                        match user_coin_entry:
                            case '1':
                                user_coin_pool += 10
                                user_coin_pool_pieces.append('10 cent')
                                coins['10 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                
                            case '2':
                                user_coin_pool += 25
                                user_coin_pool_pieces.append('25 cent')                               
                                coins['25 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                            case '3':
                                user_coin_pool += 50
                                user_coin_pool_pieces.append('50 cent')
                                coins['50 cent'] += 1
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                            case 'z':
                                print('here is your money:')                                
                                user_coin_pool = 0
                                for coin in user_coin_pool_pieces:
                                    print(f'- {coin}', end='')
                                print()
                                for coin in user_coin_pool_pieces:
                                    coins[coin] -= 1
                                
                                user_coin_pool = 0
                                user_coin_pool_pieces = []
                                input('Press "Enter" to continue ...')
                                for i in range(1, 11):
                                    print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                break

                            case _:
                                input('incorrect value, try again. Enter to continue...')
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                    if user_coin_pool >= 150:
                        resources['water'] -= 250
                        resources['coffee'] -= 20
                        resources['milk'] -= 50

                        user_change = user_coin_pool - 150
                        user_change_coins = []
                        print('making americano')
                        for i in range(1, 10):
                            print(f'|', end='', flush=True)
                            time.sleep(1)
                        print()
                        input('be carefull its hot!, Enter to continue...')
                        for i in range(1, 9):
                                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

                        # wydac reszte
                        while user_change >= 10:
                            if user_change >= 50 and coins['50 cent'] >= 1:
                                user_change_coins.append('50 cent')
                                user_change -= 50
                                coins['50 cent'] -= 1
                            elif user_change >= 25 and coins['25 cent'] >= 1:
                                user_change_coins.append('25 cent')
                                user_change -= 25
                                coins['25 cent'] -= 1
                            elif user_change >= 10 and coins['10 cent'] >=1:
                                user_change_coins.append('10 cent')
                                user_change -= 10
                                coins['10 cent'] -=1
                        print('here is your change: ')
                        print(user_change_coins)
                        input('have a nice day, Enter to continue...')
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                        
                elif resources['water'] < 250 or resources['coffee'] < 20 or resources['milk'] < 50:
                    print('not enough resources in the machine call for service 800 123 456')
                    input('Enter to continue...')
                    for i in range(1, 5):
                        print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

            case 'refill':
                resources = {
                'water' : 300,
                'milk' : 200,
                'sugar' : 10,
                'coffee' : 100
                }
                print('working in progress', end = '')
                for i in range (1, 4):
                    time.sleep(1)
                    print('.', end='', flush=True)
                print('\n resources added to full capacity')
                input('Enter to continue...')
                for i in range(1, 5):
                    print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

            case 'report':
                for obiekt, ilosc in resources.items():
                    print(f'{obiekt} = {ilosc}')
                print('voltage at 220V 50Hz')
                teraz = datetime.now()
                print(teraz)
                input('Enter to continue...')
                for i in range(1, 9):
                    print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

            case 'coins':
                print(f'Coins in the container:\n 10 cent: {coins['10 cent']}x \n 25 cent: {coins['25 cent']}x \n 50 cent: {coins['50 cent']}x')
                input('Enter to continue...')
                for i in range(1, 7):
                    print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca

            case 'off':
                print('Goodbye', end='')
                for i in range (1, 5):
                    time.sleep(1)
                    print('.', end='', flush=True)
                print()
                break

            case _:
                input('Invalid entry, try again, Enter to continue...')
                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca
                print("\033[F\033[K", end='') #wiersz do gory i wyczysc znaki do konca


#coffee_machine()