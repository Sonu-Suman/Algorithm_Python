# This is a Single linked list in Python.


# This is the node for single linked list ->

class Node:
    def __init__(self, value=None):
        self.value = value
        self.next = None
        

# This is Single Linked list
class SingleLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None


    def __iter__(self):
        node = self.head
        while node:
            yield node
            node = node.next
            
    # This is for inserting node in single Linked List
    def insertNode(self, value, location):
        newNode = Node(value)
        if self.head is None:
            self.head = newNode
            self.tail = newNode
        else:
            if location == 0:
                newNode.next = self.head
                self.head = newNode
            elif location == -1:
                newNode.next = None
                self.tail.next = newNode
                self.tail = newNode
            else:
                tempNode = self.head
                index = 0
                while index<location-1:
                    tempNode = tempNode.next
                    index +=1
                nextNode = tempNode.next
                tempNode.next = newNode
                newNode.next = nextNode
                if tempNode == self.tail:
                    self.tail = newNode

    # This is for trsversing node
    def traverseSSL(self):
        if self.head is None:
            return "The SSl does not exist."
        else:
            node = self.head
            while node is not None:
                print(node.value)
                node = node.next

    # This is for searching a node and printing node value
    def SearchNode(self, value):
        if self.head is None:
            print("The SSL does not exist.")
        else:
            node = self.head
            while node is not None:
                if value == node.value:
                    return node.value

                node = node.next
                print("Your node does not exist in the single linked list.")

    # This is for deleting a node in Single Liked List.
    def deleteNode(self, location):
        if self.head is None:
            print("The SSL does not exist")
        else:
            if location == 0:
                if self.head == self.tail:
                    self.head = None
                    self.tail = None
                else:
                    self.head = self.head.next
            elif location == -1:
                if self.head == self.tail:
                    self.head = None
                    self.tail = None
                else:
                    node = self.head
                    while node is not None:
                        if self.tail == None:
                            break
                        node = node.next
                    node.next = None
                    self.tail = node
            else:
                tempNode = self.head
                index = 0
                while index<location-1:
                    tempNode = tempNode.next
                    index += 1
                nextNode = tempNode.next
                tempNode.next = nextNode.next

    # This is for deleting entire Single Linked List
    def deleteSSL(self):
        if self.head is None:
            print("The SSL does not exist.")
        else:
            self.head = None
            self.tail = None
            print("The Single Linked list was deleted.")



ssl = SingleLinkedList()
ssl.insertNode(1, 0)
ssl.insertNode(2, 1)
ssl.insertNode(3, 0)
ssl.traverseSSL()
print(ssl.SearchNode(3))
ssl.deleteNode(1)
ssl.traverseSSL()