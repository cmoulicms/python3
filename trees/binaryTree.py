class Node:
    def __init__(self, value = 0, left = None, right = None):
        self.value = value
        self.left = left
        self.right = right


def populate():
    print('Enter the root node:')
    num = int(input())
    root = Node(num)
    populateHelper(root)
    return root

def populateHelper(node: Node):
    left = input(f"Do you want to enter left of {node.value}? (true/false): ").lower()
    if left == 'true':
        print(f"Enter the value of left of {node.value}:")
        num = int(input())
        node.left = Node(num)
        populateHelper(node.left)

    right = input(f"Do you want to enter right of {node.value}? (true/false): ").lower()
    if right == 'true':
        print(f"Enter the value of right of {node.value}:")
        num = int(input())
        node.right = Node(num)
        populateHelper(node.right)

def display(root):
    displayHelper(root)

def displayHelper(node: Node):
    if node == None:
        return

    print(node.value)
    if node.left:
        displayHelper(node.left)
    if node.right:
        displayHelper(node.right)



if __name__ == "__main__":
    root = populate()
    display(root)


    

