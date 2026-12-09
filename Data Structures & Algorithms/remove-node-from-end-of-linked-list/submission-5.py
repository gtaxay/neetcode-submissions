# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # remove nth node
        # have pointer n infront
        # alsways nth node

        # use dummy node so we skip the nth
        dummy = ListNode(0)
        dummy.next = head

        # need front so we can return dummy.next
        front = dummy
        back = head 

        for i in range(n):
            back = back.next
        

        while back:
            front = front.next
            back = back.next
        
        # skip val
        front.next = front.next.next

        return dummy.next
            




        