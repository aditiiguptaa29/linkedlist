# Definition of Linked List Node

# class Node: 
# 	def __init__(self, data): 
# 		self.data = data 
# 		self.next = None

# Complete the function below

class Solution:
    def deleteNode(self,head,position):
      if head is None:
          return None
      
      if position == 0:
          return head.next
      
      current = head
      for _ in range(position - 1):
          if current.next is None:
              break
          current = current.next
      
      if current.next is not None:
          current.next = current.next.next
          
      return head
