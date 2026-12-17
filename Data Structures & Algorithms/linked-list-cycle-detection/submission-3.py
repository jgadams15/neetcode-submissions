# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # How do we determine when we have gone back to a previous entry in the list?
        # 1 -> 2 -> 3 -> 4 -> 2
        # we could store every value that we get and check for duplicates, but that takes up too much memory and time.
        if(head and head.next):
            p1, p2 = head, head.next
        else:
            return False
        while(p1 != p2):
            p1 = p1.next
            for i in range(2):
                if(p2.next == None):
                    return False
                p2 = p2.next
        return True