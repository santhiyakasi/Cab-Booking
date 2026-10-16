my_list = [20.30,40,50,1,30,"Ragavi","Dharshini",12.5,[3,4,5],(1,0,8),{5,6,9,8}]
print(my_list)
print(type(my_list))

#accessing List Elements
fruits = [ "Jackfruit","apple","orange","muskmelon"]
print(fruits[0:4])
print(fruits[-4])
print(my_list[-8:-1])
print(my_list[:9])

#change item or modify

list1 =['sandhiya','ragavi','dharshini','rishi']
list1[0]= "udhaya"
print(list1)

#add items
list1.append("sandhiya")
print(list1)

#insert at index
fruits =["apple","banana","graph","muskmelon"]
fruits.insert(0,'jackfruit')
print(fruits)

#remove
fruits.remove("graph")
print(fruits)

#pop(remove last item)
fruits.pop(2)
print(fruits)


#list functions
nums= [5,2,3,4,1,5,4]
a = ["uma","indhu","mithra","ragavi","madhu","dharsh","rishi","thiru"]
print(nums)
print(len(nums))
print(max(nums))
print(min(nums))
print(max(a))
print(min(a))
print(sum(nums))
a.sort()
print(a)
nums.sort()
print(nums)
nums.reverse()
print(nums)
a.reverse()
print(a)

