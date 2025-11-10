'''
Node {
	int data,
    Node* next
}
'''
'''
This function should return new head of linkedlist.
'''
def insertNodeAtHead(head, data):
    new_node = Node(data)
    
    if head is None:
        new_node.next = None
        head = new_node
    else:
        new_node.next = head
        head = new_node
        
    return head
