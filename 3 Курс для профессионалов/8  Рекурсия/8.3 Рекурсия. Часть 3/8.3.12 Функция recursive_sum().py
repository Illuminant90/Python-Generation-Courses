def recursive_sum(a, b, first_cast=True):
    if first_cast and b > a:
        a, b = b, a
    if b == 0:
        return a
    return recursive_sum(a+1, b-1, first_cast=False)


#Test1
print(recursive_sum(10, 22)) #32
#Test2
print(recursive_sum(99, 0)) #99
#Test3
print(recursive_sum(0, 0)) #0