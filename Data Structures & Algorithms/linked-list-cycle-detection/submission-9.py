# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if head is not None and head.next is None:
            return False
        start = head

        d = set()
        while start:
            if start in d:
                return True
            d.add(start)
            start = start.next
        
        return False