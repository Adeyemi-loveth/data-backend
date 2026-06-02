#DICTS, SETS, TUPLES. 5 FUNCTIONS THAT TRANSFORM DATA BETWEEN THESE STRUCTURES 
def list_to_set(input_list):
    return set(input_list)

def dict_to_list_of_tuples(input_dict):
    return list(input_dict.items())

def tuple_to_dict(input_tuple):
    return dict(input_tuple)

def list_of_dicts_to_tuple(input_list_of_dicts, key):
    return tuple(d[key] for d in input_list_of_dicts)

def set_to_dicts(input_set, default_value):
    return dict.fromkeys(input_set, default_value)

my_list = [1, 2, 2, 3, 4, 4, 4, 5]
unique_items = list_to_set(my_list)
print(f"List to Set: {unique_items}")

my_dict = {'apple': 3, 'banana': 5, 'cherry': 1}
list_of_pairs = dict_to_list_of_tuples(my_dict)
print(f"Dict to List of Tuples: {list_of_pairs}")

my_tuple_of_pairs = (('name', 'Alice'), ('age', 30), ('city', 'New York'))
dict_from_pairs = tuple_to_dict(my_tuple_of_pairs)
print(f"Tuple to Dict: {dict_from_pairs}")

data = [{'id': 'a1', 'val': 10}, {'id': 'b2', 'val': 20}, {'id': 'c3', 'val': 30}]
values_tuple = list_of_dicts_to_tuple(data, 'id')
print(f"List of Dicts to Tuple: {values_tuple}")

my_set = {'read', 'write', 'execute'}
permissions_dict = set_to_dicts(my_set, False)
print(f"Set to Dict: {permissions_dict}")