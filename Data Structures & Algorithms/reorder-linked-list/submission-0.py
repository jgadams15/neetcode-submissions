# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # So essentially, the ordering alternates by pulling from the front of the list
        # then back, then front, etc.
        # how do we alternate like this?
        # if we figure out the length of the list, then use two pointers, and alternate their linkings
        slow = fast = head
        while (fast and fast.next):
            slow = slow.next
            fast = fast.next.next
        curr = slow.next
        slow.next = None
        # This split the list in half
        # now, we need to reverse the back half, starting at curr
        prev = None
        while (curr):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # now the back half is flipped, now just combine alternating each
        l1, l2 = head, prev
        while(l2):
            n1, n2 = l1.next, l2.next
            l1.next = l2
            l2.next = n1
            l2 = n2
            l1 = n1
        