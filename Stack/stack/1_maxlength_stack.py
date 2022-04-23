class Stack:
    def __init__(self, length):
        self.stack = []
        self.count = 0
        self.maxlength = length

    def isFull(self):
        if self.count == self.maxlength:
            return True
        else:
            return False

    def spaceAvailable(self):
        return self.maxlength-self.count

    def isEmpty(self):
        if self.count == 0:
            return True
        else:
            return False

    def traverse(self):
        values = self.stack.copy()
        values.reverse()
        values = [str(i) for i in values]
        return "->".join(values)

    def add(self, value):
        if not self.isFull():
            self.stack.append(value)
            self.count += 1
            return "Value added!"
        return "Space is not available."

    def get(self):
        if not self.isEmpty():
            s = self.stack.pop(-1)
            self.count -= 1
            return s
        return "Stack is Empty."

    def Top(self):
        if not self.isEmpty():
            s = self.stack.pop(-1)
            self.stack.append(s)
            return s
        return "Stack is empty"


s = Stack(10)
print(s.add(2))
print(s.add(4))
print(s.add(6))
print(s.add(8))
print(s.add(10))
print("\n")
print("Total available memory in stack: ", s.spaceAvailable())
print("Stack is Full: ", s.isFull())
print("Stack is Empty: ", s.isEmpty())
print("Traversing the stack: ", s.traverse())
print("Deleting the element: ", s.get())
print("Traversing the Stack: ", s.traverse())
print("Total available memory in stack. : ", s.spaceAvailable())
print("Deleting element : ", s.get())