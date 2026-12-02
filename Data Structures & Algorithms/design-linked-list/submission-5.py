class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class MyLinkedList:

    def __init__(self):
        self.head = ListNode(0)
        self.tail = ListNode(0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        curr = self.head.next
        for _ in range(index):
            curr = curr.next
        return curr.val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        pred = self.head
        for _ in range(index):
            pred = pred.next
        succ = pred.next

        to_add = ListNode(val, succ, pred)
        pred.next = to_add
        succ.prev = to_add
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        pred = self.head
        print("b4 for:" + str(pred.val))
        for _ in range(index):
            pred = pred.next
            print("in for:" + str(pred.val))
        print("after for:" + str(pred.val))    
        succ = pred.next.next

        
        pred.next = succ
        succ.prev = pred
        self.size -= 1
