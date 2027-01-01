# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        given head of a singly linked list 
        return the reversed linked list head

        list can have 0 nodes
        have to return head of new list

        approaches:
            going to use two pointers to reverse list 
            need a dummy node being none
        
        literal:
            none [0,1,2,3]
            prev = none, curr = head
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        """

        prev, curr = None, head
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev
        