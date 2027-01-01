from string import ascii_lowercase, ascii_uppercase, digits


line = input()
line_lowercase = []
line_uppercase = []
line_odd_numbers = []
line_even_numbers = []
for symb in line:
    if symb in ascii_lowercase:
        line_lowercase.append(symb)
    elif symb in ascii_uppercase:
        line_uppercase.append(symb)
    elif symb in digits:
        if int(symb) % 2 == 0:
            line_even_numbers.append(symb)
        else:
            line_odd_numbers.append(symb)
print(''.join(sorted(line_lowercase)) + ''.join(sorted(line_uppercase)) + ''.join(sorted(line_odd_numbers)) + ''.join(sorted(line_even_numbers)))