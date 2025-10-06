class Array:
    def __init__(self):
        self.items = []
    
    def __repr__(self):
        return f'Items in the array are {self.items}'
    
    def __contains__(self,val):
        for value in self.items:
            if value  == val:
                return True
        return False
    
    def insert(self,value):
            self.items.append(value)

    def delete(self,val):
        for value in self.items:
            if val == value:
                self.items.remove(value)
            else:
                raise ValueError('Value not found')

    def search_index(self,val):
        for index,value in enumerate(self.items):
            if val == value:
                return f'{index}'

        

    def update(self,index,new):
        x = 0
        for i in range(index):
            x += 1
            print(x)
        if x == index:
            self.items[x] == new
            return self
        
        

        

    def traverse(self):
        pass



arr = Array()
arr.insert(5)
arr.insert(6)
arr.insert(7)
print(arr)

# print(arr.search_index(5))
# print(arr.search_index(6))
# print(arr.search_index(7))

arr.update(1, 100)
