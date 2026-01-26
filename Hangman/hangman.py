
# zeby uzywac clear screen:
import os 
# import modolow losowania
import random


def hangman():
    hangman_art = ['''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''','''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''','''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''','''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''','''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''','''
  +---+
  |   |
      |
      |
      |
      |
=========''',]
    one_more_run = 'y'
    while one_more_run == 'y':        
        wordlist = ['bike', 'car', 'plane', 'bus', 'madafaka']
        current_word = random.choice(wordlist)
        current_word_l = list(current_word)
        user_word = ['_'] * len(current_word_l)
        lives = 6
        won = False
        
        while won == False and lives > 0:
            os.system('clear')
            print('This is a hangman game: if you cant guess a word, a man will hang: \n')
            print(f'user_word = {user_word}')
            print(hangman_art[lives])
            current_guess = input('guess a letter (small letters): ')
    
            for x in range(0, len(current_word_l)):
                if current_word_l[x] == current_guess:
                    user_word[x] = current_guess

            if not "_" in user_word:
                won = True
                os.system('clear')
                print('This is a hangman game: if you cant guess a word, a man will hang: \n')
                print ('you won!!! the word is:')
                print(''.join(user_word))

            if current_guess not in current_word_l:
                lives -= 1
                os.system('clear')
                print('This is a hangman game: if you cant guess a word, a man will hang: \n')
                print('Not correct, minus one life !')
                print(hangman_art[lives])
                print(f'Current lives: {lives}')
                input('Press Enter...')
        one_more_run = input('One more time? :') or 'y'

        
        print()


#wywolanie funkcji odkomentowane tylko na potrzeby odpalenia samej procedury (jak jest odkomentowane to uruchamia sie juz podczas importu)
#hangman ()