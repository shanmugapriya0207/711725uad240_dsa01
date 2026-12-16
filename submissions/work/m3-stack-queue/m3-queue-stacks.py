
class MyQueue:

    def __init__(self):
        self.inbox = []
        self.outbox = []

    def push(self, x):
        self.inbox.append(x)

    def transfer(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self):
        self.transfer()
        return self.outbox.pop()

    def peek(self):
        self.transfer()
        return self.outbox[-1]

    def empty(self):
        return len(self.inbox) == 0 and len(self.outbox) == 0


# Example test
q = MyQueue()
q.push(1)
q.push(1)

print(q.pop())
print(q.peek())
print(q.empty())
