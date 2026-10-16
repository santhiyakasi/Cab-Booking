def square(*nums):
    for n in nums:
        yield n*n
        #return n*n
#square(2,3,4,5)
for value in square(2,3,4,5,6,8):
    print(value)
#normal function
def sq (num):
    return num*num
sq(1)
#*args
def add(*args):
    a=sum(args)
    print(a)

add(2,3,4,5,6,9)
# #gen
def even_num(n):
    for i in range(2,n+1,2):
        yield i
for num in even_num(30):
    print(num)

