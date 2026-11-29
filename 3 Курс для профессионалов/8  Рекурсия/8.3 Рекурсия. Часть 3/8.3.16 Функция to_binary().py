def to_binary(number):
    if number == 0 or number == 1:
        return str(number)
    if number > 1:
        return to_binary(number // 2) + str(number % 2)


#Test1
print(to_binary(15)) #1111
#Test2
print(to_binary(0)) #0
#Test3
print(to_binary(1)) #1
#Test4
print(to_binary(16))