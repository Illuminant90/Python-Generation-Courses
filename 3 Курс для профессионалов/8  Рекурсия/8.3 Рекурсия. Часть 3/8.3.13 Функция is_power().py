def is_power(number):
    if number < 4:
        if number == 2.0 or number == 1.0:
            return True
        else:
            return False
    return is_power(number/2)


#Test1
print(is_power(512)) # True
#Test2
print(is_power(15)) # False
#Test3
print(is_power(1)) # True