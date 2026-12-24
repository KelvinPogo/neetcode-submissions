# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head == []:
            return []
        else:
            prev = None
            curr = head
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
                # curr = curr.next doesnt work 
                # because if i set 1 -> None
                # then we sever the connection 1 -> 2
                # so we save the value of 2 in a var
                # set 1 -> None
                # and then safely iterate from 1 to 2

                # why doesnt curr = curr.next work? 
                # why do we have to save this dummy var
                # nxt = curr.next? 

            return prev


        