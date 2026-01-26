
# Program pyta o decyzje co zrobic i pokazuje  zaprogramowany scenariusz gry

# zeby uzywac clear screen:
import os 


treasure_chest= '''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."/` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____/__
*******************************************************************************
'''

skull = '''     
           ______
        .-"      "-.
       /            \ 
      |              |
      |,  .-.  .-.  ,|
      | )(__/  \__)( |
      |/     /\     \|
      (_     ^^     _)
       \__|IIIIII|__/
        | \IIIIII/ |
        \          /
         `--------`
  '''


def treasure_hunt():
    os.system('clear')
    print(f'Program pyta o decyzje co zrobic i pokazuje zaprogramowany scenariusz gry')
    jeszcze_raz='y'
    decyzja1 = '1'
    decyzja2 = '1'
    decyzja3 = '1'
    while jeszcze_raz == 'y':
        os.system('clear')
        print(treasure_chest)
                
        while True:
            print('Uslyszales ostatnio w knajpie o ukrytym skarbie, postanowiles ruszyc na poszukiwania, ')
            decyzja1 = input ('W lewo (1), czy w prawo (2)? :') or '1'
            if decyzja1 == '1':
                print('Ruszyles z kopyta w podróz')
                print('Idziesz juz drugi dzien.. Dostrzegasz bezpanskiego konia..')
               
                while True:
                    decyzja2 = input('Ujezdzasz go (1), czy nie (2)? ') or '1'
                    if decyzja2 == '1':
                        print('Dosiadles rumaka i zapodajesz dalej')
                        print('Dotarles do celu, sa 2 skaby ale za ciezkie..')
                        
                        while True:
                            decyzja3 = input('wybierz jedna ze skrzyn: lewa (1) lub prawa (2)? ') or '1'
                            if decyzja3 == '1':
                                print('Zabierasz skarb ze zlotem i wracasz do wioski')
                                break
                            elif decyzja3 == '2':
                                print(skull)
                                print('podnosisz skrzynie i uruchamiasz pulapke')
                                break
                            else:
                                print('Wybierz 1 lub 2')

                        break
                    elif decyzja2 == '2':
                        print(skull)
                        print('Zajechales piety i Twoja podroz dobiegla konca..')
                        break
                    else:
                        print('Wybierz 1 lub 2')

                break
            elif decyzja1 == '2':
                print(skull)
                print('Ruszyles z kopyta ale wpadles w dziure i Twoja podroz dobiegla konca...')
                break
            else:
                print('Wybierz 1 lub 2')

        jeszcze_raz = input('\n One more time? (y)') or 'y'

#wywolanie funkcji odkomentowane tylko na potrzeby odpalenia samej procedury (jak jest odkomentowane to uruchamia sie juz podczas importu)
#treasure_hunt()