# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # need to reorder
        # get to end then reverse in mid
        # use fast, slow to find mid

        fast, slow = head, head

        while fast and fast.next:

            fast = fast.next.next
            slow = slow.next


        # at this point slow is at mid

        curr = slow.next
        prev = slow.next = None   

        # reverse second half

        while curr:

            temp = curr
            curr = curr.next
            temp.next = prev
            prev = temp

        # prev is start of last list
        # head is start of first list

        while prev:

            tempF = head.next
            tempS = prev.next
            head.next = prev
            prev.next = tempF
            head = tempF
            prev = tempS
            
        