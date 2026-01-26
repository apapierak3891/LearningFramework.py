
# Program pyta jaki procent napiwku doliczyc i 
# dzieli rachunek w knajpie na podana ilosc ludzi

# zeby uzywac clear screen:
import os 


def tip_calculator():
    os.system('clear')
    print(f'Program pyta jaki procent napiwku doliczyc i \n'
            'dzieli rachunek w knajpie na podana ilosc ludzi. \n'
            'grosze podawaj po kropce a nie po przecinku \n')
    jeszcze_raz='y'
    run_count = 0
    while jeszcze_raz == 'y':
        if run_count > 0:
            os.system('clear')


        while True:
            try:
                bill = float(input('Enter the bill amount: '))
                break
            except ValueError:
                print('\nPlease enter valid numbers!')
        while True:
            try:
                tip_percent = float(input('Enter tip percentage: '))
                break
            except ValueError:
                print('\nPlease enter valid numbers!')
        while True:
            try:
                people = float(input('How many people to split?: '))
                break
            except ValueError:
                print('\nPlease enter valid numbers!')


        # Obliczenia
        tip_amount = bill * (tip_percent / 100)
        total_with_tip = bill + tip_amount
        per_person = total_with_tip / people

        print(f'bill = {bill}')
        print(f'tip % = {tip_percent}')
        print(f'people to split = {people}')
        print(f'tip amount = {tip_amount}')
        print(f'bill + tip = {total_with_tip}')
        print(f'per person = {per_person}')
        run_count =+ 1
        jeszcze_raz = input('Run one more time? (y):') or 'y'


#wywolanie funkcji odkomentowane tylko na potrzeby odpalenia samej procedury (jak jest odkomentowane to uruchamia sie juz podczas importu)

#tip_calculator()