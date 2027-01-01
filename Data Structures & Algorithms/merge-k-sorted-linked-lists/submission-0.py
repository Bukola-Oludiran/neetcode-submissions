# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        index = 0
        curr = None   
        for temp in lists:
            if index == 0:
                curr = temp
            else:
                curr = self.mergeTwoLists(curr, temp)
            index += 1
        return curr

    def mergeTwoLists(self, List1, List2):
         
        head = None
        curr1 = List1
        curr2 = List2
        if (curr1.val <= curr2.val):
            head = curr1
            curr1 = curr1.next
        else:
            head = curr2
            curr2 = curr2.next
        curr = head
        

        while(curr1 != None and curr2 != None):
            if(curr1.val <= curr2.val):
                curr.next = curr1
                curr1 = curr1.next
            else:
                curr.next = curr2
                curr2 = curr2.next
            curr = curr.next

        if(curr1 == None):
            curr.next = curr2

        if(curr2 == None):
            curr.next = curr1
        return head


                
            
        
         



    

        