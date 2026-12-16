#Set
#1. Sets are used to store multiple items in a single variable.
#2. A set is a collection which is unordered, unchangeable*, and unindexed.
#3. Sets are written with curly brackets.
#4. Set items are unchangeable, but you can remove items and add new items.

s = {"apple", "banana", "cherry"}
print(s)                                         #ans:= {'apple', 'banana', 'cherry'}

#Unordered
#1. Unordered means that the items in a set do not have a defined order.
#2. Set items can appear in a different order every time you use them, and cannot be referred to by index or key.

#Unchangeable
#1. Set items are unchangeable, meaning that we cannot change the items after the set has been created.

#Duplicates Not Allowed
#1. Sets cannot have two items with the same value.
#Duplicate values will be ignored:
s1 = {"apple", "banana", "cherry", "apple"}
print(s1)                                              #ans:= {'apple', 'banana', 'cherry'}
                             
                                                      
#True and 1 is considered the same value:
s2 = {"apple", "banana", "cherry", True, 1, 2}
print(s2)                                              #ans:= {'apple','banana','cherry',True,2}

#Get the Length of a Set
#To determine how many items a set has, use the len() function.
#Get the number of items in a set:
s3 = {"apple", "banana", "cherry"}
print(len(s3))                                         #ans:= 3

#A set can contain different data types:
#A set with strings, integers and boolean values:
s4 = {"abc", 34, True, 40, "male"}
print(s4)                                              #ans:= {True,'abc',34,40,'male'}

#type()
#From Python's perspective, sets are defined as objects with the data type 'set':
myset = {"apple", "banana", "cherry"}
print(type(myset))                                    #ans:= <class 'set'>

#The set() Constructor
# It is also possible to use the set() constructor to make a set.
s5 = set(("mango","pineapple","banana"))
print(s5)                                              #ans:= {"mango","pineapple","banana"}

##Python - Access Set Items

#Access Items
#you cannot access items in a set by referring to an index or a key.
#But you can loop through the set items using a for loop, or ask if a specified value is present in a set, by using the in keyword.

#Loop through the set, and print the values:
s6 = {"apple", "banana", "cherry"}                       #ans:= apple
for x in s6:                                             #     =cherry
  print(x)                                               #     =banana
  
#Check if "banana" is present in the set:
s6 = {"apple", "kiwi", "mango"}  
print("kiwi" in s6)                                      #ans:= True

#Check if "banana" is present not in the set:
s6 = {"apple", "kiwi", "mango"}  
print("kiwi" not in s6)                                      #ans:= false

#Add Items
#Once a set is created, you cannot change its items, but you can add new items.

#To add one item to a set use the add() method.
#Add an item to a set, using the add() method:
s7 = {"mango", "kiwi", "cherry"}
s7.add("orange")
print(s7)                                                 #ans:= {"mango","kiwi","cherry","orange"}

#Add Sets
#To add items from another set into the current set, use the update() method.
#Add elements from set2 into set1:
set1 = {"apple", "banana", "cherry"}
set2 = {"pineapple", "mango", "papaya"}
set1.update(set2)
print(set1)                                               #ans:= {'pineapple', 'papaya', 'apple', 'mango', 'cherry', 'banana'}

#Add Any Iterable
#The object in the update() method does not have to be a set, it can be any iterable object (tuples, lists, dictionaries etc.).
#Add elements of a list to a set:

set3 = {"apple", "banana", "cherry"}
list1 = ["kiwi", "orange"]
set3.update(list1)
print(set3)                                              #ans:= {"apple","banana","cherry","orange","kiwi"}

##Remove Set Items
#To remove an item in a set, use the remove() or discard() method.
# remove "kiwi" from the set 
t1= {"apple","mango","kiwi","banana"}
t1.remove("kiwi")
print(t1)                                               #ans:= {'banana', 'mango', 'apple'}

thisset = {"apple", "banana", "cherry"}
thisset.discard("banana")
print(thisset)                                          #ans:= {'apple', 'cherry'}

#You can also use the pop() method to remove an item, but this method will remove a random item,
# so you cannot be sure what item that gets removed.
#The return value of the pop() method is the removed item.
t2 = {"banana","cherry","kiwi","mango"}
s8=t2.pop()
print(s8)                                                #ans:= cherry
print(t2)                                                #ans:= {"mango","banana","kiwi"}

#Sets are unordered, so when using the pop() method, you do not know which item that gets removed.
#The clear() method empties the set:
thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)                                            #ans:= set()

#The del keyword will delete the set completely:
s9 = {"apple", "banana", "cherry"}
del s9
#print(s9)

##Loop Sets
#You can loop through the set items by using a for loop:
#Loop through the set, and print the values:
set5 = {"apple", "orange", "cherry"}                    #ans:= apple
for x in set5:                                          #      cherry
  print(x)                                              #      orange
  
