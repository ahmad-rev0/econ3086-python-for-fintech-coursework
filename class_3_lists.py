#1 
fruit_1 = ["Peaches", "Apricots", "Figs"]
#2
fruit_1.sort()
print(fruit_1)

#3
fruits1 = ["Pears", "Grapes", "Mangoes"]
fruits2 = ["Peaches", "Apples", "Apricots"]
fruits = []
fruits = fruits1 + fruits2
fruits.sort()
print(fruits)

#4

#union/intersection
first_list = ["million", "billion", "trillion"]
second_list = ["million", "quadrillion"]
listIntersec = [] 
i=1
     
#intersection
i=0
if len(first_list) < len(second_list):
    shorterListSize = len(first_list)
else:
    shorterListSize = len(second_list)
i=0
while i < shorterListSize:
    if second_list[i] != first_list[i]:
        listIntersec.append(first_list[i])
    i=i+1

#Union
baseIndex = 0
i=0
UnionList = first_list + second_list
rangeVal = len(UnionList)

for baseIndex in range(rangeVal):

    if baseIndex != rangeVal:
        for i in range(baseIndex+1, rangeVal):
            if UnionList[baseIndex] == UnionList[i]:
                UnionList[i] = ""
                i=baseIndex+1
UnionList.remove("")

        
    
print("Union: ")
print(UnionList)
print("Intersection: ")
print(listIntersec)