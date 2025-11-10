# Definition of Linked List Node

# class Node: 
# 	def __init__(self, data): 
# 		self.data = data 
# 		self.next = None

# Complete the function below

class Solution:
    def insertNodeAtaPosition(self,head,data,position):
        new_node = Node(data)
      
        if position == 0:
            new_node.next = head
            return new_node
        
        current = head
        for _ in range(position - 1):
            current = current.next
            
        new_node.next = current.next
        current.next = new_node
        
        return head  
    