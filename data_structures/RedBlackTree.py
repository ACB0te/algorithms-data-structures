from enum import Enum
from .Cola import *
import sys

import matplotlib.pyplot as plt  # Used for plotting: pip install networkx matplotlib
import networkx as nx            # Used to build the graph structure: python3 -m pip install networkx or pip install networkx

sys.setrecursionlimit(1000000000)

class Color(Enum):
    RED = 0
    BLACK = 1

class RBNode:
    def __init__(self, key, value=None, color=Color.RED):
        # Pointer to parent, left, and right children
        self._parent = None
        self._left = None
        self._right = None
        # Key that identifies the node
        self.key = key
        # Additional data
        self.data = value
        # Color of the node
        self.color = color

    def is_red(self) -> bool:
        """
        Checks if the node is red.
        """
        return self.color == Color.RED

    def is_black(self) -> bool:
        """
        Checks if the node is black.
        """
        return self.color == Color.BLACK

    def set_red(self) -> None:
        """
        Sets the node color to red.
        """
        self.color = Color.RED

    def set_black(self) -> None:
        """
        Sets the node color to black.
        """
        self.color = Color.BLACK

    def get_left(self) -> 'RBNode':
        """
        Gets the left child node.
        """
        return self._left

    def set_left(self, node) -> None:
        """
        Sets the left child node.
        """
        self._left = node
        if node is not None:
            node._parent = self

    def get_right(self) -> 'RBNode':
        """
        Gets the right child node.
        """
        return self._right

    def set_right(self, node) -> None:
        """
        Sets the right child node.
        """
        self._right = node
        if node is not None:
            node._parent = self

    def get_parent(self) -> 'RBNode':
        """
        Gets the parent node.
        """
        return self._parent

    def set_parent(self, node) -> None:
        """
        Sets the parent node.
        """
        self._parent = node

    def __str__(self):
        """
        Returns a string representation of the node, showing the key and color.
        """
        color_str = "R" if self.is_red() else "B"

        if self.data is None:
            return f"{self.key} ({color_str})"

        return f"{self.data} ({color_str})"

    def show(self, nil, level=0, prefix="Root: "):
        indent = " " * (level * 4)
        print(f"{indent}{prefix}{self}")


        if self.get_left() is not None and self.get_left() != nil:
            self.get_left().show(nil, level + 1, prefix="L--- ")

        if self.get_right() is not None and self.get_right() != nil:
            self.get_right().show(nil, level + 1, prefix="R--- ")

    def find_node(self, nil, key) -> "RBNode":
        if self.key == key:
            return self
        elif self.get_left() != nil and self.key > key:
            return self.get_left().find_node(nil, key)
        elif self.get_right() != nil and self.key < key:
            return self.get_right().find_node(nil, key)
        else:
            return None

    def min(self) -> "RBNode":
        """
            Returns the minimun element in this node's branch
        """
        current = self
        while current.get_left() is not None:
            current = current.get_left()
        return current

    def successor(self) -> "RBNode":
        """
        Finds the in-order successor of the node.

        Returns:
        -------
        RBNode
            The next node in in-order traversal (minimum of right subtree or first ancestor to the right).
        """
        if self.get_right():
            return self.get_right().min()

        # Go up until you find a node that is a left child
        temp = self
        while temp.get_parent() and temp.get_parent.get_left() != temp:
            temp = temp.get_parent

        return temp.get_parent()


    def is_balanced_tree(self) ->bool:
        """
        Checks if the Red-Black Tree is height-balanced:
        For every node, the height difference between left and right subtrees is no more than 1.

        Returns:
        -------
        bool
        """

        if self.get_left().key:
            balance_izquierdo = self.get_left().is_balanced_tree()
            if balance_izquierdo is False:
                return False
            else:
                balance_izquierdo += 1
        else:
            balance_izquierdo = 0

        if self.get_right().key:
            balance_derecho = self.get_right().is_balanced_tree()
            if balance_derecho is False:
                return False
            else:
                balance_derecho += 1
        else:
            balance_derecho = 0

        balance = balance_derecho - balance_izquierdo
        if abs(balance) > 1:
            return False
        else:
            return max(abs(balance_derecho), abs(balance_izquierdo))

    def height(self):
        """
        Computes the height of the subtree rooted at the current node.

        Returns:
        -------
        int
            The height of the subtree.
        """
        l_depth = -1
        r_depth = -1
        if self.get_left() is not None:
            l_depth = self.get_left().height()
        if self.get_right() is not None:
            r_depth = self.get_right().height()

        return max(l_depth, r_depth) + 1

    def count_nodes(self):
        """
        Return the total number of nodes in the subtree rooted at this node.
        Counts 1 for self, plus recursively counts left and right children.
        """
        # Count nodes in left subtree (0 if none)
        left = self.get_left()
        if left.key is not None:
            left_count = left.count_nodes()
        else:
            left_count = 0

        # Count nodes in right subtree (0 if none)
        right = self.get_right()
        if right.key is not None:
            right_count = right.count_nodes()
        else:
            right_count = 0

        # 1 for the current node, plus both subtrees
        return 1 + left_count + right_count

    def depths_and_leafs(self, depth: int) -> tuple[int,int]:
        """
        Traverse the subtree rooted at this node and compute:
        1. The sum of depths of all leaf nodes.
        2. The total number of leaf nodes.

        Parameters
        ----------
        depth : int
            The current nodes depth (root of the full tree would be called with depth=0).

        Returns
        -------
        (int, int)
            A tuple (sum_of_leaf_depths, leaf_count).
        """

        # Retrieve children
        left = self.get_left()
        right = self.get_right()

        # If this node is a leaf (no left and no right), contribute its depth and count = 1
        if left.key is None and right.key is None:
            return depth, 1

        # Initialize accumulators for this subtree
        total_depth = 0
        total_leafs = 0

        # Recurse into left subtree if it exists
        if left.key is not None:
            left_sum, left_count = left.depths_and_leafs(depth + 1)
            total_depth += left_sum
            total_leafs += left_count

        # Recurse into right subtree if it exists
        if right.key is not None:
            right_sum, right_count = right.depths_and_leafs(depth + 1)
            total_depth += right_sum
            total_leafs += right_count

        # Return the combined depths and leaf counts from both subtrees
        return total_depth, total_leafs

    def longest_path(self) -> list:
        """
        Compute the longest root→leaf path starting from this node.

        Returns
        -------
        list
            A list of Node instances representing the path of maximum length
            from this node down to any leaf. If this node is a leaf, returns [self].
        """
        # We never call this on None, so no need for an `if self is None` check.

        # Process left subtree
        left = self.get_left()
        if left.key is not None:
            # Prepend this node to the longest path in the left subtree
            left_path = [self] + left.longest_path()
        else:
            # No left child means the path through left is just this node
            left_path = [self]

        # Process right subtree
        right = self.get_right()
        if right.key is not None:
            # Prepend this node to the longest path in the right subtree
            right_path = [self] + right.longest_path()
        else:
            # No right child means the path through right is just this node
            right_path = [self]

        # Choose whichever path is longer
        if len(left_path) > len(right_path):
            return left_path
        else:
            return right_path

