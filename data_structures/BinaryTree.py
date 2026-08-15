# Import the class queue
from .Cola import *

import matplotlib.pyplot as plt  # Used for plotting
import networkx as nx            # Used to build the graph structure

class Node:
    def __init__(self, key, value=None):
        """
        Initializes a new Node with a key and an optional value.

        Parameters:
        ----------
        key : any
            Unique identifier for the node.
        value : any, optional
            Additional data associated with the node.
        """
        self._parent = None  # Pointer to the parent node
        self._left = None    # Pointer to the left child
        self._right = None   # Pointer to the right child
        self.key = key       # Key that identifies the node
        self.data = value    # Optional additional data

    def get_left(self) -> 'Node':
        """
        Retrieves the left child of the node.

        Returns:
        -------
        Node or None
        """
        return self._left

    def set_left(self, node) -> None:
        """
        Sets the left child of the node and updates the parent reference.

        Parameters:
        ----------
        node : Node
        """
        self._left = node
        if node is not None:
            node.set_parent(self)

    def get_right(self) -> 'Node':
        """
        Retrieves the right child of the node.

        Returns:
        -------
        Node or None
        """
        return self._right

    def set_right(self, node) -> None:
        """
        Sets the right child of the node and updates the parent reference.

        Parameters:
        ----------
        node : Node
        """
        self._right = node
        if node is not None:
            node.set_parent(self)

    def get_parent(self) -> 'Node':
        """
        Retrieves the parent of the node.

        Returns:
        -------
        Node or None
        """
        return self._parent

    def set_parent(self, node) -> None:
        """
        Sets the parent of the node.

        Parameters:
        ----------
        node : Node
        """
        self._parent = node

    def get_key(self):
        """
        Returns the key of the node.
        """
        return self.key

    def set_key(self, key):
        """
        Sets the key of the node.

        Parameters:
        ----------
        key : any
            New key to assign to the node.
        """

    def __str__(self):
        """
        Returns a string representation of the node (its key).
        """
        if self.data is None:
            return f"{self.key}"
        else:
            return f"{self.data}"

    def find_node(self, key) -> 'Node':
        """
        Finds a node with the specified key in the subtree rooted at this node.
        """
        if self.key == key:
            return self
        elif key < self.key and self.get_left() is not None:
            return self.get_left().find_node(key)
        elif key > self.key and self.get_right() is not None:
            return self.get_right().find_node(key)
        return None

    def show(self, level=0, prefix="Root: ") -> None:
        """
        Displays the current node and its descendants in a hierarchical format.

        Parameters:
        ----------
        level : int
            Depth level of the node (used for indentation).
        prefix : str
            Prefix indicating the relationship of the node (e.g., "Root", "L---", "R---").
        """
        indent = " " * (level * 4)
        print(f"{indent}{prefix}{self}")

        if self.get_left() is not None:
            self.get_left().show(level + 1, prefix="L--- ")
        if self.get_right() is not None:
            self.get_right().show(level + 1, prefix="R--- ")


    def min_key(self):
        """
        Finds the node with the minimum key in the subtree.

        Returns:
        -------
        Node
        """
        current = self
        while current.get_left() is not None:
            current = current.get_left()
        return current

    def insert(self, node: 'Node') -> None:
        """
        Inserts a node into the binary search tree following BST rules.
        """
        if node.key < self.key:
            if self.get_left() is None:
                self.set_left(node)
            else:
                self.get_left().insert(node)
        elif node.key > self.key:
            if self.get_right() is None:
                self.set_right(node)
            else:
                self.get_right().insert(node)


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

    def successor(self):
        """
        Finds the in-order successor of the current node.

        Returns:
        -------
        Node or None
        """
        if self.get_right() is not None:
            return self.get_right().min_key()

        current = self
        parent = self.get_parent()
        while parent is not None and current == parent.get_right():
            current = parent
            parent = parent.get_parent()

        return parent  # Devuelve None si no hay sucesor

    def count_nodes(self):
        """
        Return the total number of nodes in the subtree rooted at this node.
        Counts 1 for self, plus recursively counts left and right children.
        """
        # Count nodes in left subtree (0 if none)
        left = self.get_left()
        if left is not None:
            left_count = left.count_nodes()
        else:
            left_count = 0

        # Count nodes in right subtree (0 if none)
        right = self.get_right()
        if right is not None:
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
        if left is None and right is None:
            return depth, 1

        # Initialize accumulators for this subtree
        total_depth = 0
        total_leafs = 0

        # Recurse into left subtree if it exists
        if left is not None:
            left_sum, left_count = left.depths_and_leafs(depth + 1)
            total_depth += left_sum
            total_leafs += left_count

        # Recurse into right subtree if it exists
        if right is not None:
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
        if left is not None:
            # Prepend this node to the longest path in the left subtree
            left_path = [self] + left.longest_path()
        else:
            # No left child means the path through left is just this node
            left_path = [self]

        # Process right subtree
        right = self.get_right()
        if right is not None:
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

    def is_balanced_tree(self) ->bool:
        """
        Checks if the Red-Black Tree is height-balanced:
        For every node, the height difference between left and right subtrees is no more than 1.

        Returns:
        -------
        bool
        """
        if self.get_left():
            balance_izquierdo = self.get_left().is_balanced_tree()
            if balance_izquierdo is False:
                return False
            else:
                balance_izquierdo += 1
        else:
            balance_izquierdo = 0

        if self.get_right():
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


