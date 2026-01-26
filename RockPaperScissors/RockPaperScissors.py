
# zeby uzywac clear screen:
import os 
# zeby uzywac losowosci 
import random

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""



def rock_paper_scissors():
    jeszcze_raz ='y'
    your_choice = '1'
    comp_choice = '1'
    lista_figur = [rock, paper, scissors]
    while jeszcze_raz == 'y':    
        os.system('clear')
        print('Rock Paper Scissors geme')
        while True:
            your_choice = input('choose your move: (1)Rock, (2)Paper, (3)Scissors :')
            #ustawienie offsetow dla wyboru z listy
            if your_choice == '1':
                your_choice = 0
                break
            elif your_choice == '2':
                your_choice = 1
                break
            elif your_choice == '3':
                your_choice = 2
                break
        your_choice = lista_figur[your_choice]
        comp_choice = random.choice(lista_figur)

        print(f'Twoj ruch:{your_choice}')
        print(f'Komputer ruch:{comp_choice}')

        if your_choice == comp_choice:
            print('---------REMIS---------')
        elif your_choice == rock and comp_choice == paper:
            print('---------PRZEGRALES----')
        elif your_choice == rock and comp_choice == scissors:
            print('---------WYGRALES------')      
        elif your_choice == paper and comp_choice == scissors:
            print('---------PRZEGRALES----')
        elif your_choice == paper and comp_choice == rock:
            print('---------WYGRALES------')     
        elif your_choice == scissors and comp_choice == rock:
            print('---------PRZEGRALES----')
        elif your_choice == scissors and comp_choice == paper:
            print('---------WYGRALES------')      
        
        jeszcze_raz = input('One more game? (y)') or 'y'


#wywolanie funkcji odkomentowane tylko na potrzeby odpalenia samej procedury (jak jest odkomentowane to uruchamia sie juz podczas importu)
#rock_paper_scissors()