class RedBlackTree:
    def __init__(self, root: RBNode = None):
        self.NIL = RBNode(None)
        self.NIL.set_black()
        self.NIL.set_left(None)
        self.NIL.set_right(None)

        self.root = self.NIL
        if root is not None:
            self.insert(root.key, root.data)


    def left_rotate(self, x: RBNode):
        """
        Performs a left rotation on the node x.
        """
        y = x.get_right()  # Set y
        x.set_right(y.get_left())  # Turn y's left subtree into x's right subtree
        if y.get_left() != self.NIL:
            y.get_left().set_parent(x)  # Update parent of y's left subtree

        y.set_parent(x.get_parent())  # Link y's parent to x's parent
        if x.get_parent() is self.NIL:  # x was the root
            self.root = y
        elif x == x.get_parent().get_left():  # x was a left child
            x.get_parent().set_left(y)
        else:  # x was a right child
            x.get_parent().set_right(y)

        y.set_left(x)  # Put x on y's left
        x.set_parent(y)

    def right_rotate(self, y: RBNode):
        """
        Performs a right rotation on the node x.
        """
        x = y.get_left()  # Set x
        y.set_left(x.get_right())  # Turn x's right subtree into y's left subtree
        if x.get_right() != self.NIL:
            x.get_right().set_parent(y)  # Update parent of x's right subtree

        x.set_parent(y.get_parent())  # Link x's parent to y's parent
        if y.get_parent() is self.NIL:  # y was the root
            self.root = x
        elif y == y.get_parent().get_right():  # y was a right child
            y.get_parent().set_right(x)
        else:  # y was a left child
            y.get_parent().set_left(x)

        x.set_right(y)  # Put y on x's right
        y.set_parent(x)

    def tree_minimum(self, node: RBNode) -> RBNode:
        """
        Finds the node with the minimum key in the subtree rooted at node.
        """
        while node.get_left() != self.NIL:
            node = node.get_left()
        return node

    def insert(self, key, value):
        """
        Inserts a node z into the Red-Black Tree.
        """
        y = self.NIL
        x = self.root

        z = RBNode(key, value)
        # Traverse the tree to find the insertion point
        while x != self.NIL:
            y = x
            if z.key < x.key:
                x = x.get_left()
            else:
                x = x.get_right()

        # Set the parent of z
        z.set_parent(y)
        if y is self.NIL:  # Tree was empty
            self.root = z
        elif z.key < y.key:
            y.set_left(z)
        else:
            y.set_right(z)

        # Initialize the new node's children and color
        z.set_left(self.NIL)
        z.set_right(self.NIL)
        z.set_red()

        # Fix the Red-Black Tree properties
        self.insert_fixup(z)

    def insert_fixup(self, z: RBNode):
        """
        Fixes the Red-Black Tree properties after insertion.
        """
        while z.get_parent().is_red():
            if z.get_parent() == z.get_parent().get_parent().get_left():  # z's parent is a left child
                y = z.get_parent().get_parent().get_right()  # z's uncle
                if y.is_red():  # Case 1: z's uncle is red
                    z.get_parent().set_black()
                    y.set_black()
                    z.get_parent().get_parent().set_red()
                    z = z.get_parent().get_parent()
                else:
                    if z == z.get_parent().get_right():  # Case 2: z is a right child
                        z = z.get_parent()
                        self.left_rotate(z)
                    # Case 3: z is a left child
                    z.get_parent().set_black()
                    z.get_parent().get_parent().set_red()
                    self.right_rotate(z.get_parent().get_parent())
            else:  # z's parent is a right child
                y = z.get_parent().get_parent().get_left()  # z's uncle
                if  y.is_red():  # Case 1: z's uncle is red
                    z.get_parent().set_black()
                    y.set_black()
                    z.get_parent().get_parent().set_red()
                    z = z.get_parent().get_parent()
                else:
                    if z == z.get_parent().get_left():  # Case 2: z is a left child
                        z = z.get_parent()
                        self.right_rotate(z)
                    # Case 3: z is a right child
                    z.get_parent().set_black()
                    z.get_parent().get_parent().set_red()
                    self.left_rotate(z.get_parent().get_parent())

        self.root.set_black()

    def transplant(self, u: RBNode, v:RBNode):
        if u.get_parent() is None:
            self.root = v
        elif u.get_parent().get_left() == u:
            u.get_parent().set_left(v)
        else:
            u.get_parent().set_right(v)

    def find_node(self, key) -> "RBNode":
        if self.root:
            return self.root.find_node(self.NIL, key)
        else:
            return None

    def delete(self, key: str):
        """
        Deletes the node with the given key from the Red-Black Tree.

        Parameters:
        ----------
        key : str
            The key of the node to be deleted.
        """
        node = self.find_node(key)
        if node is None or node == self.NIL:
            return False

        z = node
        y = z
        original_color = y.color
        if z.get_left() == self.NIL:
            x = z.get_right()
            self.transplant(z, x)
        elif z.get_right() == self.NIL:
            x = z.get_left()
            self.transplant(z, x)
        else:
            y = self.tree_minimum(z.get_right())
            original_color = y.color
            x = y.get_right()
            if y.get_parent() != z:
                self.transplant(y, y.get_right())
                y.set_right(z.get_right())
                y.get_right().set_parent(y)
            self.transplant(z, y)
            y.set_left(z.get_left())
            y.get_left().set_parent(y)
            y.color = z.color
        if original_color == Color.BLACK:
            self.delete_fixup(x)
        return True

    def delete_fixup(self, x: RBNode) ->None:
        """
        Restores Red-Black Tree properties after a deletion, starting from node x.

        Parameters:
        ----------
        x : RBNode
            The node where the double-black issue may appear.
        """
        if x is None or x == self.NIL:
            return

        while x != self.root and x.is_black():
            if x == x.get_parent().get_left():
                w = x.get_parent().get_right()
                if w.is_red():  # Caso 1
                    w.set_black()
                    x.get_parent().set_red()
                    self.left_rotate(x.get_parent())
                    w = x.get_parent().get_right()
                if w.get_left().is_black() and w.get_right().is_black():  # Caso 2
                    w.set_red()
                    x = x.get_parent()
                else:
                    if w.get_right().is_black():  # Caso 3
                        w.get_left().set_black()
                        w.set_red()
                        self.right_rotate(w)
                        w = x.get_parent().get_right()
                    # Caso 4
                    w.color = x.get_parent().color
                    x.get_parent().set_black()
                    w.get_right().set_black()
                    self.left_rotate(x.get_parent())
                    x = self.root
            else:
                w = x.get_parent().get_left()
                if w.is_red():  # Caso 1
                    w.set_black()
                    x.get_parent().set_red()
                    self.right_rotate(x.get_parent())
                    w = x.get_parent().get_left()
                if w.get_right().is_black() and w.get_left().is_black():  # Caso 2
                    w.set_red()
                    x = x.get_parent()
                else:
                    if w.get_left().is_black():  # Caso 3
                        w.get_right().set_black()
                        w.set_red()
                        self.left_rotate(w)
                        w = x.get_parent().get_left()
                    # Caso 4
                    w.color = x.get_parent().color
                    x.get_parent().set_black()
                    w.get_left().set_black()
                    self.right_rotate(x.get_parent())
                    x = self.root
        x.set_black()

    def show(self):
        if self.root is not None and self.root != self.NIL:
            self.root.show(self.NIL)
        else:
            print("Root: None")

    def is_balanced_tree(self) ->bool:
        """
        Checks if the Red-Black Tree is height-balanced:
        For every node, the height difference between left and right subtrees is no more than 1.

        Returns:
        -------
        bool
        """

        if self.root == self.NIL:
            return True

        if self.root.get_left():
            balance_izquierdo = self.root.get_left().is_balanced_tree()
            if balance_izquierdo is False:
                return False
            else:
                balance_izquierdo += 1
        else:
            balance_izquierdo = 0

        if self.root.get_right():
            balance_derecho = self.root.get_right().is_balanced_tree()
            if balance_derecho is False:
                return False
            else:
                balance_derecho += 1
        else:
            balance_derecho = 0

        balance = balance_derecho - balance_izquierdo
        if abs(balance) > 1:
            return False
        else:
            return max(abs(balance_derecho), abs(balance_izquierdo))

    def height(self) -> None:
        """
        Computes the height of the binary tree.

        Returns:
        -------
        int
        """
        if self.root == self.NIL or (self.root.get_left() == None and self.root.get_right() == None):
            return 0
        else:
            return self.root.height()

    def count_nodes_tree(self) -> int:
        """
        Count the total number of nodes in the binary tree.

        Returns:
        -------
        int
            Total number of nodes in the tree.
        """
        if self.root == self.NIL:
            # Base case: empty tree contributes zero nodes
            return 0

        # Count the current node, then recurse on left and right
        if self.root.get_left() != self.NIL:
            left_count  = self.root.get_left().count_nodes()
        else:
            left_count = 0
        if self.root.get_right() != self.NIL:
            right_count = self.root.get_right().count_nodes()
        else:
            right_count = 0

        return 1 + left_count + right_count

    def average_depth(self) -> float:
        """
        Return the average depth (in edges) of all root→leaf paths.

        Returns:
        -------
        float
            The division of the sum of depths and the number of leafs, if no leafs then it returns 0.0
        """
        if self.root == self.NIL:
            return 0

        sum_depth,num_leafs = self.root.depths_and_leafs(0)

        if num_leafs == 0:
            return 0.0
        return sum_depth / num_leafs

    def longest_path(self) -> list:
        """
        Return the longest path from the root of this tree down to a leaf.

        Returns:
        -------
        list
            The path is returned as a list of Node instances, starting with the root.
            If the tree is empty (root is None), returns an empty list.
        """
        # Base case: if there's no tree (no root), there is no path
        if self.root == self.NIL:
            return []

        # Compute the longest path in the left subtree, or empty if no left child
        if self.root.get_left() is not None:
            left_path = self.root.get_left().longest_path()
        else:
            left_path = []

        # Compute the longest path in the right subtree, or empty if no right child
        if self.root.get_right() is not None:
            right_path = self.root.get_right().longest_path()
        else:
            right_path = []

        # Compare lengths: if left path is longer or equal, choose it;
        # otherwise choose the right path.
        # In either case, prepend the current root node to the front.
        if len(left_path) >= len(right_path):
            return [self.root] + left_path
        else:
            return [self.root] + right_path

    def skew(self) -> bool:
        """
        Sees if the tree is balanced or not.

        Returns:
        -------
        bool
            True if it is balanced or False if it si not.
        """
        if self.root == self.NIL:
            print("El árbol está vacío")
            return
        left_node = self.root.get_left()
        if left_node.key is None:
            left_height = 0
        else:
            left_height = left_node.height()

        right_node = self.root.get_right()
        if right_node.key is None:
            right_height = 0
        else:
            right_height = right_node.height()


        if abs(left_height - right_height) <=1:
            return True
        else:
            return False

