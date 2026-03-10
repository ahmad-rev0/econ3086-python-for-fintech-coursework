#1a

def subDivReact(x, y):
    try:
        return (x-1)/(y-1)
    except ZeroDivisionError:
        return 0
    
#1b

def subDivPrevent(x, y):
    if y != 1:
        return (x-1)/(y-1)
    else:
        return 0
    
#2a
aList = ["First item", "Second item", "Third item"]
aList2 = []
def listPlusReact(listIn, i):
    try:
        try:
            return listIn[i+1]
        except IndexError:
            return listIn[i]
    except IndexError:
        return 0
    
#2b

def listPlusPrevent(listIn, i):
    if i+1<len(listIn):
        return listIn[i+1]
    elif i<len(listIn):
        return listIn[i]
    else:
        return 0


def TestNormal():
    print("Normal working of 1a returns: {}".format(subDivReact(11, 6)))
    print("Normal working of 1b returns: {}".format(subDivPrevent(11, 6)))
    print("")


def TestExceptions():  
    print("Exception handling of 1a returns: {}".format(subDivReact(8,1)))
    print("Exception handling of 1a returns: {}".format(subDivPrevent(8,1)))
    print("")
    
    i=1
    print("Normal testing (i+1 existing) for 2a returns: {}".format(listPlusReact(aList, i)))
    print("Normal testing (i+1 existing) for 2b returns: {}".format(listPlusPrevent(aList, i)))
    print("")
    
    i=2
    print("Exception testing (i existing but not i+1) for 2a returns: {}".format(listPlusReact(aList, i)))
    print("Exception testing (i existing but not i+1) for 2b returns: {}".format(listPlusPrevent(aList, i)))
    print("")
    
    i=3
    print("Exception testing (both i & i+1 not existing) for 2a returns: {}".format(listPlusReact(aList, i)))
    print("Exception testing (both i & i+1 not existing) for 2b returns: {}".format(listPlusPrevent(aList, i)))
    print("")
    
    i=0
    print("Exception testing (empty list) for 2a returns: {}".format(listPlusReact(aList2, i)))
    print("Exception testing (empty list) for 2b returns: {}".format(listPlusPrevent(aList2, i)))


TestNormal()
TestExceptions()