# from threading import Thread
# import time
# class MyThread(Thread):
#     def run(self):
#         for i in range(10):
#             time.sleep(5)
#             print("Starting Thread", i)
#
# t1=MyThread()
# t2=MyThread()
# t1.start()
# t2.start()
# t1.join()
# t2.join()
#
# import threading
# import time
# def worker(name, delay):
#     for i in range(3):
#         time.sleep(delay)
#         print(f"[{name}] Iteration {i}")
#
#
# t1 = threading.Thread(target=worker, name="Thread-A", args=("Thread-A", 0.1))
# t2 = threading.Thread(target=worker, name="Thread-B", args=("Thread-B", 0.05))
#
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# print("main thread complete")
#
# import threading
# import time
#
# def say(msg):
#     print(f"[{threading.current_thread().name}] {msg}")
#
# t = threading.Thread(target=say, args=("Hello from thread!",), name="GreetThread")
# print(f"[Main] Starting {t.name}")
# t.start()
# t.join()
# print("[Main] Thread has finished. Alive?", t.is_alive())
#
# #
import threading
counter = 0
def unsafe_increment(n):
    global counter
    for _ in range(n):
        counter += 1


t1 = threading.Thread(target=unsafe_increment, args=(1000000,))
t2 = threading.Thread(target=unsafe_increment, args=(1000000,))
t1.start()
t2.start()
t1.join()
t2.join()

print("Expected counter = 2000000; Actual counter =", counter)
#
#
import threading

counter = 0
lock = threading.Lock()

def safe_increment(n):
    global counter
    for _ in range(n):
        with lock:
            counter += 1

t1 = threading.Thread(target=safe_increment, args=(1000000,))
t2 = threading.Thread(target=safe_increment, args=(1000000,))
t1.start()
t2.start()
t1.join()
t2.join()
#
print("Expected counter = 2000000; Actual counter =", counter)
#
#
#
# import threading
# #
# cv = threading.Condition()
# items = []
#
# # Consumer thread
# def consumer():
#     with cv:
#         print("Consumer")
#         while not items:
#             cv.wait()        # wait for an item
#         item = items.pop()
#     print("Consumed", item)
#
# # Producer thread
# def producer(x):
#     with cv:
#         print("Producing", x)
#         items.append(x)
#         print("Produced", x)
#         cv.notify()         # signal that a new item is available
#
# t1 = threading.Thread(target=consumer)
# t2 = threading.Thread(target=producer, args=(5,))
# t1.start(); t2.start()
# t1.join(); t2.join()
#
#
# import threading, time
#
# start_event = threading.Event()
#
# def worker(id):
#     print(f"Worker {id} waiting to start")
#     start_event.wait()
#     print(f"Worker {id} started")
#
# threads = [threading.Thread(target=worker, args=(i,)) for i in range(3)]
# for t in threads: t.start()
#
# time.sleep(1)
# print("Main: Ready, set workers free!")
# start_event.set()
#
#
# from threading import Timer
#
# def delayed_action():
#     print("Action executed after delay")
#
# t = Timer(2.0, delayed_action)
# t.start()
#
import threading, time

def loop_print(name):
    for i in range(3):
        time.sleep(0.1)
        print(f"{name}: {i}")

# t1 = threading.Thread(target=loop_print, args=("Thread-1",),daemon=True)
# t2 = threading.Thread(target=loop_print, args=("Thread-2",),daemon=True)
# t1.start(); t2.start()
#
#
# from concurrent.futures import ThreadPoolExecutor
#
# def process(x):
#     print(f"Processing {x} in {threading.current_thread().name}")
#     return x * x
#
# inputs = [1, 2, 3, 4, 5]
# with ThreadPoolExecutor(max_workers=3) as executor:
#     futures = [executor.submit(process, x) for x in inputs]
#     for f in futures:
#         result = f.result()
#         print("Result:", result)
#
#
import threading
#
# def task():
#     raise ValueError("An error occurred")
#
# t = threading.Thread(target=task)
# t.start()
# t.join()
# print("Main thread still running.")
#
# lock1 = threading.Lock()
# lock2 = threading.Lock()
#
# def t1():
#     with lock1:
#         with lock2:
#             print("inside t1")
# def t2():
#     with lock2:
#         with lock1:
#             t1()
#             print("inside t2")
#
# th1=threading.Thread(target=t1)
# th2=threading.Thread(target=t2)
# th1.start(); th2.start()
# th1.join(); th2.join()

# sem = threading.Semaphore(3)
# def task():
#     with sem:
#         print("Using resource")
# event = threading.Event()
# def waiter():
#     event.wait()
#     print("Proceeding")
# def signaler():
#     event.set()








# import asyncio
# import time
# #
# async def task(name, delay):
#     print(f"{name} starts at {time.time():.2f}")
#     await asyncio.sleep(delay)
#     print(f"{name} finishes at {time.time():.2f}")
#
# async def main():
#     a=task(name="A", delay=0.5)
#     print(a)
#     await a
#
#     tasks = [asyncio.create_task(task(f"Task-{i}", 1)) for i in range(3)]
#     print(*tasks, sep="\n")
#     await asyncio.gather(*tasks)
#
# asyncio.run(main())
#
# import multiprocessing
# p1=multiprocessing.Process(target=loop_print, name="p1",args=("Process-1",))
# p2=multiprocessing.Process(target=loop_print, name="p2",args=("Process-2",))
# if _name=="main_":
#     p1.start(); p2.start(); p1.join(); p2.join()