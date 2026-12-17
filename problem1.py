# Module 7 - Problem 1: Tree Traversals
# Name: Jade Philip Gandamon
# Section: BSIT - 2D

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def inorder(node):
    if node is None:
        return
    inorder(node.left)
    print(node.data, end=" ")
    inorder(node.right)


def preorder(node):
    if node is None:
        return
    print(node.data, end=" ")
    preorder(node.left)
    preorder(node.right)


def postorder(node):
    if node is None:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.data, end=" ")


def level_order(root):
    if root is None:
        return

    queue = [root]
    front = 0

    while front < len(queue):
        node = queue[front]
        front += 1
        print(node.data, end=" ")

        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)


def build_tree():
    # Tree shown in the module:
    #             15
    #           /    \
    #         10      25
    #        /  \    /  \
    #       4   12  20  30
    #      / \
    #     2   6

    root = Node(15)
    root.left = Node(10)
    root.right = Node(25)
    root.left.left = Node(4)
    root.left.right = Node(12)
    root.right.left = Node(20)
    root.right.right = Node(30)
    root.left.left.left = Node(2)
    root.left.left.right = Node(6)
    return root


if __name__ == "__main__":
    root = build_tree()

    print("Inorder:", end=" ")
    inorder(root)
    print()

    print("Preorder:", end=" ")
    preorder(root)
    print()

    print("Postorder:", end=" ")
    postorder(root)
    print()

    print("Level-order:", end=" ")
    level_order(root)
    print()
