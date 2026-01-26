
# zeby uzywac clear screen:
import os 
# zeby uzywac losowosci 
import random




def password_generator():
    letter_l = ['a', 'b', 'c', 'd', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'r', 's', 't', 'u', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'R', 'S', 'T', 'U', 'W', 'X', 'Y', 'Z']
    char_l = ['!','@', '#', '$', '%', '^', '&', '*', '(', ')', '_', '+', '-', '=']
    digit_l = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    one_more = 'y'

    while one_more == 'y':
        os.system('clear')
        print('Welcome to password generator.')

        letters = None
        chars = None
        digits = None

        while letters is None:
            try:
                letters = int(input('How manny letters? : '))
                break
            except ValueError:
                os.system('clear')
                print('Give me correct number')
        while chars is None:
            try:
                chars = int(input('How many chars? : '))
                break
            except ValueError:
                os.system('clear')
                print('Give me correct number')
        while digits is None:
            try:
                digits = int(input('How many digits? : '))
                break
            except ValueError:
                os.system('clear')
                print('Give me correct number')

        password = []
        password_str = ''

        for x in range(0, letters):
            password.append(random.choice(letter_l))

        for y in range(0, chars):
            password.append(random.choice(char_l))

        for z in range(0, digits):
            password.append(random.choice(digit_l))

        # Przemieszaj znaki, żeby były w losowej kolejności
        random.shuffle(password)

        # Zamień listę na string
        password_str = ''.join(password)

        print(f'Your password is: {password_str}')
        one_more = input('One more? (y)') or 'y'


#wywolanie funkcji odkomentowane tylko na potrzeby odpalenia samej procedury (jak jest odkomentowane to uruchamia sie juz podczas importu)
#password_generator()