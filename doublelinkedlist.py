class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class Doublelinkedlist:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_front(self, new):
        if self.head is None:
            self.head = new
            self.tail = new

        else:
            new.next = self.head
            self.head.prev = new
            self.head = new

    def add_tail(self, new):
        if  self.tail is None:
            self.tail = new
            self.head = new

        else:
            self.tail.next = new
            new.prev = self.tail
            self.tail = new

    def add_between(self,new,search):
        temp = self.head
        if search != None:
            while temp != search:
                temp = temp.next

        new.next = temp.next
        new.prev = temp
        temp.next = new
        temp.next.next.prev = new

    def traverse_forward(self):
        temp = self.head
        while temp != None:
            print(temp.data, end=" ")
            temp = temp.next

    def traverse_backward(self):
        temp = self.tail
        while temp != None:
            print(temp.data, end=" ")
            temp = temp.prev

n1 = Node("this")
n2 = Node("is")
n3 = Node("week")
n4 = Node("7")
n5 = Node("code")

linkedlist = Doublelinkedlist()

linkedlist.add_front(n1)
linkedlist.add_tail(n2)
linkedlist.add_tail(n3)
linkedlist.add_tail(n5)
linkedlist.add_between(n4, n3)

linkedlist.traverse_forward()
print()
linkedlist.traverse_backward()
