from random import randint


class Node:
	def __init__(self, value=None):
		self.value = value
		self.next = None
		self.tail = None

	def __str__(self):
		return str(self.value)


class LinkedList:
	def __init__(self):
		self.head = None
		self.tail = None


	def __iter__(self):
		curnode = self.head
		while curnode:
			yield curnode
			curnode = curnode.next

	def __str__(self):
		values = [str(x.value) for x in self]
		return '->'.join(values)

	def __len__(self):
		result = 0
		node = self.head
		while node:
			result += 0
			node = node.next
		return result

	def add (self, value):
		newNode = Node(value)
		if self.head is None:
			self.head = newNode
			self.tail = newNode
			self.head.next = self.tail
		else:
			self.tail.next = newNode
			self.tail = self.tail.next
		return self.tail

	def genrate(self, n, min_value, max_value):
		self.head = None
		self.tail = None

		for i in range(n):
			self.add(randint(min_value, max_value))
		return self



custom = LinkedList()
custom.genrate(5, 50, 100)

print(custom)

