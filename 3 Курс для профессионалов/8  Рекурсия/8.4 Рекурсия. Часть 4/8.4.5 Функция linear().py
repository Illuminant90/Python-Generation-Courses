def linear(nested_lists):
    result = list()
    for el in nested_lists:
        if isinstance(el, list):
            result.extend(linear(el))
        else:
            result.append(el)
    return result


#Test1
my_list = [3, [4], [5, [6, [7, 8]]]]

print(linear(my_list)) #[3, 4, 5, 6, 7, 8]

#Test2
my_list = [10, 20, 30, 40, 50]

print(linear(my_list)) #[10, 20, 30, 40, 50]
# TEST_5:
my_list = [3123, 424, 5343, 11, 1, 23, 43, 65, 754, 3, 1, [2]]

print(linear(my_list)) #[3123, 424, 5343, 11, 1, 23, 43, 65, 754, 3, 1, 2]