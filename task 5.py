
numbers = [1,2,3,4,5]
for num in numbers:
  if num%2==1:
      print(num)

numbers=[12,15,7,20,35,42]
for nums in numbers:
    if nums%2==0:
        print(nums)

a=[1,2,2,3,4,3,5]
b=set(a)
c=list(b)
print(c)

list1=[1,2,3,4]
list2=[3,4,5]
list=[]
for i in list1:
    if i not in list2:
        list.append(i)
print(list)

sen='python is easy'
word=sen.split()
print(word[::-1])

