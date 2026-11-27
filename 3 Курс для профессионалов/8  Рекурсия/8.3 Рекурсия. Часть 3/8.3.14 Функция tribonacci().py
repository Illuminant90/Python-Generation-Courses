def tribonacci(n):
    cache = {1: 1, 2: 1, 3: 1}
    def rec_tribonacci(n):
        result = cache.get(n)
        if result is None:
            result = rec_tribonacci(n-1) + rec_tribonacci(n-2) + rec_tribonacci(n-3)
            cache[n] = result
        return result
    return rec_tribonacci(n)


#Test1
print(tribonacci(1)) #1
#Test2
print(tribonacci(7)) #17
#Test3
print(tribonacci(4)) #3