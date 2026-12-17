def get_value(nested_dicts, key):
    if key in nested_dicts:
        return nested_dicts[key] # Базовый случай
    for dict_value in nested_dicts.values():
        if isinstance(dict_value, dict):
            value = get_value(dict_value, key)
            if value is not None:
                return value


#Test1
data = {'firstName': 'Тимур', 'lastName': 'Гуев', 'birthDate': {'day': 10, 'month': 'October', 'year': 1993}, 'address': {'streetAddress': 'Часовая 25, кв. 127', 'city': {'region': 'Московская область', 'type': 'город', 'cityName': 'Москва'}, 'postalCode': '125315'}}

print(get_value(data, 'cityName')) # Москва

#Test2
data = {'first_name': 'Alyson', 'last_name': 'Hannigan', 'birthday': {'day': 24, 'month': 'March', 'year': 1974}}

print(get_value(data, 'birthday')) # {'day': 24, 'month': 'March', 'year': 1974}