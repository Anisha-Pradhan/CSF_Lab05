class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, customer):
        self.queue.append(customer)

    def dequeue(self):
        if len(self.queue) == 0:
            return "No customers"
        return self.queue.pop(0)

    def display(self):
        print(self.queue)


# Test
customers = Queue()

customers.enqueue("Sonam")
customers.enqueue("Pema")
customers.enqueue("Karma")

print("Customers waiting:")
customers.display()

print("Serving customer:", customers.dequeue())

print("Remaining queue:")
customers.display()