class ListNode:
    def __init__(self, val = '', next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.current = ListNode(homepage)
        self.step = 0
        

    def visit(self, url: str) -> None:
        v = ListNode(url)
        self.current.next = v
        v.prev = self.current
        self.current = self.current.next


        

    def back(self, steps: int) -> str:
        
        while steps > 0 and self.current.prev is not None:
            self.current = self.current.prev
            steps -= 1

        return self.current.val
        

    def forward(self, steps: int) -> str:
        while steps > 0 and self.current.next is not None:
            self.current = self.current.next
            steps -= 1

        return self.current.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)