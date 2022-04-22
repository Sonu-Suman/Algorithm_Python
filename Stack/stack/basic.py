class Stack:
    def __init__(self):
        self.stack = []

    def add(self, value):
        self.stack.append(value)
        return "added successfully!"

    def get(self):
        if self.isEmpty():
            return "Nothing in stack."
        return self.stack.pop(-1)

    def noOfitems(self):
        return len(self.stack)

    
    def items(self):
        if self.isEmpty():
            return "Nothing in stack"

        l = []
        for i in reversed(self.stack):
            l.append(i)

        return l

    def isEmpty(self):
        if len(self.stack)==0:
            return True
        return False


s = Stack()
print(s.add(1))
print(s.add(2))
print(s.add(3))
print(s.add(4))
print(s.add(5))
print(s.add(6))

print(s.items())
print("Total number of items: ", s.noOfitems())
print(s.get())
print(s.get())
print("Total number of items: ", s.noOfitems())
print(s.items())