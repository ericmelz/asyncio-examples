import time
import requests
import threading

def fetch() -> None:
    resp = requests.get("https://www.example.com")
    status = resp.status_code
    print(f"{status=}")


start = time.time()
thread1 = threading.Thread(target=fetch)
thread2 = threading.Thread(target=fetch)
thread1.start()
thread2.start()
thread1.join()
thread2.join()
end = time.time()
print(f"Elapsed: {end - start:.4f}")
