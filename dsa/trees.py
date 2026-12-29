"""Binary tree practice, questions 101–113 (except 114 onward)."""
from dataclasses import dataclass
from collections import deque
import unittest


@dataclass(eq=False)
class TreeNode:
    value:int
    left:'TreeNode | None'=None
    right:'TreeNode | None'=None


def preorder(root):
    """Root-left-right. O(n) time, O(h) traversal stack excluding output."""
    if not root: return []
    output,stack=[],[root]
    while stack:
        node=stack.pop(); output.append(node.value)
        if node.right: stack.append(node.right)
        if node.left: stack.append(node.left)
    return output


def inorder(root):
    """Left-root-right. O(n) time/O(h) stack excluding output."""
    output,stack=[],[]
    while root or stack:
        while root:
            stack.append(root);root=root.left
        root=stack.pop(); output.append(root.value); root=root.right
    return output


def postorder(root):
    """Left-right-root. O(n) time/O(n) space."""
    if not root: return []
    output,stack=[],[root]
    while stack:
        node=stack.pop(); output.append(node.value)
        if node.left: stack.append(node.left)
        if node.right: stack.append(node.right)
    return output[::-1]


def level_order(root):
    """Return rows of values. O(n) time/O(w) queue excluding output."""
    if not root: return []
    rows,queue=[],deque([root])
    while queue:
        row=[]
        for _ in range(len(queue)):
            node=queue.popleft();row.append(node.value)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        rows.append(row)
    return rows


def zigzag(root):
    """Alternate level order directions. O(n) time/O(n) total space."""
    return [row if i%2==0 else row[::-1] for i,row in enumerate(level_order(root))]


def max_depth(root):
    """Max depth in nodes; empty tree zero. O(n) time/O(h) recursion."""
    return 0 if root is None else 1+max(max_depth(root.left),max_depth(root.right))


def min_depth(root):
    """Shortest root-leaf path in nodes. O(n) time/O(w) queue."""
    if not root: return 0
    queue=deque([(root,1)])
    while queue:
        node,depth=queue.popleft()
        if not node.left and not node.right: return depth
        if node.left: queue.append((node.left,depth+1))
        if node.right: queue.append((node.right,depth+1))


def diameter(root):
    """Longest path length in edges. O(n) time/O(h) recursion."""
    best=0
    def depth(node):
        nonlocal best
        if not node: return 0
        left,right=depth(node.left),depth(node.right)
        best=max(best,left+right)
        return 1+max(left,right)
    depth(root)
    return best


def is_balanced(root):
    """Check every subtree depth difference <=1. O(n) time/O(h) recursion."""
    def depth(node):
        if not node: return 0
        left,right=depth(node.left),depth(node.right)
        if left<0 or right<0 or abs(left-right)>1: return -1
        return 1+max(left,right)
    return depth(root)>=0


def invert(root):
    """Swap children recursively in place. O(n) time/O(h) recursion."""
    if root:
        root.left,root.right=invert(root.right),invert(root.left)
    return root


def is_symmetric(root):
    """Test mirror symmetry in values and shape. O(n) time/O(h) recursion."""
    def mirror(a,b):
        if not a or not b: return a is b
        return a.value==b.value and mirror(a.left,b.right) and mirror(a.right,b.left)
    return root is None or mirror(root.left,root.right)


def same_tree(a,b):
    """Check equal shape and values. O(n) time/O(h) recursion."""
    if not a or not b: return a is b
    return a.value==b.value and same_tree(a.left,b.left) and same_tree(a.right,b.right)


def has_path_sum(root,target):
    """Check root-leaf sum. O(n) time/O(h) recursion."""
    if not root: return False
    if not root.left and not root.right: return root.value==target
    return has_path_sum(root.left,target-root.value) or has_path_sum(root.right,target-root.value)


class TreeTests(unittest.TestCase):
    def setUp(self):
        self.tree=TreeNode(1,TreeNode(2,TreeNode(4)),TreeNode(3))

    def test_traversals(self):
        self.assertEqual(preorder(self.tree),[1,2,4,3])
        self.assertEqual(inorder(self.tree),[4,2,1,3])
        self.assertEqual(postorder(self.tree),[4,2,3,1])
        self.assertEqual(preorder(None),[])

    def test_levels(self):
        self.assertEqual(level_order(self.tree),[[1],[2,3],[4]])
        self.assertEqual(zigzag(self.tree),[[1],[3,2],[4]])
        self.assertEqual(level_order(None),[])

    def test_depths(self):
        self.assertEqual(max_depth(self.tree),3)
        self.assertEqual(min_depth(self.tree),2)
        self.assertEqual(min_depth(TreeNode(1,TreeNode(2))),2)
        self.assertEqual(max_depth(None),0)

    def test_diameter(self):
        self.assertEqual(diameter(self.tree),3)
        self.assertEqual(diameter(None),0)

    def test_balanced(self):
        self.assertTrue(is_balanced(self.tree))
        self.tree.left.left.left=TreeNode(5)
        self.assertFalse(is_balanced(self.tree))

    def test_invert(self):
        self.assertEqual(preorder(invert(self.tree)),[1,3,2,4])
        self.assertEqual(preorder(invert(self.tree)),[1,2,4,3])

    def test_symmetric(self):
        self.assertFalse(is_symmetric(self.tree))
        self.assertTrue(is_symmetric(TreeNode(1,TreeNode(2),TreeNode(2))))
        self.assertTrue(is_symmetric(None))

    def test_same(self):
        self.assertTrue(same_tree(self.tree,self.tree))
        self.assertFalse(same_tree(self.tree,TreeNode(1)))
        self.assertTrue(same_tree(None,None))

    def test_path(self):
        self.assertTrue(has_path_sum(self.tree,7))
        self.assertFalse(has_path_sum(self.tree,3))
        self.assertFalse(has_path_sum(None,0))


if __name__=='__main__':
    unittest.main()
