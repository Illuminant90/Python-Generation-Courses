def without_cycle(num):
    if num > 0:
        print(num)
        without_cycle(num-5)
    print(num)
    

without_cycle(16)