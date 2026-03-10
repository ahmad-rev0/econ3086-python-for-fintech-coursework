#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'sum_of_list_of_list' function below.
#
# The function is expected to return a List of Integer.
# The function accepts List of List of Integer list_of_list as parameter.
#

def sum_of_list_of_list(list_of_list):
    innerSum = 0
    sumList = []
    for i in range(len(list_of_list)):
        for z in range(len(list_of_list[i])):
            innerSum = innerSum + list_of_list[i][z]
        sumList.append(innerSum)
        innerSum = 0
    return sumList

inpList = [[1,2],[3,4]]        

print(sum_of_list_of_list(inpList))
