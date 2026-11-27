# Assignment 15: Python's Automatic Garbage Collection

## Aim
To research how Python frees memory automatically and to experiment with manual garbage collection using the `gc` module.

## 1. What is garbage collection?
When a program creates objects (lists, dictionaries, class instances), they take up memory. Once the program can no longer reach an object, that memory should be given back. Garbage collection does this automatically, so the programmer does not have to free memory by hand as in C.

CPython (the standard Python) uses **two mechanisms** that work together:

| Mechanism | What it handles | When it runs |
|---|---|---|
| Reference counting | Almost all objects | Immediately, every time a reference is added or removed |
| Cyclic garbage collector (`gc`) | Groups of objects that refer to each other (reference cycles) | Periodically, based on thresholds, or when `gc.collect()` is called |

## 2. Reference counting
Every object keeps a count of how many references point to it.

- The count goes **up** when the object is assigned to a variable, put into a list, or passed to a function.
- The count goes **down** when a variable is deleted (`del`), reassigned, or goes out of scope.
- When the count reaches **zero**, the object is freed straight away.

`sys.getrefcount(obj)` shows the count. It is always one higher than expected, because passing the object to the function creates a temporary reference.

**Strength:** memory is freed immediately and predictably.
**Weakness:** it cannot free reference cycles.

## 3. The problem: reference cycles
```python
x = Node("X")
y = Node("Y")
x.partner = y
y.partner = x
del x, y
```
After `del`, nothing in the program can reach X or Y, but each still has a reference count of 1 because they point to each other. Reference counting alone would never free them, so memory would leak.

## 4. The cyclic garbage collector
The `gc` module finds unreachable cycles:

1. It only watches **container objects** (lists, dicts, class instances, and so on), because only containers can hold references and form cycles. Integers and strings are not tracked (`gc.is_tracked()`).
2. For each tracked object it subtracts the references that come from *other tracked objects*. Objects left with a count above zero are reachable from outside (from variables), so they and everything they point to are kept alive.
3. Everything else is unreachable garbage and is freed.

### Generations
Most objects die young (temporary lists, loop variables), so Python groups objects into **generations**:

- **Generation 0:** new objects. Checked most often.
- **Generation 1:** objects that survived one collection.
- **Generation 2:** long-lived objects. Checked least often.

A collection of generation 0 starts when *(allocations − deallocations)* exceeds `threshold0`. On Python 3.13 the default thresholds are `(2000, 10, 10)`, as `gc.get_threshold()` showed in the experiment. This saves time, because old objects are not scanned again and again.

> **Version note:** Python 3.14 introduced an incremental collector that removed generation 1, but Python 3.14.5 brought generation 1 back to keep the behaviour of 3.13. The exact numbers may therefore differ between versions. The experiments below were run on Python 3.13.

## 5. Useful `gc` functions

| Function | Purpose |
|---|---|
| `gc.collect(generation=2)` | Run a collection manually. Returns the number of unreachable objects found |
| `gc.disable()` / `gc.enable()` / `gc.isenabled()` | Turn automatic collection off and on |
| `gc.get_threshold()` / `gc.set_threshold()` | Read or change how often collection runs |
| `gc.get_count()` | Current counts for each generation |
| `gc.get_stats()` | Number of collections and objects collected per generation |
| `gc.get_objects()` | All objects the collector is tracking |
| `gc.is_tracked(obj)` | Whether the collector watches this object |
| `gc.get_referrers()` / `gc.get_referents()` | Which objects refer to, or are referred to by, an object |
| `gc.callbacks` | List of functions called before and after every collection |
| `gc.set_debug(gc.DEBUG_SAVEALL)` | Keep collected objects in `gc.garbage` for inspection |
| `gc.freeze()` | Move all current objects to a permanent generation that is ignored by later collections |

## 6. Experiments and observations (`gc_experiments.py`)

| # | Experiment | Observation |
|---|---|---|
| 1 | `sys.getrefcount()` on a list while adding and removing references | Count went 2 → 3 → 5 → 2 |
| 2 | Deleted the only reference to an object | Freed immediately by reference counting; `gc` was not needed |
| 3–4 | Created a cycle X ↔ Y with `gc` disabled, then deleted both names | Both objects stayed in memory until `gc.collect()` was called. Then they were freed |
| 5 | Created 300 lists and checked `gc.get_count()` | Generation 0 count rose by about 300; thresholds were read, changed and restored |
| 6 | Created 50,000 cycles with `gc` disabled | 100,000 objects piled up; one manual `gc.collect()` freed all 100,000 in a few milliseconds |
| 6b | Created 200,000 cycles with `gc` ON and OFF | OFF was slightly faster but left 400,000 objects in memory; ON kept memory low |
| 7 | Registered a callback in `gc.callbacks` | Python ran generation 0 collections on its own many times without any `gc.collect()` call |
| 8 | `gc.is_tracked()` on different objects | ints, strings and simple tuples are not tracked; lists and class instances are |
| 9 | `gc.DEBUG_SAVEALL` | Collected cycle objects were saved in `gc.garbage`, which helps debug memory leaks |

## 7. When to use manual garbage collection
- **After freeing a large structure** that contains cycles (for example, a big graph), to return memory at a known point.
- **In performance-critical sections**, temporarily disable `gc` and collect afterwards. This avoids pauses but must be used carefully.
- **While debugging memory leaks**, use `gc.collect()`, `gc.garbage` and `gc.get_referrers()` to find what keeps objects alive.
- In normal programs, **leave automatic collection on**. Python manages memory well by itself.

## 8. Conclusion
Python frees most objects through **reference counting** the moment they are no longer used. Reference counting cannot handle **cycles**, so a **generational cyclic garbage collector** runs automatically in the background to find and free them. The `gc` module lets us inspect this process and control it: run collections manually, disable them, tune thresholds, and debug leaks. The experiments confirmed that cyclic objects stay in memory until the collector runs, and that `gc.collect()` frees them immediately.

## References
- Python documentation, `gc` module: https://docs.python.org/3/library/gc.html
- Python developer guide, garbage collector design: https://devguide.python.org/garbage_collector