def in_order(root: RBNode) -> None:
    """
    Perform an in-order traversal of the binary tree and print each nodes key.

    Visits nodes in ascending order:
    1. Left subtree
    2. Current node
    3. Right subtree

    Parameters
    ----------
    root : Node
        The current node to process. Call this initially with the trees root.
    """
    if root.key == None:
        # Base case: nothing to do for an empty subtree
        return

    # 1. Recur on the left subtree
    in_order(root.get_left())

    # 2. Visit current node (print)
    print(root.key, end="-")

    # 3. Recur on the right subtree
    in_order(root.get_right())

def pre_order(root: RBNode) -> None:
    """
    Perform a pre-order traversal of the binary tree and print each nodes key.

    Visits nodes in the following order:
    1. Current node
    2. Left subtree
    3. Right subtree

    Parameters
    ----------
    root : Node
        The current node to process. Call this initially with the trees root.
    """
    if root.key == None:
        # Base case: nothing to do for an empty subtree
        return

    # 1. Visit current node (print)
    print(root.key, end="-")

    # 2. Recur on the left subtree
    pre_order(root.get_left())

    # 3. Recur on the right subtree
    pre_order(root.get_right())

def post_order(root: RBNode) -> None:
    """
    Perform a post-order traversal of the binary tree and print each nodes key.

    Visits nodes in the following order:
    1. Left subtree
    2. Right subtree
    3. Current node

    Parameters
    ----------
    root : Node
        The current node to process. Call this initially with the trees root.
    """
    if root.key == None:
        # Base case: nothing to do for an empty subtree
        return

    # 1. Recur on the left subtree
    post_order(root.get_left())

    # 2. Recur on the right subtree
    post_order(root.get_right())

    # 3. Visit current node (print)
    print(root.key, end="-")

