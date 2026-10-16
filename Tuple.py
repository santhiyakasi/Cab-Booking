t =(1,2,3)
print(type(t))
t1=(101,"sandhiya",99.9,True,[1,2],{"key:value"})
print(t1)
t2 =(1,2,2,3,4,"a","d","r","s")
print(t2)
print(t2.count(1))
print(t2.count("a"))

t=("a","b","c")
print(t[0])
print(t[:1])
print(t[2:3])
print(t[-2:])
print(t[:-2])
A=("apple","banana","cherry",10,20)
for fruit in A:
    print(fruit)

x=[1,2,3,'string']
for x in x:
    print(x)
t=(1,2,3,4,5,6)
s=("apple","banana","cherry")


#if
t = (1,2,3)
tem = list(t)
tem[0] = 100
t= tuple(tem)
print(t)