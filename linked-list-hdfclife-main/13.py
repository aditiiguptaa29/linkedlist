'''
Node {
	int data,
    Node* next
}
'''
'''
This function should return true/false if linked list is palindrome/not palindrome
'''
def isPalindrome(head):
        vals = []
        current = head
        while current:
            vals.append(current.data)
            current = current.next
        
        return vals == vals[::-1]
