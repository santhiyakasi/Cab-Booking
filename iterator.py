 #Iterator
my_list =[10,20,30,40]
my =iter(my_list)

print(next(my))
print(next(my))
print(next(my))
print(next(my))

#for
for i in my_list:
    print(i)

class ProductViewer:
    def __init__(self,items,per_page):
        self.items =items
        self.per_page =per_page
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index < len(self.items):
            start = self.index
            end =start + self.per_page
            self.index += self.per_page
            return self.items[start:end]
        else:
            raise StopIteration
products = ["mobile","watch","clock","computer","mouse","keyboard","cpu"]
viewer = ProductViewer(products,2)

for page in viewer:
    print("page:",page)
