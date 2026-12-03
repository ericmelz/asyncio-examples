import multiprocessing
import os

def hello_from_process():
    print(f"Hello from subprocess {os.getpid()}")


if __name__ == '__main__':
    subproc = multiprocessing.Process(target=hello_from_process)
    subproc.start()

    print(f"Parent process pid: {os.getpid()}")
    subproc.join()