##Join Sets
#There are several ways to join two or more sets in Python.
#The union() and update() methods joins all items from both sets.
#The intersection() method keeps ONLY the duplicates.
#The difference() method keeps the items from the first set that are not in the other set(s).
#The symmetric_difference() method keeps all items EXCEPT the duplicates.

#1. Union
#The union() method returns a new set with all items from both sets.
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1.union(set2)
print(set3)                                          #ans:= {"a",1,2,"b","c",3}

#You can use the | operator instead of the union() method, and you will get the same result.
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1 | set2
print(set3)                                          #ans:= {"a",1,2,"b","c",3}

#Join Multiple Sets
#All the joining methods and operators can be used to join multiple sets.
#When using a method, just add more sets in the parentheses, separated by commas:
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}
myset = set1.union(set2, set3, set4)
print(myset)                                             #ans:= {1, 2, 3, 'a', 'bananas', 'John', 'b', 'c', 'Elena', 'apple', 'cherry'}

#When using the | operator, separate the sets with more | operators:
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}
myset = set1 | set2 | set3 | set4
print(myset)                                              #ans:= {1, 2, 3, 'a', 'bananas', 'John', 'b', 'c', 'Elena', 'apple', 'cherry'}

#Join a Set and a Tuple
#The union() method allows you to join a set with other data types, like lists or tuples.
#The result will be a set.
x = {"a", "b", "c"}
y = (1, 2, 3)
z = x.union(y)
print(z)                                                #ans:= {"a","b","c",1,2,3}

#Update
#The update() method inserts all items from one set into another.
#The update() changes the original set, and does not return a new set.

#The update() method inserts the items in set2 into set1:
set1 = {"a", "b" , "c"}
set2 = {1, 2, 3}
set1.update(set2)
print(set1)                                           #ans:= {1, 2, 3, 'c', 'a', 'b'}

#intersection
#Keep ONLY the duplicates
#The intersection() method will return a new set, that only contains the items that are present in both sets.

#Join set1 and set2, but keep only the duplicates:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.intersection(set2)
print(set3)                                              #ans:= {'apple'}

#You can use the & operator instead of the intersection() method, and you will get the same result.
#Use & to join two sets:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1 & set2
print(set3)                                              #ans:= {'apple'}

#The intersection_update() method will also keep ONLY the duplicates, but it will change the original set instead of returning a new set.
#Keep the items that exist in both set1, and set2:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.intersection_update(set2)
print(set1)                                              #ans:= {'apple'}

#The values True and 1 are considered the same value. The same goes for False and 0.

#Join sets that contains the values True, False, 1, and 0, and see what is considered as duplicates:
set1 = {"apple", 1,  "banana", 0, "cherry"}
set2 = {False, "google", 1, "apple", 2, True}
set3 = set1.intersection(set2)
print(set3)                                                    #ans:= {False, 1, 'apple'}

#Difference
#The difference() method will return a new set that will contain only the items from the first set that are not present in the other set.

#Keep all items from set1 that are not in set2:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.difference(set2)
print(set3)                                                   #ans:= {'cherry', 'banana'}

#You can use the - operator instead of the difference() method, and you will get the same result.
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1 - set2
print(set3)                                                   #ans:= {'cherry', 'banana'}

#The difference_update() method will keep the items from the first set that are not in the other set,
#  but it will change the original set instead of returning a new set.
set1 = {"apple", "banana" , "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.difference_update(set2)
print(set1)                                                     #ans:= {'cherry', 'banana'}

#Symmetric Differences
#The symmetric_difference() method will keep only the elements that are NOT present in both sets.

# Keep the items that are not present in both sets:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.symmetric_difference(set2) 
print(set3)                                                     #ans:= {"banana", "cherry","google", "microsoft"}      

#You can use the ^ operator instead of the symmetric_difference() method, and you will get the same result.
#Use ^ to join two sets:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1 ^ set2
print(set3)                                                      #ans:= {"banana", "cherry","google", "microsoft"}    
                  
#The symmetric_difference_update() method will also keep all but the duplicates, but it will change the original 
#    set instead of returning a new set.
#Use the symmetric_difference_update() method to keep the items that are not present in both sets:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.symmetric_difference_update(set2)
print(set1)                                                       #ans:= {'microsoft', 'google', 'banana', 'cherry'}

## frozenset
#1. frozenset is an immutable version of a set.
#2.Like sets, it contains unique, unordered, unchangeable elements.
#3.Unlike sets, elements cannot be added or removed from a frozenset.

#Use the frozenset() constructor to create a frozenset from any iterable.
#Create a frozenset and check its type:
x = frozenset({"apple", "banana", "cherry"})
print(x)                                                        #ans:= frozenset({'apple', 'banana', 'cherry})
print(type(x))                                                  #    =<class 'frozenset'>
print(type(x))


