class BinaryTree:
    def __init__(self, root: Node = None):
        """
        Initializes the binary tree with a root node.

        Parameters:
        ----------
        root : Node
            The root node of the binary tree.
        """
        self.root = root

    def show(self) -> None:
        """Displays the entire binary tree."""
        if self.root is None:
            return
        self.root.show()

    def find_node(self, key):
        """Finds the node with the specified key."""
        if self.root is not None:
            return self.root.find_node(key)
        return None

    def insert(self, key, value=None) -> None:
        """
        Inserts a new node with the given key and value into the binary tree.

        Parameters:
        ----------
        key : any
        value : any
        """
        new_node = Node(key, value)
        if self.root is None:
            self.root = new_node
        else:
            current = self.root
            cond = True
            while cond:
                if key < current.key:
                    if current.get_left() is None:
                        current.set_left(new_node)
                        cond = False
                    else:
                        current = current.get_left()
                else:
                    if current.get_right() is None:
                        current.set_right(new_node)
                        cond = False
                    else:
                        current = current.get_right()

    def height(self) -> None:
        """
        Computes the height of the binary tree.

        Returns:
        -------
        int
        """
        if self.root is None or (self.root.get_left() == None and self.root.get_right() == None):
            return 0
        else:
            return self.root.height()


    def delete(self, key) -> bool:
        """
        Deletes the node with the specified key from the binary search tree.

        Parameters:
        ----------
        key : any
            The key of the node to delete.

        Returns:
        -------
        bool
            True if the node was deleted, False otherwise.
        """
        node_to_delete = self.find_node(key)
        if node_to_delete is None:
            return False

        parent = node_to_delete.get_parent()

        # Case 1: No children
        if node_to_delete.get_left() is None and node_to_delete.get_right() is None:
            if parent is None:  # The node is the root
                self.root = None
            elif node_to_delete == parent.get_left():
                parent.set_left(None)
            else:
                parent.set_right(None)

        # Case 2: One child
        elif node_to_delete.get_left() is None or node_to_delete.get_right() is None:
            # Determine the existing child
            child = node_to_delete.get_left() if node_to_delete.get_left() else node_to_delete.get_right()

            # Connect child with grandparent
            if parent is None:  # If root
                self.root = child
                self.root.set_parent(None)
            elif node_to_delete == parent.get_left():
                parent.set_left(child)
            else:
                parent.set_right(child)

            child.set_parent(parent)  # Ensure child knows its new parent

        # Case 3: Two children
        else:
            # Find in-order successor (smallest node in right subtree)
            successor = node_to_delete.get_right()
            while successor.get_left():
                successor = successor.get_left()

            # Swap values
            node_to_delete.set_key(successor.get_key())

            # Delete the successor (it has at most one child)
            successor_parent = successor.get_parent()
            successor_child = successor.get_right()  # Successor can only have a right child

            if successor_parent.get_left() == successor:
                successor_parent.set_left(successor_child)
            else:
                successor_parent.set_right(successor_child)

            if successor_child:
                successor_child.set_parent(successor_parent)

        return True

    def skew(self) -> bool:
        """
        Sees if the tree is balanced or not.

        Returns:
        -------
        bool
            True if it is balanced or False if it si not.
        """
        if self.root is None:
            print("El árbol está vacío")
            return
        left_node = self.root.get_left()
        if left_node is None:
            left_height = 0
        else:
            left_height = left_node.height()

        right_node = self.root.get_right()
        if right_node is None:
            right_height = 0
        else:
            right_height = right_node.height()


        if abs(left_height - right_height) <=1:
            return True
        else:
            return False

    def count_nodes_tree(self) -> int:
        """
        Count the total number of nodes in the binary tree.

        Returns:
        -------
        int
            Total number of nodes in the tree.
        """
        if self.root is None:
            # Base case: empty tree contributes zero nodes
            return 0

        # Count the current node, then recurse on left and right
        if self.root.get_left() is not None:
            left_count  = self.root.get_left().count_nodes()
        else:
            left_count = 0
        if self.root.get_right() is not None:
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
        if self.root is None:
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
        if self.root is None:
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

    def is_balanced_tree(self) ->bool:
        """
        Checks if the Red-Black Tree is height-balanced:
        For every node, the height difference between left and right subtrees is no more than 1.

        Returns:
        -------
        bool
        """

        if self.root is None:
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

