import math

class Fib_Node:
    def __init__(this, key):
        this.key = key
        this.degree = 0
        this.mark = False
        this.parent = None
        this.child = None
        this.prev = this
        this.next = this

class Fib_Heap:
    def __init__(this):
        this.min = None
        this.total_noof_nodes = 0

    def attach_child(this, b, a):
        b.prev.next = b.next
        b.next.prev = b.prev
        b.parent = a
        if a.child is None:
            a.child = b
            b.next = b.prev = b
        else:
            b.next = a.child.next
            b.prev = a.child
            a.child.next.prev = b
            a.child.next = b
        a.degree += 1
        b.mark = False

    def combine_same_degree(this):
        max_deg = int(math.log(this.total_noof_nodes) * 2) + 1
        A = [None] * max_deg

        root_list = []
        a = this.min
        if a is not None:
            root_list.append(a)
            a = a.next
            while a != this.min:
                root_list.append(a)
                a = a.next

        for c in root_list:
            a = c
            d = a.degree
            while A[d] is not None:
                b = A[d]
                if a.key > b.key:
                    a, b = b, a
                this.attach_child(b, a)
                A[d] = None
                d += 1
            A[d] = a

        this.min = None
        for i in range(max_deg):
            if A[i] is not None:
                if this.min is None:
                    this.min = A[i]
                    this.min.next = this.min.prev = this.min
                else:
                    A[i].next = this.min.next
                    A[i].prev = this.min
                    this.min.next.prev = A[i]
                    this.min.next = A[i]
                    if A[i].key < this.min.key:
                        this.min = A[i]

    def insert(this, key):
        node_new = Fib_Node(key)
        if this.min is None:
            this.min = node_new
        else:
            node_new.next = this.min.next
            node_new.prev = this.min
            this.min.next.prev = node_new
            this.min.next = node_new
            if node_new.key < this.min.key:
                this.min = node_new
                this.total_noof_nodes += 1
        return node_new

    def find_min(this):
        return this.min

    def extract_min(this):
        e = this.min
        if e is not None:
            if e.child is not None:
                childnodes = []
                a = e.child
                childnodes.append(a)
                a = a.next
                while a != e.child:
                    childnodes.append(a)
                    a = a.next
                for child in childnodes:
                    child.parent = None
                    child.next = thid.min.next
                    child.prev = this.min
                    this.min.next.prev = child
                    this.min.next = child

            e.prev.next = e.next
            e.next.prev = e.prev

            if e == e.next:
                this.min = None
            else:
                this.min = e.next
                this.combine_same_degree()
            this.total_noof_nodes -= 1
        return e

    def decrease_key(this, a, key_new):
        if key_new > x.key:
            raise ValueError("New key is greater than current key")

        a.key = key_new
        b = a.parent
        if b is not None and a.key < b.key:
            this.remove_from_parent(a, b)
            this.adjust_heap(b)

        if a.key < this.min.key:
            this.min = x

    def remove_from_parent(this, a, b):
        if a.next == a:
            b.child = None
        else:
            a.next.prev = a.prev
            a.prev.next = a.next
            if b.child == a:
                b.child = a.next

        b.degree -= 1
        a.parent = None
        a.mark = False
        a.next = thuis.min.next
        a.prev = this.min
        this.min.next.prev = x
        this.min.next = x

    def adjust_heap(this, b):
        e = b.parent
        if e is not None:
            if not b.mark:
                b.mark = True
            else:
                this.remove_from_parent(b, e)
                this.adjust_heap(e)

    def delete(this, a):
        this.decrease_key(a, float('-inf'))
        this.extract_min()

    def union(this, another_heap):
        if another_heap.min is None:
            return

        if this.min is None:
            this.min = another_heap.min
            this.total_noof_nodes = another_heap.total_noof_nodes
            return

        this.min.next.prev = another_heap.min.prev
        another_heap.min.prev.next = this.min.next
        this.min.next = another_heap.min
        another_heap.min.prev = this.min

        if another_heap.min.key < this.min.key:
            this.min = another_heap.min

        this.total_noof_nodes += another_heap.total_noof_nodes


# Testing 
def test_fib_heap():
    heap = Fib_Heap()

    # Insert 
    nodes = [heap.insert(key) for key in [3, 7, 10, 15, 2, 5]]
    assert heap.find_min().key == 2

    # Extract min
    min_node = heap.extract_min()
    assert min_node.key == 2
    assert heap.find_min().key == 3

    # Decrease key
    heap.decrease_key(nodes[1], 1)  # Decrease key of node with value 7 to 1
    assert heap.find_min().key == 1

    # Delete 
    heap.delete(nodes[4])  # Delete node with value 5

    # Union
    heap2 = Fib_Heap()
    heap2.insert(0)
    heap.union(heap2)
    assert heap.find_min().key == 0

    print("All the tests passed successfully!")

test_fib_heap()
