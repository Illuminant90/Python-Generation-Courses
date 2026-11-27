def is_palindrome(string):
    if len(string) <= 1:
        return True
    elif string[0] == string[-1]:
        return is_palindrome(string[1:(len(string) - 1)])
    else:
        return False


#Test1
print(is_palindrome('stepik')) #False
#Test2
print(is_palindrome('level')) #True
#Test3
print(is_palindrome('122333221')) #True
#Test10
print(is_palindrome('abcca')) #False