def swap_contents(node1:Node, node2:Node) -> None:
    """
    Swaps the keys and data of two nodes, keeping pointers unchanged.

    Parameters:
    ----------
    node1 : Node
    node2 : Node
    """
    node1.key, node2.key = node2.key, node1.key
    node1.data, node2.data = node2.data, node1.data


def in_order(root: Node) -> None:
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
    if root is None:
        # Base case: nothing to do for an empty subtree
        return

    # 1. Recur on the left subtree
    in_order(root.get_left())

    # 2. Visit current node (print)
    print(root.key, end="-")

    # 3. Recur on the right subtree
    in_order(root.get_right())

def pre_order(root: Node) -> None:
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
    if root is None:
        # Base case: nothing to do for an empty subtree
        return

    # 1. Visit current node (print)
    print(root.key, end="-")

    # 2. Recur on the left subtree
    pre_order(root.get_left())

    # 3. Recur on the right subtree
    pre_order(root.get_right())

def post_order(root: Node) -> None:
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
    if root is None:
        # Base case: nothing to do for an empty subtree
        return

    # 1. Recur on the left subtree
    post_order(root.get_left())

    # 2. Recur on the right subtree
    post_order(root.get_right())

    # 3. Visit current node (print)
    print(root.key, end="-")

def level_order(tree: BinaryTree) -> None:
    """
    Perform a level-order traversal of the binary tree and print each nodes key.

    Visits nodes level by level from top to bottom, left to right.

    Parameters
    ----------
    tree : BinaryTree
        The tree to traverse.
    """
    # If the tree is empty, nothing to print
    if tree.root is None:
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
        if node.get_left() is not None:
            queue.enqueue(node.get_left())

        # Add right child to the queue if it exits
        if node.get_right() is not None:
            queue.enqueue(node.get_right())



# ─── tree graphic builders ────────────────────────────────────────────────────

def plot_binary_tree(tree, title="Binary Tree"):
    """
    Plots a binary search tree using networkx and matplotlib.
    Assumes the tree has a 'root' attribute and nodes have 'key', 'left', and 'right'.
    """
    G = nx.DiGraph()  # Create a directed graph
    pos = {}          # Dictionary to store node positions
    _build_binary_tree_edges(tree.root, G, pos)

    # Draw the tree
    plt.figure(figsize=(12, 6))
    nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue", font_size=10)
    plt.title(title)
    plt.show()

def _build_binary_tree_edges(node:Node, G, pos, x=0, y=0, layer=1):
    """
    Helper function to recursively build the graph structure from the tree.
    Adds nodes and edges to the graph and computes their (x, y) position.
    """
    if node is None:
        return
    pos[node.key] = (x, y)
    if node.get_left():
        G.add_edge(node.key, node.get_left().key)
        _build_binary_tree_edges(node.get_left(), G, pos, x - 1 / layer, y - 1, layer + 1)
    if node.get_right():
        G.add_edge(node.key, node.get_right().key)
        _build_binary_tree_edges(node.get_right(), G, pos, x + 1 / layer, y - 1, layer + 1)

# ─── Test tree builders ────────────────────────────────────────────────────
# Each function builds a test BinaryTree for different scenarios:

def empty_tree() -> BinaryTree:
    """
    Build an empty BinaryTree (root=None).
    """
    return BinaryTree(None)

def single_node() -> BinaryTree:
    """
    Build a tree with exactly one node (key=1).
    """
    return BinaryTree(Node(1, 1))

def left_skewed() -> BinaryTree:
    """
    Build a left-skewed tree: 4->3->2->1.
    Worst-case unbalanced on the left.
    """
    root = Node(4, 4)
    n3 = Node(3, 3); n2 = Node(2, 2); n1 = Node(1, 1)
    root.set_left(n3); n3.set_left(n2); n2.set_left(n1)
    return BinaryTree(root)

def right_skewed() -> BinaryTree:
    """
    Build a right-skewed tree: 1->2->3->4.
    Worst-case unbalanced on the right.
    """
    root = Node(1, 1)
    n2 = Node(2, 2); n3 = Node(3, 3); n4 = Node(4, 4)
    root.set_right(n2); n2.set_right(n3); n3.set_right(n4)
    return BinaryTree(root)

def complete_h2() -> BinaryTree:
    """
    Build a complete tree of height 2:
        2
       / \\
      1   3
    Balanced minimal tree.
    """
    root = Node(2, 2)
    root.set_left(Node(1, 1)); root.set_right(Node(3, 3))
    return BinaryTree(root)

