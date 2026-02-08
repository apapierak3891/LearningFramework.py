# zeby uzywac clear screen:
import os
# zeby uzywac losowosci 
import random
# Import procedury hello_world z folderu(modulu) HelloWorld
from HelloWorld.hello_world import hello_world
# Import procedury tip_calculator z folderu(modulu) TipCalculator
from TipCalculator.tip_calculator import tip_calculator
# Import procedury treasure_hunt z folderu(modulu) TreasureHunt
from TreasureHunt.treasure_hunt import treasure_hunt
# Import procedury rock_paper_scissors z folderu(modulu) RockPaperScissors
from RockPaperScissors.RockPaperScissors import rock_paper_scissors
# Import procedury password_generator z folderu(modulu) PasswordGenerator
from PasswordGenerator.PasswordGenerator import password_generator
# Import procedury hangman z folderu(modulu) Hangman
from Hangman.hangman import hangman
# Import procedury caesar_shift_cipher z folderu (modulu) CaesarShiftCipher
from CaesarShiftCipher.CaesarShiftCipher import caesar_shift_cipher
# Import procedury secret_auction z folderu (modulu) SecretAuction
from SecretAuction.SecretAuctioin import secret_auction
# Import of procedure calculator from directory(module) Calculator
from Calculator.Calculator import calculator
from BlackJack.BlackJack import black_jack
from NumberGuess.NumberGuess import number_guess
from HigherLower.HigherLower import higher_lower
from CoffeeMachine.CoffeeMachine import coffee_machine


def menu():
    while True:
        os.system('clear')
        print('===== WELCOME IN LEARNING FRAMEWORK =====')
        print('')
        print('MENU ENTRIES:')
        print('')
        print('1  - hello world')
        print('2  - tip calculator')
        print('3  - treasure hunt')
        print('4  - rock paper scissors')
        print('5  - password generator')
        print('6  - hangman')
        print('7  - caesar shift cipher')
        print('8  - secret auction')
        print('9  - calculator')
        print('10 - black jack')
        print('11 - number guess')
        print('12 - higher lower')
        print('13 - coffee machine')
        #
        # tu dodam opje do wlaczania innych programow
        #
        #
        print('99 - finish?')
        print('')
        print('=========================================')
        try:
            option = int(input('What to do? '))
            return option # Return opcji i wyjście z funkcji
        except ValueError:
            print('\nPlease enter a number!')
            input('Press Enter to continue...')

option = 0
while option != 99:
    option = menu()
    match option:
        case 1:
            hello_world()
        case 2:
            tip_calculator()
        case 3:
            treasure_hunt()
        case 4:
            rock_paper_scissors()
        case 5:
            password_generator()
        case 6:
            hangman()
        case 7:
            caesar_shift_cipher()
        case 8:
            secret_auction()
        case 9:
            calculator()
        case 10:
            black_jack()
        case 11:
            number_guess()
        case 12:
            higher_lower()
        case 13:
            coffee_machine()
        #
        # tu dodam inne programy zawarte w procedurach
        #
        #
        case 99:
            print('Goodbye!')
        case _:
            print('\nInvalid option!')
            input('Press Enter to continue...')