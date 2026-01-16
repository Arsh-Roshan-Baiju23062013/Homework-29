class RomanConverter:
    def __init__(self):
        self.roman_map = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]

    def to_roman(self, num):
        roman_numeral = ""
        
        for value, symbol in self.roman_map:
            while num >= value:
                roman_numeral += symbol
                num -= value
                
        return roman_numeral

try:
    user_val = int(input("Enter an integer to turn into Roman Code: "))

    my_machine = RomanConverter()

    result = my_machine.to_roman(user_val)
    print(f"The Roman value for {user_val} is: {result}")

except ValueError:
    print("Oops! Please enter a real number, not letters.")