# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        given two sorted linked lists list1 and list2
        return the head of merged sorted linked lists

        lists can be empty
        lists alr come sorted, return needs to be sorted
        one list can be empty, other can has nodes
        lists can be diff lengths
        cant make new nodes, have to use the curr ones

        approaches:
            just going to two pointer through
            so append node of whichever is smaller
            if one runs out just append remaining
        """

        dummy = curr =ListNode()
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        
        curr.next = list1 or list2    

        return dummy.next
        