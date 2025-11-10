# Definition of Linked List Node

# class Node: 
# 	def __init__(self, data): 
# 		self.data = data 
# 		self.next = None

# Complete the function below

class Solution:
    def insertNodeAtTail(self,head,data):
      new_node = Node(data)
    
      if head is None:
          head = new_node
          return head
      
      current = head
      while current.next is not None:
          current = current.next
      
      current.next = new_node
      return head
