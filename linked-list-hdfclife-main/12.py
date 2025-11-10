'''
Node {
	int data,
    Node* node
}
'''
'''
This function should return head of merged linked list
'''
#Return head of reversed linked list
def reverse(head):
    prev = None
    current = head
    
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
        
    head = prev
    return head