def level_order(tree: RedBlackTree) -> None:
    """
    Perform a level-order traversal of the binary tree and print each nodes key.

    Visits nodes level by level from top to bottom, left to right.

    Parameters
    ----------
    tree : BinaryTree
        The tree to traverse.
    """
    # If the tree is empty, nothing to print
    if tree.root == tree.NIL:
        return

    # Initialize the queue and enqueue the root node
    queue = Queue(10)        # Assumes a fixed-size circular queue of capacity 10
    queue.enqueue(tree.root)

    # Process until all nodes are visited
    while not queue.is_empty():
        # Get the front node from the queue and visit it (print)
        node = queue.dequeue()
        print(node.key, end="-")

        # Add left child to the queue if it exits
        if node.get_left() != tree.NIL:
            queue.enqueue(node.get_left())

        # Add right child to the queue if it exits
        if node.get_right() != tree.NIL:
            queue.enqueue(node.get_right())

# ───tree graphic builders ────────────────────────────────────────────────────
def plot_red_black_tree(tree, title="Red-Black Tree"):
    """
    Plots a red-black tree using networkx and matplotlib.
    Uses node.color ('RED' or 'BLACK') to determine node color.
    Assumes nodes have 'key', 'left', 'right', 'color', and 'is_nil'.
    """
    G = nx.DiGraph()
    pos = {}
    colors = []  # List to hold color for each node
    _build_red_black_tree_edges(tree.root, G, pos, colors)

    # Draw the tree
    plt.figure(figsize=(12, 6))
    nx.draw(G, pos, with_labels=True, node_size=2000, node_color=colors, font_color="white", font_size=10)
    plt.title(title)
    plt.show()

