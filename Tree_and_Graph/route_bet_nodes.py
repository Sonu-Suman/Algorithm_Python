"""
Given a directed graph and two nodes (S and E), design and algorithm to 
find the route between two nodes.
"""

class Graph:
    def __init__(self, gdict=None):
        if gdict is None:
            gdict = {}
        self.gdict = gdict
    
    def addEdge(self, vertex, edge):
        self.gdict[vertex].append(edge)
    
    def checkRoute(self, startNode, endNode):
        if startNode not in self.gdict:  # Don't iterate, just check
            return False  # Non-existing node
        if startNode == endNode:  # Success should be checked on startNode
            return True
        for neighbor in self.gdict[startNode]:
            if self.checkRoute(neighbor, endNode):
                return True  # Success: exit!
        return False


        

customdict = {"a": ['c', 'd', 'b'],
		"b": ['j'],
		"c": ['g'],
		'd': [],
		'e': ['f', 'a'],
		"f": ['i'],
		'g': ['d', 'h'],
		"h": [],
		"i": [],
		"j": []}

g = Graph(customdict)
print(g.checkRoute("a", "j"))