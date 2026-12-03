import time
import threading

def print_fib(number: int) -> None:
    def fib(n: int) -> int:
        if n == 1:
            return 0
        if n == 2:
            return 1
        return fib(n - 1) + fib(n - 2)

    print(f"fib({number}) = {fib(number)}")


def fibs_with_threading():
    thread_40 = threading.Thread(target=print_fib, args=(40,))
    thread_41 = threading.Thread(target=print_fib, args=(41,))
    thread_40.start()
    thread_41.start()
    thread_40.join()
    thread_41.join()


start = time.time()
fibs_with_threading()
end = time.time()
print()
print(f"Completed in {end - start:.4f} seconds")


    
    
