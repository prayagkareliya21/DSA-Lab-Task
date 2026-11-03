class Stack:
    def __init__(self):
        self.stack = []

    # Push operation
    def push(self):
        item = input("Enter element to push: ")
        self.stack.append(item)
        print(item, "pushed into stack")

    # Pop operation
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is Empty!")
        else:
            print("Popped element:", self.stack.pop())

    # Peek operation
    def peek(self):
        if len(self.stack) == 0:
            print("Stack is Empty!")
        else:
            print("Top element:", self.stack[-1])

    # Display operation
    def display(self):
        if len(self.stack) == 0:
            print("Stack is Empty!")
        else:
            print("Stack elements:", self.stack)


# Main program
s = Stack()

while True:
    print("\n----- STACK MENU -----")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        s.push()

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.peek()

    elif choice == 4:
        s.display()

    elif choice == 5:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice! Please try again.")
