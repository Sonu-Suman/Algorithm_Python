class Queue:
    def __init__(self):
        self.l = []

    def enqueue(self, value):
        self.l.append(value)

    def deque(self):
        return self.l.pop(0)

    def isEmpty(self):
        return len(self.l) == 0


class Stack:
    def __init__(self):
        self.l = []

    def push(self, value):
        self.l.append(value)

    def pop(self):
        return self.l.pop(-1)

    def isEmpty(self):
        return len(self.l)==0


def postOrderTraversal(root):
    postOrder = []
    if root is None:
        return postOrder

    s1 = Stack()
    s2 = Stack()

    s1.push(root)
    while not(s1.isEmpty()):
        node = s1.pop()
        s2.push(node.val)

        if node.left is not None:
            s1.push(node.left)

        if node.right is not None:
            s1.push(node.right)

    while not(s2.isEmpty()):
        postOrder.append(str(s2.pop()))

    return " -> ".join(postOrder)


class BinaryTree:
    def __init__(self, val=None):
        self.val = val
        self.left = None
        self.right = None

    # def leafnodes(self, root):
    #     if root is None:
    #         return
    #     if root.left.left is None:
    #         print(root.left.val)
    #     if root.right.right is None:
    #         print(root.right.val)
    #
    #     self.leafnodes(root.left)
    #     self.leafnodes(root.right)

    def levelOrderTraversal(self, root):
        levels = []
        if root is None:
            return

        q = Queue()
        q.enqueue(root)
        while not(q.isEmpty()):
            node = q.deque()
            levels.append(node.val)

            if node.left is not None:
                q.enqueue(node.left)

            if node.right is not None:
                q.enqueue(node.right)
        return levels


    def SearchNode(self, nodeValue, root):
        if root is None:
            return
        else:
            q = Queue()
            q.enqueue(root)

            while not(q.isEmpty()):
                node = q.deque()
                if nodeValue == node.val:
                    return "This is your finding value: ", nodeValue

                if node.left is not None:
                    q.enqueue(node.left)

                if node.right is not None:
                    q.enqueue(node.right)
        return "Your value doesn't exist in the Binary Tree"

    def MaximumDepth(self, root):
        if root is None:
            return 0

        left = self.MaximumDepth(root.left)
        right = self.MaximumDepth(root.right)

        return max(left, right)+1

    def maximumdiameter(self, root):
        if root is None:
            return 0

        left = self.MaximumDepth(root.left)
        right = self.MaximumDepth(root.right)

        ans = left + right + 1
        return "This is the Diameter of your Binary Tree: ", ans

    def InseartNode(self, nodeValue, root):
        newNode = BinaryTree(nodeValue)
        if root is None:
            root = newNode
            return "Added Successfully" and self.levelOrderTraversal(root)
        else:
            q = Queue()
            q.enqueue(root)
            while not(q.isEmpty()):
                node = q.deque()
                if node.left is not None:
                    q.enqueue(node.left)
                else:
                    node.left = newNode
                    return "Added Successfully" and self.levelOrderTraversal(root)

                if node.right is not None:
                    q.enqueue(node.right)
                else:
                    node.right = newNode
                    return "Added Successfully" and self.levelOrderTraversal(root)

    # This is the simple methode of bottom function if you didn't understand that then you can also use this lines of code.
    """def recursivepreOrderTraversal(self, root):
        if root is None:
            return
        
        print(root.val)
        self.recursivepreOrderTraversal(root.left)
        self.recursivepreOrderTraversal(root.right)"""


    def preOrderTraversal(self, root):
        preorder = []
        if root is None:
            return preorder

        s = Stack()
        s.push(root)

        while not(s.isEmpty()):
            node = s.pop()
            preorder.append(str(node.val))

            if node.right is not None:
                s.push(node.right)

            if node.left is not None:
                s.push(node.left)

        return " -> ".join(preorder)

    # This is the simple methode of bottom function if you didn't understand that then you can also use this lines of code.
    """def recursiveInOrderTraversal(self, root):
        if root is None:
            return
        
        self.recursiveInOrderTraversal(root.left)
        print(root.val)
        self.recursiveInOrderTraversal(root.right)"""

    def InOrderTraversal(self, root):
        inorder = []
        if root is None:
            return inorder

        s = Stack()
        node = root
        while True:
            if node is not None:
                s.push(node)
                node = node.left
            else:
                if s.isEmpty():
                    break

                node = s.pop()
                inorder.append(str(node.val))
                node = node.right

        return " -> ".join(inorder)

    # This is the simple methode of bottom function if you didn't understand that then you can also use this lines of code.
    """def recursivePostOrderTraversal(self, root):
        if root is None:
            return

        self.recursivePostOrderTraversal(root.left)
        self.recursivePostOrderTraversal(root.right)
        print(root.val)"""

    def getdepestNode(self, root):
        if root is None:
            return
        q = Queue()
        q.enqueue(root)
        while not(q.isEmpty()):
            root = q.deque()
            if root.left is not None:
                q.enqueue(root.left)

            if root.right is not None:
                q.enqueue(root.right)

        nodevalue = root.val
        return nodevalue

    def deleteDeepestNode(self, root):
        if root is None:
            return
        deep = self.getdepestNode(root)

        q = Queue()
        q.enqueue(root)
        while not(q.isEmpty()):
            node = q.deque()
            if deep == node.val:
                node.val = None
                return "Last Node successfully deleted from your Binary Tree", node.val

            if node.left is not None:
                if node.left.val is deep:
                    node.left.val = None
                    return "Last Node successfully deleted from your Binary Tree", node.val
            else:
                q.enqueue(node.left)

            if node.right is not None:
                if node.right.val is deep:
                    node.right.val = None
                    return "Last Node successfully deleted from your Binary Tree", node.val
                else:
                    q.enqueue(node.right)


# Initializing Tree.
c = BinaryTree(6)
c1_l = BinaryTree(8)
c1_r = BinaryTree(5)
c2_l = BinaryTree(9)
c2_r = BinaryTree(7)


c.left = c1_l
c.right = c1_r
c.left.left = c2_l
c.left.right = c2_r
print("\n*********************** SEARCHING A NODE ***************************************************")
print(*c.SearchNode(7, c))
print("\n********************************* FINDING MAXIMUM DEPTH ******************************************")
print(c.MaximumDepth(c))
print("\n********************************** FINDING MAXIMUM DIAMETER ******************************************8")
print(*c.maximumdiameter(c))
print("\n****************************** INSERTING NEW NODE WITH VALUE 10 ****************************************")
print(*c.InseartNode(10, c))
print(*c.InseartNode(11, c))

print("\n\n********************************** Pre-Order Traversal ********************************")
print(c.preOrderTraversal(c))
print("\n\n********************************** In-Order Traversal *******************************")
print(c.InOrderTraversal(c))
print("\n\n********************************** Post-Order Traversal *******************************")
print(postOrderTraversal(c))
print("\n\n********************************** Get deepest node *******************************")
print(*c.deleteDeepestNode(c))
print("\n\n********************************** After Deleting Node Binary Tree ****************************")
print(*c.levelOrderTraversal(c))