def example_tree() -> BinaryTree:
    """
    Build a random example of a Binary Tree.
    Mixed structure, height=3.
    """
    nodo15 = Node(15, 15)
    nodo6 = Node(6, 6)
    nodo3 = Node(3, 3)
    nodo2 = Node(2, 2)
    nodo4 = Node(4, 4)
    nodo7 = Node(7, 7)
    nodo13 = Node(13, 13)
    nodo9 = Node(9, 9)
    nodo18 = Node(18, 18)
    nodo17 = Node(17, 17)
    nodo20 = Node(20, 20)

    nodo15.set_left(nodo6)
    nodo15.set_right(nodo18)

    nodo6.set_left(nodo3)
    nodo6.set_right(nodo7)

    nodo3.set_left(nodo2)
    nodo3.set_right(nodo4)

    nodo7.set_right(nodo13)

    nodo13.set_left(nodo9)

    nodo18.set_left(nodo17)
    nodo18.set_right(nodo20)

    return BinaryTree(nodo15)

def left_heavy_lvl1() -> BinaryTree:
    """
    Build a tree left-heavy at level 1:
        10
       /  \\
      5    15
     /
    2
    """
    root = Node(10, 10)
    root.set_left(Node(5, 5)); root.set_right(Node(15, 15))
    root.get_left().set_left(Node(2, 2))
    return BinaryTree(root)

def complete_h3() -> BinaryTree:
    """
    Build a complete tree of height 3:
            4
           / \\
          2   6
         / \\ / \\
        1  3 5  7
    Fully balanced.
    """
    root = Node(4, 4)
    a, b = Node(2, 2), Node(6, 6)
    root.set_left(a); root.set_right(b)
    a.set_left(Node(1, 1)); a.set_right(Node(3, 3))
    b.set_left(Node(5, 5)); b.set_right(Node(7, 7))
    return BinaryTree(root)



if __name__ == "__main__":
    tests = [
        (empty_tree,      "Empty tree"),
        (single_node,     "Single-node tree"),
        (left_skewed,     "Left-skewed (4→3→2→1)"),
        (right_skewed,    "Right-skewed (1→2→3→4)"),
        (complete_h2,     "Complete tree h=2"),
        (example_tree,    "Random tree"),
        (left_heavy_lvl1, "Left-heavy lvl 1"),
        (complete_h3,     "Complete tree h=3"),
    ]
    choice = 10
    while choice != 0:
        print("\n" + "="*40)
        print(" BINARY TREE TEST MENU ")
        print("="*40)
        for i, (_, desc) in enumerate(tests, 1):
            print(f" {i}. {desc}")
        print(" 0. Exit")
        choice = input("Select tree (0-8): ").strip()
        try:
            choice = int(choice)
            idx = choice - 1
            builder, desc = tests[idx]
        except:
            print("Invalid choice, try again.")
        if choice != 0:

            # build fresh tree
            tree = builder()
            print(f"\n--- Testing: {desc} ---\n")

            # Show (level-order)
            print("[SHOW] Level-order: "); tree.show()

            # Height
            print(f"[HEIGHT] {tree.height()}")

            # Count nodes
            print(f"[COUNT] {tree.count_nodes_tree()}")

            # Skew (balanced?)
            balanced = tree.skew()
            if balanced:
                print(f"[SKEW] {'balanced'}")
            else:
                print(f"[SKEW] {'unbalanced'}")

            # Average depth
            print(f"[AVG DEPTH] {tree.average_depth():.2f}")

            # Longest path
            lp = tree.longest_path()
            print("[LONGEST PATH]:", end=" ")
            for element in lp:
                print(element,end="->")
            print()

            #Is balanced
            balanced = tree.is_balanced_tree()
            if balanced:
                print(f"[Balance] {'balanced'}")
            else:
                print(f"[Balance] {'unbalanced'}")


            # Insert & delete
            print("\n[INSERT 10]"); tree.insert(10, 10); tree.show()
            if tree.delete(10):
                print("[DELETE 10] ", "ok")
            else:
                print("[DELETE 10] ", "fail")
            tree.show()

            # Find node 4
            found = tree.find_node(4)
            if found:
                print(f"[FIND 4] {'found: key='+str(found.key)}")
            else:
                print(f"[FIND 4] {'not found'}")

            # Traversals
            print("\n[TRAVERSALS]")
            print(" in_order:  ", end=""); in_order(tree.root); print()
            print(" pre_order: ", end=""); pre_order(tree.root); print()
            print(" post_order:", end=""); post_order(tree.root); print()
            print(" level_order:", end=""); level_order(tree); print()

            opcion = input("Quieres hacer un gráfico(S/N): ")
            while opcion != "S" and opcion != "N":
                opcion = input("Quieres hacer un gráfico(S/N): ")
            if opcion == "S":
                plot_binary_tree(tree)
