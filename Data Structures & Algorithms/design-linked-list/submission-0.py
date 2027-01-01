class ListNode:
    def __init__(self, val):
        self.value = val
        self. next = None 


class MyLinkedList:

    def __init__(self):
        self.head = ListNode(0)
        self.size = 0 


    def getPrev(self, index):
        curr = self.head
        for _ in range(index):
            curr = curr.next
        return curr 

    def get(self, index: int) -> int:
        if index >= self.size:
            return -1 
        curr = self.getPrev(index)
        curr = curr.next
        return curr.value

        

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)
        
    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return -1

        prev = self.getPrev(index)
        temp = ListNode(val)
        temp.next = prev.next 
        prev.next = temp
        self.size += 1
        
    def deleteAtIndex(self, index: int) -> None:
        if index >= self.size:
            return -1

        prev = self.getPrev(index)
        prev.next = prev.next.next

        self.size -= 1

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)