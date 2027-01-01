# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None:
            return list2
        if list2 == None:
            return list1

        if list1 and list1.val < list2.val:
            newp = ListNode()
            head = ListNode(list1.val, newp)
            l1 = list1.next
            l2 = list2
            prev = None
        elif list2 and list2.val <= list1.val:
            newp = ListNode()
            head = ListNode(list2.val, newp)
            l1 = list1
            l2 = list2.next
            prev = None
        else:
            head = None
            prev = None
        
        while (l1 != None or l2 != None):

            if l1 and (l2 == None or l1.val < l2.val):
                prev = newp
                newp.val = l1.val
                newp.next = ListNode()
                newp = newp.next
                l1 = l1.next
            elif l2 and (l1 == None or l2.val <= l1.val):
                prev = newp
                newp.val = l2.val
                newp.next = ListNode()
                newp = newp.next
                l2 = l2.next
        prev.next = None
        return head



            

        