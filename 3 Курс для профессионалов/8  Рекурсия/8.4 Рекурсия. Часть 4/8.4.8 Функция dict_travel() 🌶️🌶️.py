def dict_travel(nested_dicts):
    result = dict()
    def rec_dict_travel(nested_dicts, path=''):
        for dict_key, dict_value in nested_dicts.items():
            if path:
                path_cur = path + '.' + str(dict_key)
            else:
                path_cur = str(dict_key)
            if not isinstance(dict_value, dict):
                result[path_cur] = dict_value
            else:
                rec_dict_travel(dict_value, path_cur)
    rec_dict_travel(nested_dicts)
    for key, value in sorted(result.items()):
        print(f'{key}: {value}')
    print()



#Test1
data = {'a': 1, 'b': {'c': 30, 'a': 10, 'b': 20}}

dict_travel(data)  # a: 1 b.a: 10 b.b: 20 b.c: 30

#Test2
data = {'d': 1, 'b': {'c': 30, 'a': 10, 'b': 20}, 'a': 100}

dict_travel(data)  # a: 100 b.a: 10 b.b: 20 b.c: 30 d: 1

#Test3
data = {'b': {'c': 30, 'a': 10, 'b': {'d': 40, 'e': 50}}}

dict_travel(data)  # b.a: 10 b.b.d: 40 b.b.e: 50 b.c: 30