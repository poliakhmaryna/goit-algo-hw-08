from zadanie_1 import Node, root

def postorder_traversal(root):
        if root is None:
            return 0
        else:
            left_sum = postorder_traversal(root.left)
            right_sum= postorder_traversal(root.right)
            return (root.val+left_sum+ right_sum)
print (postorder_traversal(root))