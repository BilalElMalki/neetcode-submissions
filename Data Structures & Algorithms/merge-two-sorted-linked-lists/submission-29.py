# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        list3 = ListNode(0)
        current1 = list1
        current2 = list2
        current3 = list3

        if not list1:
            return list2
        elif not list2:
            return list1
        elif not list1 and not list2:
            return list3
        else:
            while current1 and current2:
                if current1.val <= current2.val:
                    current3.next = current1
                    current1 = current1.next   
                else:
                    current3.next = current2
                    current2 = current2.next
                current3 = current3.next
            current3.next = current1 if current1 else current2
        return list3.next