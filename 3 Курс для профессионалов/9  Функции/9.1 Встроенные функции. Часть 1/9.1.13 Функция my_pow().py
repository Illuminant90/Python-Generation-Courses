def my_pow(number):
    result = 0
    for index, num in enumerate(str(number), 1):
        result += pow(int(num), index)
    return result


#Test1
print(my_pow(139)) # 739
#Test2
print(my_pow(123)) # 32
#Test3
print(my_pow(0)) # 0