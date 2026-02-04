
import os
import random

def number_guess():

    again = 'y'

    while again == 'y':
        os.system('clear')
        print('======== Welcome in the guessing number game ========')
        tries = 0
        
        while True:
                difficulty = input('Chose the difficoulty:\n -[1] -hard (5 tries) \n -[2] -easy (10 tries) \n:')
                if difficulty == '1':
                    tries = 5
                    break
                elif difficulty == '2':
                    tries = 10
                    break
                else:
                    print('--- Enter correct value... ---')

        number = random.randint(1, 100)
        your_number = 101
        os.system('clear')
        

        while tries > 0 and your_number != number:
            while True:    
                try:
                    your_number = int(input ('Your guess (1 - 100): '))
                    break
                except ValueError:
                    print('value error, enter correct number...')

            if your_number > number:
                print('You are wrong, this is not the number, the number is LOWER')
                tries -= 1
                print(f'Removing one chance, you have {tries} left.')
                
            elif your_number < number:
                print('You are wrong, this is not the number, the number is HIGHER')
                tries -= 1
                print(f'Removing one chance, you have {tries} left.')
                
            else:
                print('You won this is the number')
                break
            
        if tries == 0:
            print('You LOOSE !!!')

        again = input('Play one more time? [Y/n]').lower() or 'y'

        #print(f'DEBUG --> difficoulty = {difficulty}')
        #print(f'DEBUG --> tries = {tries}')
        #print(f'DEBUG --> number = {number}')
        #print(f'DEBUG --> your_number = {your_number}')



#number_guess()