def _build_red_black_tree_edges(node: RBNode, G, pos, colors, x=0, y=0, layer=1):
    """
    Helper function to recursively build the red-black tree graph.
    Assigns position and color to each node, skipping NIL nodes.
    """
    if node is None or node.key == None:
        return
    pos[node.key] = (x, y)
    colors.append("red" if node.color == Color.RED else "black")
    if node.get_left() and not node.get_left().key == None:
        G.add_edge(node.key, node.get_left().key)
        _build_red_black_tree_edges(node.get_left(), G, pos, colors, x - 1 / layer, y - 1, layer + 1)
    if node.get_right() and not node.get_right().key == None:
        G.add_edge(node.key, node.get_right().key)
        _build_red_black_tree_edges(node.get_right(), G, pos, colors, x + 1 / layer, y - 1, layer + 1)

def rb_empty_tree() -> RedBlackTree:
    return RedBlackTree()

def rb_single_node() -> RedBlackTree:
    t = RedBlackTree()
    t.insert(1, 1)
    return t

def rb_linear_left() -> RedBlackTree:
    t = RedBlackTree()
    for v in [4, 3, 2, 1]:
        t.insert(v, v)
    return t

def rb_linear_right() -> RedBlackTree:
    t = RedBlackTree()
    for v in [1, 2, 3, 4]:
        t.insert(v, v)
    return t

