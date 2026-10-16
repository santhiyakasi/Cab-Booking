from collections import Counter
data =["apple","banana","pear","apple","orange","apple",1,1,2,3,4,5,6,'0','r','a','n','g','e']
count = Counter(data)

print(count)
print(count.most_common(2))
print(count.total())
print(count.update("4"))
print(count.items())
count.subtract("orange")
print(count)


from collections import OrderedDict
od = OrderedDict()
od['a']=4
od['b']=5
od['c']=6
print(od)

od.move_to_end('a')
# od.popitem()
# od.update()
print(od)
from collections import OrderedDict
l1 = OrderedDict([('a',1),('b',2)])
l2 = OrderedDict([('b',2),('a',1)])
print(l1==l2)

from collections import ChainMap
dict1 ={'a':1,'b':2,'c':3}
dict2 ={'b':3,'c':3}
cm = ChainMap(dict1,dict2)
print(cm['a'])
print(cm['b'])
print(cm['c'])

from collections import namedtuple
# define a named tuple list
Point = namedtuple('Point',['x','y','z','d','f','j'])

# create an object
p= Point(10,20,30,40,58,60)
print(p.d)        #access by name
print(p[1:5])       #access by index

#_make
from collections import namedtuple
students = namedtuple("students",["name","age","course"])
data =["jerry",21,"java"]
s  = students._make(data)
print(s)
# _asdict
s1= students("indhu",23,"python")
print(s1._asdict())
# _replace
s2 =s1._replace(age=20)
print(s2)
# _fields
print(s2._fields)
# default
print(s2._field_defaults)

from collections import deque
dq = deque([1,2,3])
dq.append(4)
print(dq)
dq.appendleft(0)
print(dq)
dq.pop()
print(dq)
dq.popleft()
print(dq)
dq.extend([12,13,45])
print(dq)
dq.extendleft([12,13,45])
print(dq)
dq.remove(13)
print(dq)
dq.rotate(-1)
print(dq)

from collections import defaultdict
dd= defaultdict(int)    #default is 0
dd['a'] +=1
print(dd)   #defaultdict(<class 'int'>,{'a':1})

#with list default
dd_list = defaultdict(list)
dd_list['fruits'].append('apple')
dd_list['fruits'].append('banana')
dd_list['chocolate'].append('kitkat')
print(dd_list)