import time
import threading
def print_time():
    for i in range(7):
        print(f"Clock is ticking...{7-i}")
        time.sleep(1)
        if i==6:
            print("Time's up!")
def print_target(n):
    for i in range(n):
        print(f"Targets remaining...{n-i}")
        time.sleep(1)
        if i==n-1:
            print("Target reached!")
thread1=threading.Thread(target=print_time)
thread2=threading.Thread(target=print_target, args=(6,))
thread1.start()
thread2.start()

thread1.join()
thread2.join()
print("All threads have completed execution.")
#print_time()
#print_target()