# you can download at
# https://goo.gl/WKdcqo


# 1. create a list of fruits
fruit_1 = ["Peaches", "Apricots", "Figs"]
# 2. sort the list
fruit_1.sort()
print("List of fruits created: ")
print(fruit_1)

# 3. find the number of items of the list
print("Number of items in list: " + str(len(fruit_1)))


# 4. create two list and combine them
fruits1 = ["Pears", "Grapes", "Mangoes"]
fruits2 = ["Peaches", "Apples"]
fruits = []
fruits = fruits1 + fruits2
fruits.sort()
print("Combined lists: " )
print(fruits)


# 5a. give me an union of two list
first_list = ['red','blue','green','yellow']
second_list = ['blue','green','purple']
listIntersec = [] 
baseIndex = 0
z=0
UnionList = first_list + second_list
rangeVal = len(UnionList)

for baseIndex in range(rangeVal):

    if baseIndex != rangeVal:
        for i in range(baseIndex+1, rangeVal):
            if UnionList[baseIndex] == UnionList[i]:
                UnionList[i] = ""
                i=baseIndex+1
UnionList.remove("")
UnionList.remove("")

    

print("Union of lists: ")
print(UnionList)

# 5b. give me a list of elements that appeared in first_list but not in second_list
count = 0
b=0
firstListCopy = first_list
listSizeFirst = len(first_list)
listSizeSecond = len(second_list)
while b < listSizeFirst:
    for i in range(listSizeSecond):
        if first_list[b] == second_list[i]:
            firstListCopy[b] = ""
            count = count + 1
    b = b + 1       
for i in range(count):
    firstListCopy.remove("")
print("List of items only appearing in the first list: ")
print(firstListCopy)

# 5c. give me a list of elements that appeared in both list


first_list = ['red','blue','green','yellow']
second_list = ['blue','green','purple']

indexList = []
listSizeFirst = len(first_list)
listSizeSecond = len(second_list)

for z in range(listSizeFirst):
    for i in range(listSizeSecond):
        if first_list[z] == second_list[i]:
            indexList.append(first_list[z])

print("List of items only appearing in both lists: ")
print(indexList)

