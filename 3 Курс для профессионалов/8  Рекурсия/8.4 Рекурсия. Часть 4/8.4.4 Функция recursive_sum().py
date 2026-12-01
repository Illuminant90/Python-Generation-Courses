def recursive_sum(nested_lists):
    if nested_lists == []:
        return 0
    total = 0
    for el in nested_lists:
        if isinstance(el, int):
            total += el
        else:
            total += recursive_sum(el)
    return total
        


#Test1
my_list = [1, [4, 4], 2, [1, [2, 10]]]

print(recursive_sum(my_list)) # 24
#Test2
my_list = []

print(recursive_sum(my_list)) #0