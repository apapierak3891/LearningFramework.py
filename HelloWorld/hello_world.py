

# zeby uzywac clear screen:
import os 

def hello_world():
    os.system('clear')
    print('Program drukuje na ekran tekst "hello world".')
    print('')
    print('hello world')
    input('\nPress Enter to continue...')

#wywolanie funkcji odkomentowane tylko na potrzeby odpalenia samej procedury (jak jest odkomentowane to uruchamia sie juz podczas importu)

#hello_world()