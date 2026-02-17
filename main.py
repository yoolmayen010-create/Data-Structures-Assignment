"""
MAIN RUNNER FILE
Runs all data structure demonstrations
"""

import arrays
import stack
import queue
import linked_list
import tree
import graph
import hash_table


def run_all():
    print("\n===== ARRAY DEMO =====")
    arrays.array_demo()

    print("\n===== STACK DEMO =====")
    s = stack.Stack()
    s.push("Book A")
    s.push("Book B")
    print("Top item:", s.peek())
    print("Removed:", s.pop())

    print("\n===== QUEUE DEMO =====")
    q = queue.Queue()
    q.enqueue("Customer 1")
    q.enqueue("Customer 2")
    print("Served:", q.dequeue())
    q.display()

    print("\n===== LINKED LIST DEMO =====")
    ll = linked_list.LinkedList()
    ll.insert(3)
    ll.insert(2)
    ll.insert(1)
    ll.display()

    print("\n===== TREE DEMO =====")
    root = tree.TreeNode(10)
    root.left = tree.TreeNode(5)
    root.right = tree.TreeNode(15)
    tree.inorder_traversal(root)
    print()

    print("\n===== GRAPH DEMO =====")
    g = graph.Graph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.display()

    print("\n===== HASH TABLE DEMO =====")
    ht = hash_table.HashTable()
    ht.insert("name", "John")
    ht.insert("course", "IT")
    print("Name:", ht.search("name"))
    ht.display()


if __name__ == "__main__":
    run_all()