def rb_complete_3_levels() -> RedBlackTree:
    t = RedBlackTree()
    for v in [4, 2, 6, 1, 3, 5, 7]:
        t.insert(v, v)
    return t

def rb_random_tree() -> RedBlackTree:
    t = RedBlackTree()
    for v in [15, 6, 3, 2, 4, 7, 13, 9, 18, 17, 20]:
        t.insert(v, v)
    return t

def test_rbtree_menu():
    tests = [
        (rb_empty_tree,        "Empty tree"),
        (rb_single_node,       "Single-node tree"),
        (rb_linear_left,       "Left-skewed (4→3→2→1)"),
        (rb_linear_right,      "Right-skewed (1→2→3→4)"),
        (rb_complete_3_levels, "Complete tree h=2"),
        (rb_random_tree,       "Random red-black tree")
    ]

    choice = 10
    while choice != 0:
        print("\n" + "="*40)
        print(" RED-BLACK TREE TEST MENU ")
        print("="*40)
        for i, (_, desc) in enumerate(tests, 1):
            print(f" {i}. {desc}")
        print(" 0. Exit")
        try:
            choice = int(input("Select tree (0-6): ").strip())
        except:
            print("Invalid choice.")
            continue

        if choice == 0:
            break

        try:
            builder, desc = tests[choice - 1]
        except IndexError:
            print("Opción inválida.")
            continue

        tree = builder()
        print(f"\n--- Testing: {desc} ---\n")

        # Show
        print("[SHOW]"); tree.show()

        # Height
        print(f"[HEIGHT] {tree.height()}")

        # Height
        print(f"[SKEW] {tree.skew()}")

        # Count nodes
        print(f"[COUNT] {tree.count_nodes_tree()}")

        # Balance check
        print(f"[IS BALANCED] {'Sí' if tree.is_balanced_tree() else 'No'}")

        # Average depth
        print(f"[AVG DEPTH] {tree.average_depth():.2f}")

        # Longest path
        print("[LONGEST PATH]:", end=" ")
        for element in tree.longest_path():
            print(element, end=" → ")
        print()

        # Insert & delete
        print("\n[INSERT 10]"); tree.insert(10, 10); tree.show()
        deleted = tree.delete(10)
        print(f"[DELETE 10] {'ok' if deleted else 'fail'}")
        tree.show()

        # Find node 4
        found = tree.find_node(4)
        if found:
            print(f"[FIND 4] found: key={found.key}")
        else:
            print(f"[FIND 4] not found")

        # Traversals
        print("\n[TRAVERSALS]")
        print(" in_order:   ", end=""); in_order(tree.root); print()
        print(" pre_order:  ", end=""); pre_order(tree.root); print()
        print(" post_order: ", end=""); post_order(tree.root); print()
        print(" level_order:", end=""); level_order(tree); print()

        opcion = input("Quieres hacer un gráfico(S/N): ")
        while opcion != "S" and opcion != "N":
            opcion = input("Quieres hacer un gráfico(S/N): ")
        if opcion == "S":
            plot_red_black_tree(tree)

if __name__ == "__main__":
    test_rbtree_menu()
