x=input("enter your string")
lower =0
upper =0
for i in x:
    if i.islower():
        lower+=1
    else:
        upper+=1
print(f"lower:{lower}")
print(f"upper:{upper}")


list1=[10,20,30,40,50]
list2=[30,40,60,70]
list=[]
for x in list1:
   if x in list2:
       list.append(x)
print(list)

sen =input("enter your text")
word = sen.split()
for i in word:
    print(i)
    print(f"count words:{len(word)}")

num=[45,12,89,3,67]
small_num =num[0]
for i in num:
    if i < small_num:
        small_num = i
print(f"small_num:{small_num}")

number=[1,2,4,6,7,9,10]
for i in range(1,11):
    if i not in number:
        print(i)