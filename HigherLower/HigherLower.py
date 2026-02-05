import random
import os

def higher_lower():

    car = '''                .--------.
           ____/_____|___ \___
          O    _   - |   _   ,*
          '--(_)-------(_)--'''
    cars = [
    {"name": "Toyota Corolla", "hp": 140, "price": 95000, "country": "Japan"},
    {"name": "Honda Civic", "hp": 158, "price": 110000, "country": "Japan"},
    {"name": "Ford Focus", "hp": 125, "price": 85000, "country": "USA"},
    {"name": "Volkswagen Golf", "hp": 150, "price": 120000, "country": "Germany"},
    {"name": "BMW 3 Series", "hp": 184, "price": 180000, "country": "Germany"},
    {"name": "Mercedes C-Class", "hp": 204, "price": 200000, "country": "Germany"},
    {"name": "Audi A4", "hp": 190, "price": 175000, "country": "Germany"},
    {"name": "Tesla Model 3", "hp": 283, "price": 220000, "country": "USA"},
    {"name": "Mazda 3", "hp": 155, "price": 95000, "country": "Japan"},
    {"name": "Hyundai Elantra", "hp": 147, "price": 80000, "country": "South Korea"},
    {"name": "Kia Sportage", "hp": 177, "price": 125000, "country": "South Korea"},
    {"name": "Nissan Qashqai", "hp": 140, "price": 115000, "country": "Japan"},
    {"name": "Skoda Octavia", "hp": 150, "price": 105000, "country": "Czech Republic"},
    {"name": "Peugeot 308", "hp": 130, "price": 95000, "country": "France"},
    {"name": "Renault Megane", "hp": 140, "price": 90000, "country": "France"},
    {"name": "Fiat 500", "hp": 69, "price": 65000, "country": "Italy"},
    {"name": "Alfa Romeo Giulia", "hp": 200, "price": 160000, "country": "Italy"},
    {"name": "Volvo S60", "hp": 250, "price": 190000, "country": "Sweden"},
    {"name": "Subaru Impreza", "hp": 152, "price": 105000, "country": "Japan"},
    {"name": "Mini Cooper", "hp": 136, "price": 115000, "country": "UK"},
    {"name": "Porsche 911", "hp": 385, "price": 550000, "country": "Germany"},
    {"name": "Chevrolet Malibu", "hp": 160, "price": 120000, "country": "USA"},
    {"name": "Opel Astra", "hp": 145, "price": 95000, "country": "Germany"},
    {"name": "Seat Leon", "hp": 150, "price": 100000, "country": "Spain"},
    {"name": "Citroen C4", "hp": 130, "price": 88000, "country": "France"},
    {"name": "Lexus IS", "hp": 241, "price": 210000, "country": "Japan"},
    {"name": "Jaguar XE", "hp": 250, "price": 195000, "country": "UK"},
    {"name": "Land Rover Discovery", "hp": 300, "price": 280000, "country": "UK"},
    {"name": "Jeep Cherokee", "hp": 271, "price": 155000, "country": "USA"},
    {"name": "Dodge Charger", "hp": 292, "price": 145000, "country": "USA"},
    {"name": "Mitsubishi Lancer", "hp": 148, "price": 85000, "country": "Japan"},
    {"name": "Suzuki Swift", "hp": 111, "price": 65000, "country": "Japan"},
    {"name": "Dacia Duster", "hp": 115, "price": 70000, "country": "Romania"},
    {"name": "Toyota RAV4", "hp": 203, "price": 145000, "country": "Japan"},
    {"name": "Honda CR-V", "hp": 190, "price": 140000, "country": "Japan"},
    {"name": "Ford Mustang", "hp": 450, "price": 250000, "country": "USA"},
    {"name": "Volkswagen Passat", "hp": 150, "price": 135000, "country": "Germany"},
    {"name": "Audi Q5", "hp": 249, "price": 230000, "country": "Germany"},
    {"name": "BMW X3", "hp": 248, "price": 240000, "country": "Germany"},
    {"name": "Mercedes GLC", "hp": 258, "price": 250000, "country": "Germany"},
    {"name": "Hyundai Tucson", "hp": 187, "price": 125000, "country": "South Korea"},
    {"name": "Kia Ceed", "hp": 140, "price": 90000, "country": "South Korea"},
    {"name": "Mazda CX-5", "hp": 187, "price": 135000, "country": "Japan"},
    {"name": "Nissan Juke", "hp": 114, "price": 95000, "country": "Japan"},
    {"name": "Peugeot 3008", "hp": 130, "price": 120000, "country": "France"},
    {"name": "Renault Clio", "hp": 100, "price": 70000, "country": "France"},
    {"name": "Volvo XC60", "hp": 250, "price": 220000, "country": "Sweden"},
    {"name": "Tesla Model Y", "hp": 346, "price": 270000, "country": "USA"},
    {"name": "Porsche Cayenne", "hp": 340, "price": 380000, "country": "Germany"},
    {"name": "Range Rover Evoque", "hp": 246, "price": 195000, "country": "UK"}
    ]

    mode = '1'
    again = 'y'
    
    while again == 'y':
        os.system('clear')
        print('===== Welcome in higher lower game =====')
        print()
        print(car)
        print()
        print('''The game is about guessing what value is lower and what is higher,
you can chose to compare cars -[1]HP or -[2]PRICE ''')
        while True:
            mode = input('What do you want to compare? :')
            if mode == '1' or mode == '2':
                break
            else:
                input('Incorrect value, try again, Enter to continue...')

        def compare_hp():
            print('You are comparing: hp, which one has higher?')
            current_car = random.choice(cars)
            next_car = random.choice(cars)
            while next_car == current_car:
                next_car = random.choice(cars)
    
            print(f' -[1] {current_car['name']}')
            print(f' -[2] {next_car['name']}')
            
            while True:
                choice_ch = input('Your bet? : ')
                if choice_ch == '1':
                    choice = current_car
                    break
                elif choice_ch == '2':
                    choice = next_car
                    break
                else:
                    input('Incorrect value, try again, Enter to continue...')


            if current_car['hp'] > next_car['hp']:
                better_car = current_car
            elif current_car['hp'] < next_car['hp']:
                better_car = next_car
            if choice == better_car:
                print('You are right')
                print(current_car)
                print(next_car)
            elif choice != better_car:
                print('You are wrong ')
                print(current_car)
                print(next_car)

        def compare_price():
            print('You are comparing: price, which one has higher?' )
            current_car = random.choice(cars)
            next_car = random.choice(cars)
            while next_car == current_car:
                next_car = random.choice(cars)

            print(f' -[1] {current_car['name']}')
            print(f' -[2] {next_car['name']}')
            
            while True:
                choice_ch = input('Your bet? : ')
                if choice_ch == '1':
                    choice = current_car
                    break
                elif choice_ch == '2':
                    choice = next_car
                    break
                else:
                    input('Incorrect value, try again, Enter to continue...')

            if current_car['price'] > next_car['price']:
                better_car = current_car
            elif current_car['price'] < next_car['price']:
                better_car = next_car
            if choice == better_car:
                print('You are right')
                print(current_car)
                print(next_car)
            elif choice != better_car:
                print('You are wrong ')
                print(current_car)
                print(next_car)
        
        match mode:
            case '1':
                compare_hp()
            
            case '2':
                compare_price()

        again = input('Run the game one more time: [Y/n] :').lower() or 'y'
    

#higher_lower()