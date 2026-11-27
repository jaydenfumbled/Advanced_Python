"""
Assignment 13: Multithreading in Python

Creates multiple threads that perform DIFFERENT tasks at the same time:
    Part 1 - four threads, four different tasks, running concurrently
    Part 2 - sequential vs threaded timing comparison
    Part 3 - sharing data safely between threads with a Lock
    Part 4 - ThreadPoolExecutor: running tasks and collecting their results
"""

import os
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
print_lock = threading.Lock()


def log(message):
    """Print from any thread without lines getting mixed up."""
    with print_lock:
        print(f"[{threading.current_thread().name:<12}] {message}")


# ---------------------------------------------------------------- the tasks

def download_files(files):
    """Task 1: pretend to download files (I/O-bound, waits on the 'network')."""
    for name in files:
        log(f"Downloading {name} ...")
        time.sleep(random.uniform(0.3, 0.6))
        log(f"Finished {name}")


def calculate_squares(numbers):
    """Task 2: a small calculation."""
    total = 0
    for n in numbers:
        total += n * n
        time.sleep(0.15)
    log(f"Sum of squares of {numbers} = {total}")


def countdown(start):
    """Task 3: a countdown timer."""
    for i in range(start, 0, -1):
        log(f"Countdown: {i}")
        time.sleep(0.3)
    log("Countdown finished!")


def write_report(filename, lines):
    """Task 4: write lines to a file."""
    with open(filename, "w") as f:
        for line in lines:
            f.write(line + "\n")
            time.sleep(0.2)
    log(f"Wrote {len(lines)} lines to {os.path.basename(filename)}")


# ---------------------------------------------------------------- Part 1

def run_tasks_concurrently():
    threads = [
        threading.Thread(target=download_files, args=(["notes.pdf", "photo.png", "data.csv"],),
                         name="Downloader"),
        threading.Thread(target=calculate_squares, args=([1, 2, 3, 4, 5],), name="Calculator"),
        threading.Thread(target=countdown, args=(4,), name="Timer"),
        threading.Thread(target=write_report,
                         args=(os.path.join(BASE_DIR, "thread_report.txt"),
                               ["Line one", "Line two", "Line three", "Line four"]),
                         name="Writer"),
    ]

    start = time.perf_counter()
    for t in threads:
        t.start()                 # all four start running together
    log(f"Active threads right now: {threading.active_count()}")

    for t in threads:
        t.join()                  # wait for every thread to finish
    return time.perf_counter() - start


# ---------------------------------------------------------------- Part 2

def slow_task(name, seconds):
    time.sleep(seconds)
    return name


def compare_sequential_vs_threaded():
    tasks = [("A", 0.5), ("B", 0.5), ("C", 0.5), ("D", 0.5)]

    start = time.perf_counter()
    for name, sec in tasks:
        slow_task(name, sec)
    sequential = time.perf_counter() - start

    start = time.perf_counter()
    threads = [threading.Thread(target=slow_task, args=t) for t in tasks]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    threaded = time.perf_counter() - start

    print(f"Four 0.5 s tasks one after another: {sequential:.2f} s")
    print(f"Four 0.5 s tasks in four threads  : {threaded:.2f} s")


# ---------------------------------------------------------------- Part 3

counter = 0
counter_lock = threading.Lock()


def increment(times):
    global counter
    for _ in range(times):
        with counter_lock:        # only one thread may change counter at a time
            counter += 1


def shared_counter_demo():
    threads = [threading.Thread(target=increment, args=(100_000,)) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"5 threads x 100,000 increments -> counter = {counter:,} (expected 500,000)")


# ---------------------------------------------------------------- Part 4

def check_website(site):
    """Pretend to check a website and return its response time."""
    delay = random.uniform(0.2, 0.8)
    time.sleep(delay)
    return site, round(delay * 1000)


def thread_pool_demo():
    sites = ["google.com", "github.com", "python.org", "wikipedia.org", "stackoverflow.com"]
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(check_website, s) for s in sites]
        for future in as_completed(futures):     # results arrive as each one finishes
            site, ms = future.result()
            print(f"  {site:<18} responded in {ms} ms")


# ---------------------------------------------------------------- main

if __name__ == "__main__":
    print("=" * 60)
    print("PART 1: Four threads doing four different tasks at once")
    print("=" * 60)
    elapsed = run_tasks_concurrently()
    print(f"All threads finished in {elapsed:.2f} seconds")

    print("\n" + "=" * 60)
    print("PART 2: Sequential vs threaded")
    print("=" * 60)
    compare_sequential_vs_threaded()

    print("\n" + "=" * 60)
    print("PART 3: Sharing data safely with a Lock")
    print("=" * 60)
    shared_counter_demo()

    print("\n" + "=" * 60)
    print("PART 4: ThreadPoolExecutor (3 workers, 5 jobs)")
    print("=" * 60)
    thread_pool_demo()

    print(f"\nMain thread finished. Threads still alive: {threading.active_count()}")
