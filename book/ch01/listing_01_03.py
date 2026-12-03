import threading

def hello_from_thread():
    print(f'Hello from {threading.current_thread()}!')


def main():
    hello_thread = threading.Thread(target=hello_from_thread)
    hello_thread.start()

    total_threads = threading.active_count()
    thread_name = threading.current_thread().name
    print(f"The number of threads is {total_threads}")
    print(f"Main thread name is {thread_name}")
    hello_thread.join()
    

if __name__ == '__main__':
    main()
    
