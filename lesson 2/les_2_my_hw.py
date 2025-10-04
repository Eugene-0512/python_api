num_str = 125
print(type(num_str))
num_str = str(num_str)
print(type(num_str))

message = "Hi, my name is Python!"
massage2 = message.replace("y", "0" ).replace("i", "1")
print(massage2)

split_test = "This is a split test"
split_test = split_test.split()
print(split_test)

string_join = " ".join(split_test)
print(string_join)
print(len(string_join))

list_append = [1, 2, 3]
print(list_append)

list_append.append(4)
print(list_append)

list_append.append(5)
print(list_append)

list_extend = [4, 5, 6]
print(list_extend)
list_extend_2 = [7, 8, 9]
print(list_extend_2)

list_extend.extend(list_extend_2)
print(list_extend)

print(list_extend.index(6))

print(len(list_extend))


dict_test = {'car': 'Toyota', 'price': 4900, 'where': 'EU'}
print(dict_test['car'], dict_test['where'])
print(dict_test.keys, dict_test.values())
print(dict_test.items())




string = "some text"
string_2 = "some text 2"
string_comparison = string == string_2
print(string_comparison)

num_1 = 1
num_2 = 1.0
num_compare = num_1 == num_2
print(num_compare)

is_autumn = True
is_summer = False
is_autumn_compare = (is_autumn == is_summer)
print(is_autumn_compare)


lst = ["q", "w", "e", "r"]
lst_compare = lst == list_append
print(lst_compare)

list_extend_compare = list_extend == list_append
print(list_extend_compare)


dictionary = {"one": "1", "two": "2", "three": "3", "three": "4"}
print(dictionary)
print(dictionary["three"])
print(type(dictionary))

tuples = (12, 14, 16)
print(type(tuples))

SomeVar = None
print(type(SomeVar))


total_compare = num_compare != lst_compare or string_comparison and list_extend_compare
print(total_compare)