class Node:
    def __init__(self,data):
        self.data=data
        self.next=None


class LinkedList:
    def __init__(self):
        self.head=None

    def insert_end(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node
            return

        temp=self.head
        while temp.next:
            temp=temp.next

        temp.next=new_node


    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end=" -> ")
            temp=temp.next
        print("None")


    def count_nodes(self):
        count=0
        temp=self.head

        while temp:
            count+=1
            temp=temp.next

        return count


    def find_middle(self):
        slow=self.head
        fast=self.head

        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next

        return slow.data


    def reverse_list(self):
        prev=None
        current=self.head

        while current:
            next_node=current.next
            current.next=prev
            prev=current
            current=next_node

        self.head=prev


# Test
ll=LinkedList()

ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)
ll.insert_end(40)

print("Original list:")
ll.display()

print("Number of nodes:", ll.count_nodes())

print("Middle element:", ll.find_middle())

ll.reverse_list()

print("Reversed list:")
ll.display()