my_set={8,4,1,3,5,2,(1,2,0),}
print(type(my_set))
my_set.clear() #clear
print(my_set)
new_set={"ragavi","dharshini","sandhiya","madhu",}
print(new_set)
new_set.pop() #p0p
print(new_set)
new_set.add("yuvaraji") #add
print(new_set)
new_set.update([1,2,3,4]) #update
print(new_set)
new_set.discard(3) #discard
print(new_set)
my_set={"vishwa","mohan","manoj","surya","nithya","priya","ramya"}
print(my_set)
for item in my_set: #for loop
    print(item)
#set operations
a= {1,2,3}
b={ 3,4,5,6}
print(a|b) #union
print(a-b) #intersection
print(a&b) #difference
print(a^b) #symmetric difference