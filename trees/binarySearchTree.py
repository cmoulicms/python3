# # binary search tree
# import collections


# class TreeNode:
#     def __init__(self, val = 0, height = 0, left = None, right = None):
#         self.val = val
#         self.height = height
#         self.left = left
#         self.right = right


# class BST:
#     def insert(self, root, val)-> TreeNode:
#         if not root:
#             return TreeNode(val)
            
#         if val > root.val:
#             root.right = self.insert(root.right, val)
#         elif val < root.val:
#             root.left = self.insert(root.left, val)
#         return root

    
#     def height(node: TreeNode) -> int:
#         if node == None:
#             return -1
#         return node.height
    
#     def isEmpty():
#         return root == None
        
#     def inOrderTraversal(self, node: TreeNode):
#         if node == None:
#             return
        
#         self.inOrderTraversal(node.left)
#         print(node.val)
#         self.inOrderTraversal(node.right)

#     def preOrderTraversal(self, node: TreeNode):
#         if node == None:
#             return
        
#         print(node.val)
#         self.preOrderTraversal(node.left)
#         self.preOrderTraversal(node.right)

#     def postOrderTraversal(self, node: TreeNode):
#         if node == None:
#             return
        
#         self.postOrderTraversal(node.left)
#         self.postOrderTraversal(node.right)
#         print(node.val)

        


# if __name__ == "__main__":
#     root = None
#     bst = BST()
#     for i in [7,3,2,5,8,12,10,4]:
#         root = bst.insert(root, i)
#     # print(root.val)
#     q = collections.deque()
#     q.append(root)
#     print('lenght of queue')
#     print(len(q))
#     print('inorder traversal')
#     bst.inOrderTraversal(root)
#     print('preorder traversal')
#     bst.preOrderTraversal(root)
#     print('postorder traversal')
#     bst.postOrderTraversal(root)
        