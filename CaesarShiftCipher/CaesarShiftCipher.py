import os 

def caesar_shift_cipher():
    def caesar_cipher(text, shift, action):
        """
        Encrypts or decrypts text using Caesar cipher.
        Args:
            text: The text to process
            shift: Number of positions to shift
            action: '1' for encrypt, '2' for decrypt
        Returns:
            Processed text
        """
        # If decrypting, reverse the shift
        if action == '2':
            shift = -shift
        
        result = []
        
        for char in text:
            if char.isalpha():
                # Determine if uppercase or lowercase
                ascii_offset = ord('A') if char.isupper() else ord('a')
                # Shift the character
                shifted = (ord(char) - ascii_offset + shift) % 26
                result.append(chr(shifted + ascii_offset))
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)
        
        return ''.join(result)
    
    again = 'y'
    while again.lower() == 'y':
        os.system('clear')
        print('''Caesar cipher file encryption/decryption program. Select action (encrypt/decrypt), shift and file.
Results saved as: _decrypted.txt or _encrypted.txt in /CaesarShiftCipher/data dir''')    
        
        action_v = ''   
        while True:
            print('(1) -Encrypt  (2) -Decrypt')
            action_v = input('What to do? ')        
            match action_v:
                case '1':
                    output_path = './CaesarShiftCipher/data/_encrypted.txt'
                    print('Action set to "Encrypt"')
                    break
                case '2':
                    output_path = './CaesarShiftCipher/data/_decrypted.txt'
                    print('Action set to "Decrypt"')
                    break
                case _:
                    print('\nInvalid option!')
                    input('Press Enter to continue...')
        
        shift_v = 0 
        while True:
            try:
                shift_v = int(input('What shift value? :'))
                print(f'Shift set to {shift_v}')
                break
            except ValueError:
                print('\nPlease enter a number!')
                input('Press Enter to continue...')
        
        files = os.listdir('./CaesarShiftCipher/data')
        print('Here is your ./CaesarShiftCipher/data directory content:')
        for file in files:
            print(file)
        
        while True:
            file_v = input('Choose which file to operate on: ')
            file_path = os.path.join('./CaesarShiftCipher/data', file_v)
            if os.path.exists(file_path):
                if os.path.isfile(file_path):
                    print(f"Selected file: {file_v}")
                    break
                else:
                    os.system('clear')
                    print(f"'{file_v}' is a directory, not a file!")
                    for file in files:
                        print(file)
                    print()
                    print("Please choose from the list above.")
            else:
                os.system('clear')
                print(f"File '{file_v}' doesn't exist in ./CaesarShiftCipher/data directory!")
                for file in files:
                    print(file)
                print()
                print("Please choose from the list above.")
        
        # 1. Open input file for reading
        with open(file_path, 'r', encoding='utf-8') as input_file:
            text = input_file.read()
        
        # 2. Process text (encrypt/decrypt)
        processed_text = caesar_cipher(text, shift_v, action_v)
        
        # 3. Open output file for writing
        with open(output_path, 'w', encoding='utf-8') as output_file:
            output_file.write(processed_text)
        
        print(f"✓ Success! File saved as: {output_path}")
        print(f'processed_text = {processed_text}')
        
        # Ask if user wants to run again
        print()
        again = input('Run one more time? (y/n): ') or 'y'
    
    print('Thank you for using Caesar cipher program!')


#caesar_shift_cipher()