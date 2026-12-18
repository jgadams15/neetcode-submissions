# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


# Notes:
#  - n = 1 represents the last index of the list, and moves the other way. 
# Approach:
#  - Get length of list
#  - Set (n-1).next = n.next --> removes n
# Edge Cases:
#  - n = length
#  - length = 1
# How do we handle these edge cases?
#  - We could just include a seperate condition at the start
#  - if (length = n or length = 1) head = head.next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Get Length of List
        length = 0
        curr = head
        while(curr):
            length += 1
            curr = curr.next
        print("length: ", length)
        # Base / Edge Case:
        if(length == 1 or length == n):
            return head.next
        
        # Finding the 0-indexed nth element:
        nth = length - n
        print("nth element: ", nth)
        curr = head
        # This gets us on our nth - 1 element
        for i in range(0, nth - 1):
            curr = curr.next
        nthElement = curr.next
        curr.next = nthElement.next
        return head

        