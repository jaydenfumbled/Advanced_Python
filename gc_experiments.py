"""
Assignment 15: Experiments with Python's garbage collection and the gc module

See gc_research.md for the written research.

    1. Reference counting with sys.getrefcount()
    2. Objects are freed immediately when their count reaches zero
    3. Reference cycles are NOT freed by reference counting
    4. Manual collection with gc.collect() frees the cycle
    5. Generations, thresholds and gc.get_count()
    6. gc.disable() lets cycles pile up; one gc.collect() cleans them
    7. Watching automatic collections with gc.callbacks
    8. gc.is_tracked(): which objects the collector watches
    9. Inspecting collected objects with gc.DEBUG_SAVEALL and gc.garbage
"""

import gc
import sys
import time
import weakref


class Node:
    """A simple object that can point to another Node (to make cycles)."""

    def __init__(self, name):
        self.name = name
        self.partner = None

    def __repr__(self):
        return f"Node({self.name})"


def heading(text):
    print("\n" + "=" * 62 + f"\n{text}\n" + "=" * 62)


def count_nodes():
    return sum(1 for obj in gc.get_objects() if isinstance(obj, Node))


# ---------------------------------------------------------------- 1
def exp_reference_counting():
    heading("1. Reference counting")
    data = [1, 2, 3]
    # getrefcount() shows one extra reference: its own argument
    print("refcount after creating 'data'       :", sys.getrefcount(data))
    alias = data
    print("after 'alias = data'                 :", sys.getrefcount(data))
    holder = [data, data]
    print("after putting it in a list twice     :", sys.getrefcount(data))
    del alias
    del holder
    print("after deleting 'alias' and 'holder'  :", sys.getrefcount(data))


# ---------------------------------------------------------------- 2
def exp_immediate_free():
    heading("2. Freed immediately when the count reaches 0")
    obj = Node("A")
    weakref.finalize(obj, print, "   -> Node A was freed by reference counting")
    print("Deleting the only reference to Node A ...")
    del obj
    print("(the message above appeared straight away - no gc needed)")


# ---------------------------------------------------------------- 3 + 4
def exp_cycle():
    heading("3 & 4. A reference cycle needs the garbage collector")
    gc.collect()
    gc.disable()                     # stop automatic collection for this test

    x, y = Node("X"), Node("Y")
    x.partner, y.partner = y, x      # X -> Y -> X : a cycle
    weakref.finalize(x, print, "   -> Node X was freed by the garbage collector")
    weakref.finalize(y, print, "   -> Node Y was freed by the garbage collector")

    del x, y
    print("Deleted both names. Node objects still in memory:", count_nodes())
    print("Running gc.collect() ...")
    found = gc.collect()
    print(f"gc.collect() found {found} unreachable object(s)")
    print("Node objects still in memory:", count_nodes())
    gc.enable()


# ---------------------------------------------------------------- 5
def exp_generations():
    heading("5. Generations and thresholds")
    print("Thresholds (gen0, gen1, gen2):", gc.get_threshold())
    gc.collect()
    print("Counts right after a full collection:", gc.get_count())
    keep = [[] for _ in range(300)]          # 300 new container objects
    print("Counts after creating 300 lists    :", gc.get_count())

    old = gc.get_threshold()
    gc.set_threshold(1000, 15, 15)
    print("Thresholds changed to:", gc.get_threshold())
    gc.set_threshold(*old)
    print("Thresholds restored to:", gc.get_threshold())

    print("\nCollection statistics per generation:")
    for gen, stats in enumerate(gc.get_stats()):
        print(f"  generation {gen}: {stats}")
    del keep


# ---------------------------------------------------------------- 6
def make_cycles(n):
    for i in range(n):
        a, b = Node(i), Node(-i)
        a.partner, b.partner = b, a


def exp_disable():
    heading("6. With gc disabled, cycles pile up until we collect manually")
    gc.collect()
    gc.disable()
    make_cycles(50_000)
    print("Node objects left in memory after making 50,000 cycles:", count_nodes())

    start = time.perf_counter()
    found = gc.collect()
    took = time.perf_counter() - start
    print(f"Manual gc.collect() freed {found:,} objects in {took * 1000:.1f} ms")
    print("Node objects left in memory now:", count_nodes())
    gc.enable()

    print("\nTiming 200,000 cycles with automatic gc ON vs OFF:")
    for enabled in (True, False):
        gc.collect()
        gc.enable() if enabled else gc.disable()
        start = time.perf_counter()
        make_cycles(200_000)
        took = time.perf_counter() - start
        print(f"  gc {'ON ' if enabled else 'OFF'}: {took:.3f} s "
              f"(Node objects left: {count_nodes():,})")
    gc.enable()
    gc.collect()


# ---------------------------------------------------------------- 7
def exp_callbacks():
    heading("7. Watching automatic collections with gc.callbacks")
    runs = []

    def watcher(phase, info):
        if phase == "stop":
            runs.append((info["generation"], info["collected"]))

    gc.collect()
    gc.callbacks.append(watcher)
    make_cycles(20_000)              # no gc.collect() call - Python does it by itself
    gc.callbacks.remove(watcher)

    print(f"Python ran the collector automatically {len(runs)} time(s) while making 20,000 cycles")
    for gen, collected in runs[:5]:
        print(f"  generation {gen} collection freed {collected} objects")
    if len(runs) > 5:
        print(f"  ... and {len(runs) - 5} more")
    gc.collect()


# ---------------------------------------------------------------- 8
def exp_is_tracked():
    heading("8. Which objects does the collector track?")
    samples = {
        "int 42": 42,
        "string 'hi'": "hi",
        "tuple of ints (1, 2)": (1, 2),
        "empty list []": [],
        "empty dict {}": {},
        "dict with a list {'a': []}": {"a": []},
        "Node object": Node("T"),
    }
    for label, obj in samples.items():
        print(f"  {label:<28} tracked = {gc.is_tracked(obj)}")
    print("Objects that cannot hold other objects (int, str) can never form a cycle,")
    print("so the collector does not need to watch them. As an optimisation, Python also")
    print("skips containers that only hold such simple values, like (1, 2) or an empty dict.")


# ---------------------------------------------------------------- 9
def exp_debug_saveall():
    heading("9. gc.DEBUG_SAVEALL keeps collected objects in gc.garbage")
    gc.collect()
    gc.set_debug(gc.DEBUG_SAVEALL)

    p, q = Node("P"), Node("Q")
    p.partner, q.partner = q, p
    del p, q
    gc.collect()

    saved_nodes = [obj for obj in gc.garbage if isinstance(obj, Node)]
    print("Nodes found in gc.garbage:", saved_nodes)

    gc.set_debug(0)
    gc.garbage.clear()
    print("Debug flag cleared and gc.garbage emptied.")


if __name__ == "__main__":
    print("Python version:", sys.version.split()[0])
    print("Automatic garbage collection enabled:", gc.isenabled())

    exp_reference_counting()
    exp_immediate_free()
    exp_cycle()
    exp_generations()
    exp_disable()
    exp_callbacks()
    exp_is_tracked()
    exp_debug_saveall()
