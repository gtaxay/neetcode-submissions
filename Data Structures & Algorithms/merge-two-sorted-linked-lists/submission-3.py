# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        # merge two lists
        # use dummy node to keep first value
        # create dummy using "ListNode()"

        node = ListNode()
        tail = node

        while list1 and list2:

            # if list 1 val less add to dummy next and move it forward
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            
            # move list forward
            tail = tail.next
        
        if list1:
            tail.next = list1
        else:
            tail.next = list2


        return node.next
        