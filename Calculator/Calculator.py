
import os



def calculator():
    def add(n1, n2):
        return n1 + n2
    def substract(n1, n2):
        return n1 - n2
    def multiply(n1, n2):
        return n1 * n2
    def divide(n1, n2):
        return n1 / n2        
    def get_float(prompt="Enter number: "):
        """
        Gets an integer from the user with validation.
        Repeats until successful, clearing invalid entries.
        """
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                input('Incorrect value ... Enter to continue')
                print("\033[F\033[K", end='')
                print("\033[F\033[K", end='')
    def get_operation():
        while True:
            operation = ''
            operation = input('What operation?: (+) (-) (*) (/) :')
            if operation == '+' or operation == '-' or operation == '*' or operation == '/':
                return operation
            else:
                input('Incorrect value ... Enter to continue')
                print("\033[F\033[K", end='')
                print("\033[F\033[K", end='')
    

    ascii_calculator = '''
     __________
    | ________ |
    ||12345678||
    |""""""""""|
    |[M|#|C][-]|
    |[7|8|9][+]|
    |[4|5|6][x]|
    |[1|2|3][%]|
    |[.|O|:][=]|
    "----------"'''

    again = 'y'
    while again == 'y':
        os.system('clear')
        print(ascii_calculator)

        first_number =  get_float('First number                     :')
        operation = get_operation()
        second_number = get_float('Second number                    :')
        result = 0.0

        match operation:
            case '+':
                result = add(first_number, second_number)
                
            case '-':
                result = substract(first_number, second_number)
            case '*':
                result = multiply(first_number, second_number)
            case '/':
                result = divide(first_number, second_number)
        
        print(f'{first_number} {operation} {second_number} = {result}')
        again = input('Run again? [Y/n] :') or 'y'
    



#calculator()