# 1. Create a list of fruits
fruit_1 = ["Peaches", "Apricots", "Figs"]

# 2. Sort the list
fruit_1.sort()
print("List of fruits created: ")
print(fruit_1)

# 3. Find the number of items in the list
print("Number of items in list: " + str(len(fruit_1)))

# 4. Create two lists and combine them
fruits1 = ["Pears", "Grapes", "Mangoes"]
fruits2 = ["Peaches", "Apples"]
fruits = fruits1 + fruits2
fruits.sort()
print("Combined lists: ")
print(fruits)

# 5a. Give me a union of two lists
first_list = ['red', 'blue', 'green', 'yellow']
second_list = ['blue', 'green', 'purple']
union_list = list(set(first_list + second_list))
print("Union of lists: ")
print(union_list)

# 5b. Give me a list of elements that appeared in first_list but not in second_list
difference_list = [item for item in first_list if item not in second_list]
print("List of items only appearing in the first list: ")
print(difference_list)

# 5c. Give me a list of elements that appeared in both lists
intersection_list = [item for item in first_list if item in second_list]
print("List of items only appearing in both lists: ")
print(intersection_list)
